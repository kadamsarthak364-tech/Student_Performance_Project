
import streamlit as st
import pandas as pd
import joblib
import plotly.express as px
from datetime import datetime

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Student Performance System",
    page_icon="🎓",
    layout="wide"
)

# ==========================================
# CUSTOM CSS
# ==========================================

def load_css():
    try:
        with open("static/css/style.css", encoding="utf-8") as f:
            st.markdown(
                f"<style>{f.read()}</style>",
                unsafe_allow_html=True
            )
    except FileNotFoundError:
        st.warning("CSS file not found. Using default design.")

load_css()

# ==========================================
# LOAD MODEL AND DATASET
# ==========================================

@st.cache_resource
def load_model():
    return joblib.load("student_performance_model.pkl")

@st.cache_data
def load_data():
    return pd.read_csv("clean_data.csv")

try:
    model = load_model()
    data = load_data()

except FileNotFoundError as e:
    st.error(f"Required file not found: {e}")
    st.stop()

# ==========================================
# PREDICTION HISTORY
# ==========================================

if "prediction_history" not in st.session_state:
    st.session_state.prediction_history = []

# ==========================================
# APPLICATION HEADER
# ==========================================

st.title("🎓 Student Performance Prediction System")

st.caption(
    "Machine Learning Based Academic Performance Analysis"
)

# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("🎓 Student Analytics")

menu = st.sidebar.selectbox(
    "Select Page",
    ["Home", "Dashboard", "Prediction", "History", "About"]
)

st.sidebar.divider()

st.sidebar.info(
    "Student Performance Analysis using Machine Learning"
)

# ==========================================
# HOME PAGE
# ==========================================

if menu == "Home":

    st.header("Welcome to Student Performance System")

    st.write(
        "Analyze student academic performance and "
        "predict grades using Machine Learning."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "👨‍🎓 Total Students",
        f"{len(data):,}"
    )

    col2.metric(
        "📊 Average Total Score",
        f"{data['total_score'].mean():.2f}"
    )

    col3.metric(
        "📚 Average Math Score",
        f"{data['math_score'].mean():.2f}"
    )

    st.divider()

    st.subheader("Project Overview")

    st.write("""
    This application predicts student academic performance.

    **Features:**
    - Student Performance Dashboard
    - Grade Distribution Analysis
    - Subject-wise Score Analysis
    - Student Grade Prediction
    - Prediction History
    """)

    st.success("Application is running successfully!")

# ==========================================
# DASHBOARD PAGE
# ==========================================

elif menu == "Dashboard":

    st.header("📊 Student Performance Dashboard")

    # SUMMARY METRICS

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "👨‍🎓 Total Students",
        f"{len(data):,}"
    )

    col2.metric(
        "📊 Average Score",
        f"{data['total_score'].mean():.2f}"
    )

    col3.metric(
        "🏆 Highest Score",
        f"{data['total_score'].max():.2f}"
    )

    col4.metric(
        "📉 Lowest Score",
        f"{data['total_score'].min():.2f}"
    )

    st.divider()

    # GRADE DISTRIBUTION

    st.subheader("Grade-wise Student Distribution")

    grade_counts = (
        data["grade"]
        .value_counts()
        .reset_index()
    )

    grade_counts.columns = ["Grade", "Students"]

    fig1 = px.bar(
        grade_counts,
        x="Grade",
        y="Students",
        color="Grade",
        text="Students",
        title="Number of Students in Each Grade"
    )

    fig1.update_layout(template="plotly_white")

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

    st.divider()

    # SUBJECT-WISE AVERAGE

    st.subheader("Subject-wise Average Scores")

    subject_data = pd.DataFrame({
        "Subject": [
            "Math",
            "Reading",
            "Writing",
            "Science"
        ],
        "Average Score": [
            data["math_score"].mean(),
            data["reading_score"].mean(),
            data["writing_score"].mean(),
            data["science_score"].mean()
        ]
    })

    fig2 = px.bar(
        subject_data,
        x="Subject",
        y="Average Score",
        color="Subject",
        text_auto=".2f",
        title="Average Score by Subject"
    )

    fig2.update_layout(template="plotly_white")

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

    st.divider()

    # STUDENT SCORE ANALYSIS

    st.subheader("Student Score Analysis")

    fig3 = px.scatter(
        data,
        x="math_score",
        y="science_score",
        color="grade",
        hover_data=["roll_no"],
        title="Math Score vs Science Score"
    )

    fig3.update_layout(template="plotly_white")

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

    # DATASET PREVIEW

    st.subheader("Student Dataset")

    with st.expander("View Dataset"):

        st.dataframe(
            data.head(100),
            use_container_width=True
        )

# ==========================================
# PREDICTION PAGE
# ==========================================

