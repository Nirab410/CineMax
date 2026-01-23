# 🎬 CineFlix – Movie Recommendation System

CineFlix is an interactive **movie recommendation web application** developed using **Python, NLP, and Flask**.  
It recommends movies based on user input using **TF-IDF vectorization and cosine similarity** and displays **movie posters dynamically using the TMDB API**.

This project was built as a **university / academic AI & ML lab project**.

---

## 🎯 Project Purpose

The purpose of this project is to:
- Demonstrate a **content-based recommendation system**
- Apply **Natural Language Processing (NLP)** techniques
- Integrate **backend and frontend** in a full-stack ML application
- Deploy a machine learning application on a **cloud platform**

---

## 🛠️ Technologies Used

- **Python**
- **Flask** – backend framework
- **HTML, CSS, JavaScript** – frontend
- **Scikit-learn** – TF-IDF & cosine similarity
- **Pandas, NumPy** – data processing
- **TMDB API** – movie poster fetching
- **Docker** – containerization
- **Hugging Face Spaces** – free cloud hosting

---

## 📂 Project Structure

CineFlix/
├── app.py
├── recommender_bridge.py
├── moviesrecommend.py
├── movies.csv
├── requirements.txt
├── Dockerfile
├── start.sh
├── static/
│ ├── index.html
│ └── placeholder.png


---

# ▶️ How to Use the Project

There are **two ways** to use CineFlix:

---

## ✅ Method 1: Run on Local System

This method is for users who want to **download and run the project on their own computer**.

### 🔹 Prerequisites
- Python 3.9 or later
- Internet connection (for poster images)

---

### 🔹 Steps

1️⃣ **Clone or download the repository**
```bash
git clone https://github.com/Nirab410/CineFlix.git
## ✅ Method 1: Run on Local System

This method is for users who want to **download and run the project on their own computer**.

### 🔹 Prerequisites
- Python 3.9 or later
- Internet connection (for poster images)

---

### 🔹 Steps

1️⃣ **Clone or download the repository**
```bash
git clone https://github.com/Nirab410/CineFlix.git
Or download the ZIP file and extract it.

2️⃣ Open terminal in the project folder

3️⃣ Create a virtual environment

python -m venv .venv
Activate it (Windows):

.venv\Scripts\activate
4️⃣ Install dependencies

pip install -r requirements.txt
5️⃣ Run the application

python app.py
6️⃣ Open browser

http://localhost:5000
🎉 The application will now run locally.

🌐 Method 2: Use the Online Hosted Version (Recommended)
The project is deployed on Hugging Face Spaces, so no installation is required.

👉 Simply open the link below in any browser:

https://nirab104-cineflix.hf.space
✔ Features
No setup required

Works on mobile and desktop

Publicly accessible

Runs independently of the developer’s computer

Note: On free hosting, the app may take 1–2 minutes to load initially if it was inactive.

📌 Additional Notes
The dataset is large (~265MB), so the first startup may take some time.

Movie posters are fetched dynamically using the TMDB API.

Docker support is included for containerized deployment.

📄 License
This project is licensed under the MIT License.

👨‍🎓 Author
Md Siyamul Nirab
Computer Science & Engineering Student
AI / ML Lab Project

