import os
import requests
from functools import lru_cache
from concurrent.futures import ThreadPoolExecutor
from flask import Flask, request, jsonify, send_from_directory

from recommender_bridge import RecommenderBridge

# =========================
# TMDB CONFIG (simple)
# =========================
TMDB_API_KEY = "f3d71a98828d1912d292429f67075243"  # ✅ your TMDB v3 API key
TMDB_BASE = "https://api.themoviedb.org/3"
TMDB_IMG = "https://image.tmdb.org/t/p/w500"

# Placeholder: prefer local image if you add it to static/placeholder.png
LOCAL_PLACEHOLDER = "/static/placeholder.png"
ONLINE_PLACEHOLDER = "https://via.placeholder.com/300x450?text=No+Poster"


# =========================
# FLASK APP
# =========================
app = Flask(__name__, static_folder="static")

# Start your existing recommender script (UNCHANGED)
bridge = RecommenderBridge(script_path="moviesrecommend.py")


def placeholder_url() -> str:
    """Prefer local placeholder if exists, else online placeholder."""
    try:
        local_path = os.path.join(app.static_folder, "placeholder.png")
        if os.path.exists(local_path):
            return LOCAL_PLACEHOLDER
    except Exception:
        pass
    return ONLINE_PLACEHOLDER


# ✅ Cache posters so repeated titles return instantly
@lru_cache(maxsize=3000)
def tmdb_poster_for_title(title: str) -> str:
    """Search TMDB by title and return poster URL or placeholder."""
    if not TMDB_API_KEY:
        return placeholder_url()

    try:
        r = requests.get(
            f"{TMDB_BASE}/search/movie",
            params={"api_key": TMDB_API_KEY, "query": title, "include_adult": "false"},
            timeout=10,
        )

        # Wrong key / blocked / etc.
        if r.status_code != 200:
            print(f"[TMDB] {r.status_code} title='{title}' => {r.text[:120]}")
            return placeholder_url()

        data = r.json()
        results = data.get("results", [])
        if not results:
            return placeholder_url()

        poster_path = results[0].get("poster_path")
        if not poster_path:
            return placeholder_url()

        return f"{TMDB_IMG}{poster_path}"

    except Exception as e:
        print(f"[TMDB] Exception title='{title}': {e}")
        return placeholder_url()


@app.get("/")
def home():
    return send_from_directory("static", "index.html")


@app.post("/api/recommend")
def api_recommend():
    payload = request.get_json(silent=True) or {}
    movie_name = (payload.get("movie") or "").strip()

    if not movie_name:
        return jsonify({
            "query": "",
            "found": False,
            "results": [],
            "error": "Movie name is empty"
        }), 400

    # Get recommendations from your existing logic
    try:
        titles, found = bridge.recommend(movie_name)
    except Exception as e:
        print(f"[RECOMMENDER] Error: {e}")
        return jsonify({
            "query": movie_name,
            "found": False,
            "results": [],
            "error": "Recommender backend failed. Check server logs."
        }), 500

    if not titles:
        return jsonify({
            "query": movie_name,
            "found": found,
            "results": []
        })

    # ✅ Fetch posters in parallel to speed up response
    def build_item(t: str):
        return {"title": t, "poster": tmdb_poster_for_title(t)}

    # Adjust max_workers if you return more titles (8 is a good default)
    with ThreadPoolExecutor(max_workers=8) as ex:
        results = list(ex.map(build_item, titles))

    return jsonify({
        "query": movie_name,
        "found": found,
        "results": results
    })


@app.get("/health")
def health():
    return jsonify({"ok": True})


if __name__ == "__main__":
    # ✅ IMPORTANT: Disable reloader so subprocess bridge doesn't desync
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", "5000")),
        debug=True,
        use_reloader=False
    )