elif menu == "Prediction":

    st.header("🎯 Predict Student Performance")

    st.write(
        "Enter student details and subject scores "
        "to predict the academic grade."
    )

    # STUDENT NAME

    student_name = st.text_input(
        "Student Name",
        placeholder="Enter student full name"
    )

    col1, col2 = st.columns(2)

    with col1:

        gender = st.selectbox(
            "Gender",
            ["male", "female"]
        )

        race = st.selectbox(
            "Race/Ethnicity",
            [
                "group a",
                "group b",
                "group c",
                "group d",
                "group e"
            ]
        )

        parental_education = st.selectbox(
            "Parental Education",
            [
                "high school",
                "some high school",
                "some college",
                "associate's degree",
                "bachelor's degree",
                "master's degree"
            ]
        )

        lunch = st.selectbox(
            "Lunch",
            ["0", "1"]
        )

    with col2:

        preparation = st.selectbox(
            "Test Preparation Course",
            ["0", "1"]
        )

        math_score = st.number_input(
            "Math Score",
            min_value=0,
            max_value=100,
            value=50
        )

        reading_score = st.number_input(
            "Reading Score",
            min_value=0,
            max_value=100,
            value=50
        )

        writing_score = st.number_input(
            "Writing Score",
            min_value=0,
            max_value=100,
            value=50
        )

        science_score = st.number_input(
            "Science Score",
            min_value=0,
            max_value=100,
            value=50
        )

    st.divider()

    # PREDICTION BUTTON

    if st.button("🔮 Predict Performance"):

        if not student_name.strip():

            st.warning("Please enter the student name.")

        else:

            input_data = pd.DataFrame([{
                "gender": gender,
                "race_ethnicity": race,
                "parental_level_of_education": parental_education,
                "lunch": lunch,
                "test_preparation_course": preparation,
                "math_score": math_score,
                "reading_score": reading_score,
                "writing_score": writing_score,
                "science_score": science_score
            }])

            try:

                prediction = model.predict(input_data)
                predicted_grade = str(prediction[0])

                # SAVE PREDICTION

                record = {
                    "Student Name": student_name.strip(),
                    "Predicted Grade": predicted_grade,
                    "Math Score": math_score,
                    "Reading Score": reading_score,
                    "Writing Score": writing_score,
                    "Science Score": science_score,
                    "Date": datetime.now().strftime(
                        "%d-%m-%Y %H:%M:%S"
                    )
                }

                st.session_state.prediction_history.append(record)

                # DISPLAY RESULT

                st.divider()

                st.subheader("🎓 Prediction Result")

                st.success(
                    f"Student Name: {student_name.strip()}"
                )

                st.success(
                    f"Predicted Grade: {predicted_grade}"
                )

                grade_messages = {
                    "A": "Excellent Performance!",
                    "B": "Good Performance!",
                    "C": "Average Performance.",
                    "D": "Needs Improvement.",
                    "FAIL": "Additional academic support may help."
                }

                st.info(
                    grade_messages.get(
                        predicted_grade,
                        "Prediction completed successfully."
                    )
                )

                # SUBJECT SCORE CHART

                result_data = pd.DataFrame({
                    "Subject": [
                        "Math",
                        "Reading",
                        "Writing",
                        "Science"
                    ],
                    "Score": [
                        math_score,
                        reading_score,
                        writing_score,
                        science_score
                    ]
                })

                fig4 = px.bar(
                    result_data,
                    x="Subject",
                    y="Score",
                    color="Subject",
                    text="Score",
                    title=f"{student_name.strip()} - Subject Scores"
                )

                fig4.update_layout(
                    template="plotly_white",
                    yaxis_range=[0, 100]
                )

                st.plotly_chart(
                    fig4,
                    use_container_width=True
                )

            except Exception as e:

                st.error(f"Prediction error: {e}")

# ==========================================
# HISTORY PAGE
# ==========================================

elif menu == "History":

    st.header("📜 Student Prediction History")

    history = st.session_state.prediction_history

    if history:

        history_df = pd.DataFrame(history)

        col1, col2 = st.columns(2)

        col1.metric(
            "Total Predictions",
            len(history_df)
        )

        col2.metric(
            "Unique Students",
            history_df["Student Name"].nunique()
        )

        st.divider()

        st.subheader("Previous Predictions")

        st.dataframe(
            history_df,
            use_container_width=True,
            hide_index=True
        )

        # DOWNLOAD HISTORY

        csv_data = history_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="📥 Download Prediction History",
            data=csv_data,
            file_name="student_prediction_history.csv",
            mime="text/csv"
        )

        if st.button("Clear Prediction History"):

            st.session_state.prediction_history = []

            st.rerun()

    else:

        st.info(
            "No prediction history available. "
            "Make your first prediction!"
        )

# ==========================================
# ABOUT PAGE
# ==========================================

elif menu == "About":

    st.header("ℹ️ About Project")

    st.subheader(
        "Student Performance Prediction System"
    )

    st.write("""
    This project uses Machine Learning to predict
    student academic performance based on student
    information and subject scores.

    ### Technologies Used

    - Python
    - Pandas
    - Scikit-learn
    - Streamlit
    - Plotly
    - Joblib

    ### Project Features

    1. Student Performance Dashboard
    2. Grade Distribution Analysis
    3. Subject-wise Score Analysis
    4. Student Grade Prediction
    5. Prediction History
    6. CSV History Download
    """)

    st.info(
        "Developed as a Student Machine Learning Project."
    )
