# 🎬 CineFlix – Movie Recommendation System

CineFlix is an interactive **movie recommendation web application** built using **Python, NLP, and Flask**.  
It recommends movies based on user input using **TF-IDF vectorization and cosine similarity**.

The system also fetches **movie posters dynamically from TMDB API**, making the user experience more engaging.

---

## 🚀 Project Purpose

The main goal of this project is to demonstrate:
- Natural Language Processing (NLP) in real-world applications
- Content-based recommendation systems
- Backend–frontend integration using Flask
- Deployment of a machine learning application on cloud platforms

This project was developed as a **university / academic project**.

---

## 🛠️ Technologies Used

- **Python**
- **Flask** (Backend web framework)
- **HTML, CSS, JavaScript** (Frontend)
- **Scikit-learn** (TF-IDF, cosine similarity)
- **Pandas & NumPy** (Data processing)
- **TMDB API** (Movie poster fetching)
- **Docker** (Deployment)
- **Hugging Face Spaces** (Free cloud hosting)

---

## 📂 Project Structure

```text
CineFlix/
├── app.py
├── recommender_bridge.py
├── moviesrecommend.py
├── movies.csv
├── requirements.txt
├── Dockerfile
├── start.sh
└── static/
    ├── index.html
    └── placeholder.png
▶️ How to Run the Project
There are two ways to use CineFlix:

### ✅ METHOD 1: Run Locally on Your Computer
This method is for users who want to download and run the project locally.

🔹 Prerequisites
Python 3.9 or higher

Internet connection (for poster images)

🔹 Steps
1️⃣ Download or clone the repository

Bash
git clone [https://github.com/Nirab410/CineFlix.git](https://github.com/Nirab410/CineFlix.git)
Or download as ZIP and extract.

2️⃣ Open terminal in the project folder

3️⃣ Create a virtual environment

Bash
python -m venv .venv
Activate it (Windows):

Bash
.venv\Scripts\activate
Activate it (Mac/Linux):

Bash
source .venv/bin/activate
4️⃣ Install dependencies

Bash
pip install -r requirements.txt
5️⃣ Run the application

Bash
python app.py
6️⃣ Open browser Go to: http://localhost:5000

### 🌐 METHOD 2: Use the Hosted Online Version (Recommended)
This project is deployed on Hugging Face Spaces, so no installation is required.

👉 Just open the link in any browser: https://huggingface.co/spaces/Nirab104/CineFlix

Features:

Works on mobile & desktop

No setup required

Public access

Runs independently of the developer’s PC

Note: On free hosting, the app may take 1–2 minutes to load initially if it was inactive.

📌 Notes
The dataset is large (~265MB), so first startup may take some time.

Movie posters are fetched dynamically using TMDB API.

Docker support is included for containerized deployment.

📄 License
This project is licensed under the MIT License.

👨‍🎓 Author
Md Siyamul Nirab Computer Science & Engineering Student

University Project – AI / ML Lab
