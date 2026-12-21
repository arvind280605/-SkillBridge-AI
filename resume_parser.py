
import re
from PyPDF2 import PdfReader


SKILL_CATEGORIES = {
    "Programming Languages": [
        "Python", "Java", "C", "C++", "C#", "JavaScript",
        "TypeScript", "R", "PHP", "Kotlin", "Swift", "Dart",
        "Go", "Rust", "Ruby"
    ],

    "Data Analytics": [
        "SQL", "Excel", "Power BI", "Tableau", "DAX",
        "Statistics", "Data Analysis", "Data Visualization",
        "Business Intelligence", "NumPy", "Pandas"
    ],

    "AI and Machine Learning": [
        "Machine Learning", "Deep Learning", "TensorFlow",
        "PyTorch", "Scikit-learn", "NLP", "Natural Language Processing",
        "Computer Vision", "OpenCV", "LLM", "LangChain",
        "Generative AI", "Transformers", "Prompt Engineering",
        "MLflow"
    ],

    "Cloud and DevOps": [
        "AWS", "Azure", "GCP", "Google Cloud", "Docker",
        "Kubernetes", "Linux", "CI/CD", "Jenkins", "Ansible",
        "Cloud Computing", "Terraform", "Git", "GitHub",
        "Shell Scripting", "Monitoring"
    ],

    "Cybersecurity": [
        "Cybersecurity", "Networking", "SIEM", "Kali Linux",
        "Ethical Hacking", "Penetration Testing", "OWASP",
        "Firewalls", "Network Security", "Digital Forensics",
        "Security Testing", "Log Analysis", "Vulnerability Assessment"
    ],

    "Web and Mobile Development": [
        "HTML", "CSS", "React", "Node.js", "Express",
        "Angular", "Flutter", "Firebase", "Android",
        "iOS", "Xcode", "Swift", "REST API", "API Development",
        "Spring Boot", "Hibernate", ".NET"
    ],

    "Database and Data Engineering": [
        "MySQL", "PostgreSQL", "MongoDB", "Database Design",
        "ETL", "Apache Spark", "Spark", "Hadoop",
        "Airflow", "Data Warehousing", "Data Pipeline"
    ],

    "Software Development": [
        "OOP", "Data Structures", "Algorithms", "Selenium",
        "Automation", "Agile", "Software Testing",
        "API Testing", "JUnit"
    ]
}


def extract_resume_text(file):

    reader = PdfReader(file)

    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    return text


def extract_skills(text):

    found_skills = []

    for category, skills in SKILL_CATEGORIES.items():

        for skill in skills:

            pattern = (
                r"(?<![A-Za-z0-9+#.])"
                + re.escape(skill)
                + r"(?![A-Za-z0-9+#.])"
            )

            if re.search(pattern, text, re.IGNORECASE):

                if skill not in found_skills:
                    found_skills.append(skill)

    return found_skills


def identify_domains(found_skills):

    identified_domains = []

    for category, skills in SKILL_CATEGORIES.items():

        if any(
            skill.lower() in [s.lower() for s in found_skills]
            for skill in skills
        ):

            identified_domains.append(category)

    return identified_domains
