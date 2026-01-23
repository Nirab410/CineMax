import subprocess
import threading
import time
import re
import sys
from typing import List, Tuple, Optional

class RecommenderBridge:
    def __init__(self, script_path: str = "moviesrecommend.py"):
        self.script_path = script_path
        self.proc: Optional[subprocess.Popen] = None
        self.lock = threading.Lock()

        # exact text used in your moviesrecommend.py input()
        self.prompt_marker = "Enter a movie name you like (or type 'exit' to quit): "
        self.ready_marker = "SYSTEM READY!"

    def start(self):
        if self.proc is not None and self.proc.poll() is None:
            return

        self.proc = subprocess.Popen(
            [sys.executable, "-u", self.script_path],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=0,
        )

        # 1) wait for system ready
        self._read_until(self.ready_marker, timeout=240)

        # 2) IMPORTANT: also wait until prompt is visible (idle state)
        self._read_until(self.prompt_marker, timeout=60)

    def _read_until(self, marker: str, timeout: int = 60) -> str:
        """Read stdout char-by-char until marker appears or timeout."""
        start = time.time()
        buf = ""
        while time.time() - start < timeout:
            ch = self.proc.stdout.read(1)
            if not ch:
                continue
            buf += ch
            if marker in buf:
                return buf
        raise RuntimeError(f"Timeout waiting for: {marker}\n\nOutput so far:\n{buf}")

    def recommend(self, movie_name: str) -> Tuple[List[str], bool]:
        if not movie_name or not movie_name.strip():
            return [], False

        self.start()

        with self.lock:
            assert self.proc and self.proc.stdin and self.proc.stdout

            # At this point we are synced and waiting at prompt.
            # Send movie name.
            self.proc.stdin.write(movie_name.strip() + "\n")
            self.proc.stdin.flush()

            # Read output until next prompt (meaning response finished)
            out = self._read_until(self.prompt_marker, timeout=180)

            # Parse numbered lines: "1. Title"
            titles = re.findall(r"^\s*\d+\.\s+(.*)\s*$", out, flags=re.MULTILINE)

            # Detect not-found message
            found = "was not found in our database" not in out

            return titles, found

    def stop(self):
        if self.proc and self.proc.poll() is None:
            try:
                self.proc.stdin.write("exit\n")
                self.proc.stdin.flush()
            except Exception:
                pass
            try:
                self.proc.terminate()
            except Exception:
                pass
        self.proc = None
