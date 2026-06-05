import streamlit as st
import google.generativeai as genai
from pypdf import PdfReader
import re

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="CareerGPT",
    page_icon="🚀",
    layout="wide"
)

# ---------------- GEMINI API ----------------

genai.configure(api_key="")

model = genai.GenerativeModel("gemini-2.5-flash")

# ---------------- UI ----------------

st.title("🚀 CareerGPT")
st.subheader("AI Powered Career & Resume Coach")

st.divider()

col1, col2 = st.columns(2)

with col1:
    skills = st.text_area(
        "💻 Skills",
        placeholder="Python, SQL, Machine Learning"
    )

with col2:
    interests = st.text_area(
        "🎯 Interests",
        placeholder="AI, Data Science"
    )

experience = st.selectbox(
    "📈 Experience Level",
    ["Beginner", "Intermediate", "Advanced"]
)

target_role = st.selectbox(
    "🎯 Target Role",
    [
        "AI Engineer",
        "Data Scientist",
        "ML Engineer",
        "Software Engineer"
    ]
)

job_description = st.text_area(
    "💼 Paste Job Description",
    placeholder="Paste the job description here..."
)

uploaded_file = st.file_uploader(
    "📄 Upload Resume (PDF)",
    type=["pdf"]
)

resume_text = ""

# ---------------- PDF READING ----------------

if uploaded_file:

    try:

        pdf = PdfReader(uploaded_file)

        for page in pdf.pages:

            text = page.extract_text()

            if text:
                resume_text += text

        st.success("✅ Resume Uploaded Successfully")

    except Exception as e:

        st.error(f"Error reading PDF: {e}")

# ---------------- SKILL DETECTION ----------------

skills_db = [
    "Python",
    "SQL",
    "Machine Learning",
    "Deep Learning",
    "TensorFlow",
    "PyTorch",
    "Docker",
    "AWS",
    "FastAPI",
    "Pandas",
    "NumPy",
    "Git",
    "GitHub",
    "Power BI",
    "Tableau"
]

found_skills = []

for skill in skills_db:

    if skill.lower() in resume_text.lower():

        found_skills.append(skill)

if found_skills:

    st.subheader("🛠 Detected Skills")

    st.write(found_skills)

st.divider()

# ---------------- GENERATE ----------------

if st.button("✨ Analyze My Career Profile"):

    if skills.strip() == "" and resume_text.strip() == "":

        st.warning(
            "Please enter skills or upload a resume."
        )

    else:

        prompt = f"""
You are an expert Career Coach and Resume Reviewer.

Candidate Skills:
{skills}

Interests:
{interests}

Experience:
{experience}

Target Role:
{target_role}

Job Description:
{job_description}

Resume:
{resume_text}

Provide:

1. ATS Score out of 100
2. Resume Match Score %
3. Best Career Path
4. Why this career fits
5. Resume Strengths
6. Resume Weaknesses
7. Missing Skills
8. Skill Gap Analysis
9. AI Engineer Match %
10. Data Scientist Match %
11. ML Engineer Match %
12. Software Engineer Match %
13. 30 Day Plan
14. 90 Day Plan
15. Recommended Courses
16. Recommended YouTube Channels
17. Top 10 Interview Questions
18. Sample Answers
19. Resume Improvement Suggestions

Format neatly with headings.
"""

        try:

            with st.spinner("🔍 Analyzing Profile..."):

                response = model.generate_content(prompt)

            # ---------------- ATS EXTRACTION ----------------

            ats_score = 75

            match = re.search(
                r'ATS Score.*?(\d+)',
                response.text,
                re.IGNORECASE
            )

            if match:

                ats_score = int(match.group(1))

            st.success("✅ Analysis Complete")

            # ---------------- DASHBOARD ----------------

            col1, col2, col3 = st.columns(3)

            with col1:

                st.metric(
                    "ATS Score",
                    ats_score
                )

                st.progress(ats_score)

            with col2:

                st.metric(
                    "Skills Found",
                    len(found_skills)
                )

            with col3:

                st.metric(
                    "Target Role",
                    target_role
                )

            st.divider()

            # ---------------- REPORT ----------------

            st.subheader("🤖 CareerGPT Report")

            st.markdown(response.text)

            st.download_button(
                "📥 Download Report",
                response.text,
                file_name="CareerGPT_Report.txt",
                mime="text/plain"
            )

        except Exception as e:

            st.error(
                "Error while generating response"
            )

            st.code(str(e))