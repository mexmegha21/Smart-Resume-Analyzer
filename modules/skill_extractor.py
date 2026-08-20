import re


SKILL_ALIASES = {
    "Python": [
        "python"
    ],

    "Java": [
        "java"
    ],

    "C": [
        "c"
    ],

    "C++": [
        "c++",
        "cpp"
    ],

    "SQL": [
        "sql"
    ],

    "MySQL": [
        "mysql"
    ],

    "PostgreSQL": [
        "postgresql",
        "postgres"
    ],

    "HTML": [
        "html",
        "html5"
    ],

    "CSS": [
        "css",
        "css3"
    ],

    "JavaScript": [
        "javascript",
        "js"
    ],

    "React": [
        "react",
        "reactjs",
        "react.js"
    ],

    "Node.js": [
        "node.js",
        "nodejs"
    ],

    "Artificial Intelligence": [
        "artificial intelligence",
        "ai"
    ],

    "Machine Learning": [
        "machine learning",
        "ml"
    ],

    "Deep Learning": [
        "deep learning",
        "dl"
    ],

    "Data Science": [
        "data science"
    ],

    "Data Analysis": [
        "data analysis",
        "data analytics"
    ],

    "Natural Language Processing": [
        "natural language processing",
        "nlp"
    ],

    "Computer Vision": [
        "computer vision",
        "cv"
    ],

    "TensorFlow": [
        "tensorflow"
    ],

    "Keras": [
        "keras"
    ],

    "PyTorch": [
        "pytorch"
    ],

    "Scikit-learn": [
        "scikit-learn",
        "scikit learn",
        "sklearn"
    ],

    "Pandas": [
        "pandas"
    ],

    "NumPy": [
        "numpy"
    ],

    "Matplotlib": [
        "matplotlib"
    ],

    "Power BI": [
        "power bi",
        "powerbi"
    ],

    "Tableau": [
        "tableau"
    ],

    "Excel": [
        "excel",
        "microsoft excel"
    ],

    "Git": [
        "git"
    ],

    "GitHub": [
        "github"
    ],

    "Docker": [
        "docker"
    ],

    "AWS": [
        "aws",
        "amazon web services"
    ],

    "Azure": [
        "azure",
        "microsoft azure"
    ],

    "Streamlit": [
        "streamlit"
    ],

    "Flask": [
        "flask"
    ],

    "FastAPI": [
        "fastapi",
        "fast api"
    ],

    "OpenCV": [
        "opencv",
        "open cv"
    ]
}


def contains_skill(text, alias):
    """
    Check whether a skill alias appears as a complete term.

    This prevents false matches such as detecting
    'C' inside words like 'communication'.
    """

    escaped_alias = re.escape(alias)

    pattern = rf"(?<!\w){escaped_alias}(?!\w)"

    return re.search(
        pattern,
        text,
        flags=re.IGNORECASE
    ) is not None


def extract_skills(text):
    """
    Extract technical skills from text.

    Args:
        text (str): Resume or job description text

    Returns:
        list: Detected standardized skill names
    """

    if not text:
        return []

    detected_skills = []

    for skill_name, aliases in SKILL_ALIASES.items():

        for alias in aliases:

            if contains_skill(text, alias):

                detected_skills.append(skill_name)

                break

    return sorted(set(detected_skills))