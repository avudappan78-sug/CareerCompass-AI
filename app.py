import streamlit as st
import pandas as pd
import numpy as np
import joblib
import re

from pypdf import PdfReader

st.set_page_config(
    page_title="CareerCompass AI",
    page_icon="🧭",
    layout="wide"
)

st.title("🧭 CareerCompass AI")
st.subheader("AI-Powered Student Career Intelligence Platform")

st.info("Your AI-powered education and career assistant.")

# Career information
career_skills = {
    "Data Analyst": [
        "Python", "SQL", "Excel", "Statistics"
    ],
    "Data Scientist": [
        "Python", "SQL", "Machine Learning", "Statistics"
    ],
    "Machine Learning Engineer": [
        "Python", "Machine Learning", "Scikit-learn", "NumPy"
    ],
    "AI Developer": [
        "Python", "AI", "NLP", "Machine Learning"
    ],
    "Software Developer": [
        "Python", "Java", "C++", "SQL"
    ]
}

learning_paths = {
    "Data Analyst": [
        "Python Fundamentals",
        "Excel and Data Cleaning",
        "SQL",
        "Statistics",
        "Pandas and NumPy",
        "Data Visualization",
        "Power BI",
        "Analytics Project"
    ],
    "Data Scientist": [
        "Python", "Statistics", "Probability",
        "Pandas", "Machine Learning",
        "Model Evaluation", "Visualization",
        "Data Science Project"
    ],
    "Machine Learning Engineer": [
        "Python", "NumPy", "Mathematics",
        "Machine Learning", "Scikit-learn",
        "Model Evaluation", "Deployment", "ML Project"
    ],
    "AI Developer": [
        "Python", "AI Fundamentals", "Machine Learning",
        "NLP", "APIs", "AI Applications",
        "Deployment", "AI Project"
    ],
    "Software Developer": [
        "Programming Basics", "Python and Java",
        "Data Structures", "Algorithms", "SQL",
        "Git and GitHub", "Application Development",
        "Software Project"
    ]
}

questions = {
    "Data Analyst": [
        "What is Data Analysis?",
        "What is Python?",
        "What is SQL?",
        "What is Data Cleaning?",
        "What is Excel used for?"
    ],
    "Data Scientist": [
        "What is Machine Learning?",
        "Explain supervised learning.",
        "What is overfitting?",
        "What is Pandas?",
        "What is model accuracy?"
    ],
    "Machine Learning Engineer": [
        "What is Random Forest?",
        "What is classification?",
        "What is regression?",
        "What is train-test split?",
        "What is feature engineering?"
    ],
    "AI Developer": [
        "What is Artificial Intelligence?",
        "What is NLP?",
        "What is an API?",
        "What is Deep Learning?",
        "What is a chatbot?"
    ],
    "Software Developer": [
        "What is OOP?",
        "What is a database?",
        "What is an algorithm?",
        "What is a data structure?",
        "What is debugging?"
    ]
}

menu = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Performance Prediction",
        "Resume Analyzer",
        "Career Recommendation",
        "Learning Roadmap",
        "Interview Preparation"
    ]
)

if menu == "Dashboard":
    st.header("Welcome to CareerCompass AI")
    c1, c2, c3 = st.columns(3)
    c1.metric("AI/ML Model", "Random Forest")
    c2.metric("Career Paths", "5")
    c3.metric("Modules", "5")

    st.markdown("""
    ### Available Features
    - Student Performance Prediction
    - Resume Skill Analysis
    - Career Recommendation
    - Personalized Learning Roadmap
    - Interview Preparation
    """)
    st.success("Explore the modules using the sidebar.")
    st.caption("Educational prototype. Outputs are suggestions, not guarantees.")

elif menu == "Performance Prediction":
    st.header("Student Performance Prediction")

    try:
        model = joblib.load("student_model.pkl")
        attendance = st.slider("Attendance (%)", 0, 100, 80)
        study = st.slider("Study Hours", 1, 12, 4)
        previous = st.slider("Previous Score", 0, 100, 70)
        assignment = st.slider("Assignment Score", 0, 100, 75)

        if st.button("Predict Performance"):
            score = (
                attendance * 0.3 +
                study * 4 +
                previous * 0.3 +
                assignment * 0.2
            )
            prediction = model.predict(pd.DataFrame(
                [[attendance, study, previous, assignment]],
                columns=[
                    "attendance", "study_hours",
                    "previous_score", "assignment_score"
                ]
            ))
            st.success(f"Model Prediction: {prediction[0]}")
    except Exception as e:
        st.error(f"Model not available. Upload student_model.pkl. Details: {e}")

    st.caption("Model trained using synthetic demonstration data.")

elif menu == "Resume Analyzer":
    st.header("AI Resume Analyzer")
    uploaded = st.file_uploader("Upload PDF Resume", type=["pdf"])

    if uploaded:
        reader = PdfReader(uploaded)
        text = " ".join(
            page.extract_text() or "" for page in reader.pages
        )

        skill_list = [
            "Python", "Java", "SQL", "Excel",
            "Machine Learning", "Data Analysis",
            "HTML", "CSS", "C++", "Power BI"
        ]

        found = [
            s for s in skill_list
            if re.search(
                r"(?<!\w)" + re.escape(s) + r"(?!\w)",
                text, re.IGNORECASE
            )
        ]

        st.subheader("Resume Analysis Report")
        st.write("Detected Skills:", found)
        st.metric("Skills Found", len(found))
        st.caption("Keyword-based analysis; not a full AI resume assessment.")

elif menu == "Career Recommendation":
    st.header("Career Recommendation")

    user_input = st.text_input(
        "Enter your skills separated by commas",
        placeholder="Python, SQL, Excel, Statistics"
    )

    if st.button("Recommend Career"):
        user_skills = [
            x.strip().lower() for x in user_input.split(",")
        ]

        results = []

        for career, required in career_skills.items():
            matched = [
                s for s in required
                if s.lower() in user_skills
            ]

            percentage = len(matched) / len(required) * 100

            results.append({
                "Career": career,
                "Match (%)": round(percentage, 2),
                "Matched Skills": ", ".join(matched)
            })

        df = pd.DataFrame(results).sort_values(
            "Match (%)", ascending=False
        )

        st.dataframe(df, use_container_width=True)
        st.bar_chart(df.set_index("Career")["Match (%)"])

elif menu == "Learning Roadmap":
    st.header("Personalized Learning Roadmap")

    career = st.selectbox(
        "Choose your career",
        list(learning_paths.keys())
    )

    if st.button("Generate Roadmap"):
        for i, topic in enumerate(learning_paths[career], 1):
            st.write(f"Week {i}: {topic}")

elif menu == "Interview Preparation":
    st.header("Interview Preparation Assistant")

    career = st.selectbox(
        "Choose your career",
        list(questions.keys())
    )

    for i, question in enumerate(questions[career], 1):
        with st.expander(f"Question {i}"):
            st.write(question)
            st.text_area(
                "Your Answer",
                key=f"answer_{career}_{i}"
            )

st.divider()
st.caption("CareerCompass AI | Student Career Intelligence Platform")
