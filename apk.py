import streamlit as st

# -------------------------------
# Supervisors Database
# -------------------------------
supervisors = [
    {
        "id": "F001", "name": "Dr. Alwin Poulose", "research_area": "Deep Learning & Intelligent Systems",
        "topics": ["Localization", "Human Activity Recognition", "Facial Emotion Recognition", "Behavior Prediction"],
        "prerequisites": ["Linear Algebra", "Probability", "Signal Processing", "Python"],
        "location": "IISER TVM", "availability": "Open"
    },
    {
        "id": "F002", "name": "Dr. Dhanyamol Antony", "research_area": "Theoretical Computer Science",
        "topics": ["Algorithms", "Graph Theory"],
        "prerequisites": ["Discrete Mathematics", "Algorithms", "Graph Theory"],
        "location": "IISER TVM", "availability": "Open"
    },
    {
        "id": "F003", "name": "Dr. Laltu Sardar", "research_area": "Data Security & Cryptography",
        "topics": ["Advanced Cryptography", "Privacy Preserving Systems"],
        "prerequisites": ["Cryptography", "Computer Networks", "Mathematical Logic"],
        "location": "IISER TVM", "availability": "Open"
    },
    {
        "id": "F004", "name": "Dr. Mainak Adhikari", "research_area": "Distributed & Cloud Systems",
        "topics": ["Cloud Computing", "Edge Computing", "Distributed Machine Learning", "TinyML"],
        "prerequisites": ["Operating Systems", "Distributed Systems", "Machine Learning", "Python"],
        "location": "IISER TVM", "availability": "Open"
    },
    {
        "id": "F005", "name": "Dr. Priyanka Majumder", "research_area": "Statistics & Reliability",
        "topics": ["Survival Analysis", "Reliability Theory", "Statistical Inference"],
        "prerequisites": ["Statistics", "Probability", "Mathematical Modelling"],
        "location": "IISER TVM", "availability": "Open"
    },
    {
        "id": "F006", "name": "Dr. Raji Susan Mathew", "research_area": "Medical Image Analysis",
        "topics": ["Deep Learning", "MRI Analysis", "Image Reconstruction"],
        "prerequisites": ["Image Processing", "Deep Learning", "Python", "Linear Algebra"],
        "location": "IISER TVM", "availability": "Open"
    },
    {
        "id": "F007", "name": "Dr. Saptarshi Bej", "research_area": "Biomedical Data Science",
        "topics": ["Clinical Data Science", "Synthetic Data Generation", "Multi-modal Data Integration"],
        "prerequisites": ["Machine Learning", "Deep Learning", "Biostatistics", "Python"],
        "location": "IISER TVM", "availability": "Open"
    },
    {
        "id": "F008", "name": "Dr. Shyamal Ghosh", "research_area": "Statistical Modelling",
        "topics": ["Stochastic Modelling", "Reliability Theory", "Shock Models"],
        "prerequisites": ["Probability", "Statistics", "Stochastic Processes"],
        "location": "IISER TVM", "availability": "Open"
    },
    {
        "id": "F009", "name": "Dr. Suresh Chavhan", "research_area": "AI-assisted Communication & Networking",
        "topics": ["V2X", "6G Networks", "Autonomous Vehicles", "Edge AI"],
        "prerequisites": ["Communication Systems", "Signal Processing", "Machine Learning"],
        "location": "IISER TVM", "availability": "Open"
    },
    {
        "id": "F010", "name": "Dr. Zakaria Laskar", "research_area": "Computer Vision",
        "topics": ["Image Processing", "Object Detection", "Video Analysis"],
        "prerequisites": ["Linear Algebra", "Deep Learning", "Python", "Computer Vision"],
        "location": "IISER TVM", "availability": "Open"
    }
]

# -------------------------------
# Rule-based evaluation
# -------------------------------
def evaluate_supervisor(supervisor, student):
    score = 0
    gaps = []

    if supervisor["research_area"] in student["interests"]:
        score += 20

    topic_match = set(supervisor["topics"]).intersection(set(student["interests"]))
    score += 15 * len(topic_match)

    for prereq in supervisor["prerequisites"]:
        if prereq in student["studied_subjects"]:
            score += 10
        else:
            gaps.append(prereq)

    if supervisor["availability"] == "Open":
        score += 10

    if "India" in student["location_preference"]:
        score += 5

    return {
        "supervisor": supervisor["name"],
        "research_area": supervisor["research_area"],
        "topics": supervisor["topics"],
        "match_score": score,
        "subject_gaps": gaps,
        "recommendation_level": (
            "Strong" if score >= 60 else "Moderate" if score >= 40 else "Weak"
        )
    }

# -------------------------------
# Streamlit UI
# -------------------------------
st.set_page_config(page_title="Supervisor Recommendation", page_icon="🎓", layout="centered")
st.title("🎓 Supervisor Recommendation System (Rule-based)")

# Student Inputs
name = st.text_input("Your Name")
academic_level = st.selectbox("Academic Level", ["Undergraduate", "Masters", "PhD"])
location_pref = st.selectbox("Preferred Location", ["India", "Abroad"])

# Extract unique options
subject_options = sorted({subj for sup in supervisors for subj in sup["prerequisites"]})
interest_options = sorted({sup["research_area"] for sup in supervisors})

studied_subjects = st.multiselect("Select Subjects Studied", subject_options)
interests = st.multiselect("Select Research Interests", interest_options)

if st.button("🔍 Get Recommendations"):
    if not name or not studied_subjects or not interests:
        st.warning("⚠️ Please fill out all fields.")
    else:
        student_profile = {
            "name": name,
            "studied_subjects": studied_subjects,
            "interests": interests,
            "academic_level": academic_level,
            "location_preference": location_pref
        }

        recommendations = [evaluate_supervisor(sup, student_profile) for sup in supervisors]
        recommendations.sort(key=lambda x: x["match_score"], reverse=True)

        st.success(f"🎉 Hello {name}, here are your recommendations:")

        for rec in recommendations:
            st.subheader(f"🔹 {rec['supervisor']}")
            st.write(f"**Research Area:** {rec['research_area']}")
            st.write(f"**Topics:** {', '.join(rec['topics'])}")
            st.write(f"**Match Score:** {rec['match_score']}/100")
            st.write(f"**Subject Gaps:** {', '.join(rec['subject_gaps']) if rec['subject_gaps'] else 'None'}")
            st.write(f"**Recommendation Level:** {rec['recommendation_level']}")
            st.markdown("---")

