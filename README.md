
# AI Career Recommendation System

An AI-based career recommendation application that helps students identify suitable career paths based on their technical skills and career interests.

## Features

- Career recommendations based on technical skills.
- Career interest matching.
- Skill gap analysis.
- Career readiness score.
- Personalized learning roadmaps.
- Career match comparison charts.
- Downloadable career recommendation reports.
- SQLite database for saving user profiles and recommendations.

## Technologies Used

- Python
- Pandas
- Scikit-learn
- Streamlit
- SQLite
- TF-IDF Vectorization
- Cosine Similarity

## Project Structure

```text
AI-Career-Recommendation-System/
│
├── app.py
├── recommender.py
├── database.py
├── career_dataset.csv
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/Nirishakaruppaiah/AI-Career-Recommendation-System.git
```

2. Navigate to the project directory:

```bash
cd AI-Career-Recommendation-System
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the environment on Windows:

```bash
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Run the application:

```bash
streamlit run app.py
```

## How It Works

The application uses TF-IDF vectorization and cosine similarity to compare student skills with career skill requirements.

It combines skill similarity and career interest matching to calculate an overall recommendation score.

It also identifies existing and missing skills and calculates a career readiness percentage based on the required skills.

## Author

Nirisha K
