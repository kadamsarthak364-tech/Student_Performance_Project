# 🎓 Student Performance Prediction System

## 1. Project Overview

The Student Performance Prediction System is a Machine Learning project that predicts students' academic performance using their personal, educational, and subject score information.

The application is developed using Python and Streamlit.

## 2. Features

- Student information input form
- Student performance prediction
- Machine Learning model integration
- Interactive web application
- Grade prediction
- User-friendly interface

## 3. Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Joblib
- Plotly
- HTML and CSS

## 4. Machine Learning Model

- Algorithm: Logistic Regression
- Model Accuracy: 91.4% (on the current test split)
- Preprocessing: Simple Imputer and One-Hot Encoding

## 5. Project Structure

```text
Student_Performance_Project/
│
├── app.py
├── requirements.txt
├── clean_data.csv
├── Student_performance_10k.csv
├── student_performance_model.pkl
├── student_encoders.pkl
├── README.md
├── .gitignore
│
└── static/
    └── css/
        └── style.css
```

## 6. Software Requirements

- Python 3.10 or compatible version
- Visual Studio Code
- Git
- Web Browser

## 7. Installation and Setup

### Step 1: Clone Repository

```bash
git clone https://github.com/kadamsarthak364-tech/Student_Performance_Project.git
```

### Step 2: Open Project Folder

```bash
cd Student_Performance_Project
```

### Step 3: Create Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate Virtual Environment

For Windows PowerShell:

If you get an execution policy error, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Activate environment:

```powershell
.venv\Scripts\Activate.ps1
```

Alternative for Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

### Step 5: Upgrade pip

```bash
python -m pip install --upgrade pip
```

### Step 6: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 7: Run Application

```bash
streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

## 8. Troubleshooting

### Problem 1: Streamlit Not Found

```bash
pip install streamlit
```

### Problem 2: Missing Libraries

```bash
pip install -r requirements.txt
```

### Problem 3: PowerShell Execution Policy Error

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate:

```powershell
.venv\Scripts\Activate.ps1
```

### Problem 4: Model File Not Found

Check that these files are present in the project folder:

- student_performance_model.pkl
- student_encoders.pkl

### Problem 5: Port Already in Use

```bash
streamlit run app.py --server.port 8502
```

## 9. GitHub Commands

Check Git status:

```bash
git status
```

Add all project files:

```bash
git add .
```

Commit changes:

```bash
git commit -m "Update Student Performance Prediction System"
```

Push project to GitHub:

```bash
git push origin main
```

## 10. GitHub Repository

https://github.com/kadamsarthak364-tech/Student_Performance_Project

## 11. Author

**Sarthak Kadam**

## 12. Project Purpose

Academic Machine Learning Project.

Developed to understand Machine Learning, data preprocessing, model training, prediction, and Streamlit web application development.

---

**Thank You!**
