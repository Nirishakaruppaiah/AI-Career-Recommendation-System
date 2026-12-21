
import re
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ==========================================
# 1. LOAD CAREER DATASET
# ==========================================

data = pd.read_csv("career_dataset.csv")

data["Skills"] = data["Skills"].fillna("")
data["Interest"] = data["Interest"].fillna("")
data["Description"] = data["Description"].fillna("")


# ==========================================
# 2. TF-IDF VECTORIZATION
# ==========================================

vectorizer = TfidfVectorizer()

skill_vectors = vectorizer.fit_transform(data["Skills"])


# ==========================================
# 3. SKILL PROCESSING
# ==========================================

skill_aliases = {
    "machine laerning": "machine learning",
    "machine learnig": "machine learning",
    "javscript": "javascript",
    "reactjs": "react",
    "springboot": "spring boot"
}

skill_catalog = sorted(
    {
        skill.strip().lower()
        for career_skills in data["Skills"]
        for skill in career_skills.split(",")
        if skill.strip()
    },
    key=len,
    reverse=True
)


def clean_skills(skill_text):

    text = skill_text.lower()

    for wrong, correct in skill_aliases.items():

        text = re.sub(
            rf"(?<!\w){re.escape(wrong)}(?!\w)",
            correct,
            text
        )

    found_skills = set()

    for skill in skill_catalog:

        pattern = rf"(?<!\w){re.escape(skill)}(?!\w)"

        if re.search(pattern, text):

            found_skills.add(skill)

    return found_skills


# ==========================================
# 4. LEARNING ROADMAP
# ==========================================

learning_resources = {

    "python": [
        "Learn Python syntax and fundamentals",
        "Practice functions, loops and OOP",
        "Build small Python projects"
    ],

    "sql": [
        "Learn SQL queries and filtering",
        "Practice joins and subqueries",
        "Learn database design"
    ],

    "machine learning": [
        "Study supervised and unsupervised learning",
        "Practice Scikit-learn algorithms",
        "Build a prediction project"
    ],

    "statistics": [
        "Learn mean, median and standard deviation",
        "Study probability and distributions",
        "Practice statistical analysis"
    ],

    "pandas": [
        "Learn DataFrames and Series",
        "Practice data cleaning",
        "Perform exploratory data analysis"
    ],

    "deep learning": [
        "Understand neural network fundamentals",
        "Learn TensorFlow or PyTorch",
        "Build a deep learning project"
    ],

    "nlp": [
        "Learn text preprocessing",
        "Study tokenization and embeddings",
        "Build an NLP application"
    ],

    "html": [
        "Learn HTML structure and elements",
        "Practice forms and semantic HTML"
    ],

    "css": [
        "Learn selectors and styling",
        "Practice Flexbox and Grid",
        "Build responsive web pages"
    ],

    "javascript": [
        "Learn JavaScript fundamentals",
        "Practice DOM manipulation",
        "Build interactive web applications"
    ],

    "react": [
        "Learn React components and JSX",
        "Practice props and state",
        "Build a React application"
    ],

    "java": [
        "Learn Java fundamentals and OOP",
        "Practice collections and exception handling",
        "Build Java applications"
    ],

    "spring boot": [
        "Learn Spring Boot fundamentals",
        "Build REST APIs",
        "Practice Spring Data JPA"
    ],

    "excel": [
        "Learn formulas and functions",
        "Practice Pivot Tables",
        "Learn data visualization"
    ],

    "power bi": [
        "Learn Power BI fundamentals",
        "Practice data transformation",
        "Create interactive dashboards"
    ],

    "tensorflow": [
        "Learn TensorFlow basics",
        "Build and train neural networks"
    ],

    "scikit-learn": [
        "Learn preprocessing techniques",
        "Practice model training and evaluation"
    ],

    "aws": [
        "Learn cloud computing fundamentals",
        "Explore AWS core services",
        "Deploy a sample application"
    ],

    "linux": [
        "Learn Linux commands",
        "Practice file and process management"
    ],

    "networking": [
        "Learn networking fundamentals",
        "Study TCP/IP and network protocols"
    ],

    "security": [
        "Learn cybersecurity fundamentals",
        "Study common security threats",
        "Practice defensive security"
    ]
}


# ==========================================
# 5. GENERATE LEARNING ROADMAP
# ==========================================

def generate_roadmap(missing_skills):

    roadmap = {}

    for skill in missing_skills:

        roadmap[skill] = learning_resources.get(
            skill.lower(),
            [
                f"Learn the fundamentals of {skill}",
                f"Practice {skill} with hands-on exercises",
                f"Build a small project using {skill}"
            ]
        )

    return roadmap


# ==========================================
# 6. CAREER RECOMMENDATION FUNCTION
# ==========================================

def recommend_career(student_skills, student_interest):

    student_vector = vectorizer.transform(
        [student_skills]
    )

    skill_scores = cosine_similarity(
        student_vector,
        skill_vectors
    )[0]

    interest_scores = (
        data["Interest"].str.strip().str.lower()
        == student_interest.strip().lower()
    ).astype(float).values

    final_scores = (
        0.7 * skill_scores
        + 0.3 * interest_scores
    )

    student_skill_set = clean_skills(student_skills)

    recommendations = data.copy()

    recommendations["Skill Similarity"] = skill_scores
    recommendations["Match Score"] = final_scores

    # ======================================
    # SKILL GAP ANALYSIS AND READINESS SCORE
    # ======================================

    missing_skill_list = []
    existing_skill_list = []
    readiness_score_list = []

    for career_skills in recommendations["Skills"]:

        required_skills = clean_skills(career_skills)

        existing = sorted(
            student_skill_set.intersection(required_skills)
        )

        missing = sorted(
            required_skills - student_skill_set
        )

        # Calculate readiness percentage
        readiness_score = (
            len(existing) / len(required_skills) * 100
            if required_skills else 0
        )

        existing_skill_list.append(existing)
        missing_skill_list.append(missing)
        readiness_score_list.append(readiness_score)

    recommendations["Existing Skills"] = existing_skill_list
    recommendations["Missing Skills"] = missing_skill_list
    recommendations["Readiness Score"] = readiness_score_list

    # ======================================
    # SORT RECOMMENDATIONS
    # ======================================

    recommendations = recommendations.sort_values(
        by="Match Score",
        ascending=False
    )

    # Return top three careers
    return recommendations[
        [
            "Career",
            "Description",
            "Skills",
            "Skill Similarity",
            "Match Score",
            "Existing Skills",
            "Missing Skills",
            "Readiness Score"
        ]
    ].head(3).reset_index(drop=True)
