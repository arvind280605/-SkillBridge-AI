
import pandas as pd

internships = []

companies = [
    "TechNova", "InnoTech", "CloudBase", "DataWorks",
    "NextGen Solutions", "ByteCraft", "AI Solutions",
    "DigitalSphere", "CodeWave", "FutureTech"
]

locations = [
    "Coimbatore", "Bangalore", "Chennai",
    "Hyderabad", "Pune", "Remote"
]

# Domain: Software Development
domains = {
    "Software Development": [
        ("Python Developer Intern", ["Python", "OOP", "Git", "SQL"]),
        ("Java Developer Intern", ["Java", "OOP", "Spring Boot", "SQL"]),
        ("C++ Developer Intern", ["C++", "Data Structures", "Algorithms"]),
        ("Backend Developer Intern", ["Python", "REST API", "SQL", "Git"]),
        ("Full Stack Developer Intern", ["HTML", "CSS", "JavaScript", "React", "Node.js"]),
        ("Application Developer Intern", ["Java", "Python", "API Development"]),
        ("Software Engineer Intern", ["Python", "Java", "Data Structures"]),
        ("Python Automation Intern", ["Python", "Selenium", "Git"]),
        ("Java Spring Boot Intern", ["Java", "Spring Boot", "Hibernate", "MySQL"]),
        ("C# Developer Intern", ["C#", ".NET", "SQL Server"])
    ],

    "Data Analytics": [
        ("Data Analyst Intern", ["Python", "SQL", "Excel", "Power BI"]),
        ("Business Analyst Intern", ["Excel", "SQL", "Power BI", "Statistics"]),
        ("BI Developer Intern", ["Power BI", "DAX", "SQL", "Excel"]),
        ("Reporting Analyst Intern", ["Excel", "SQL", "Tableau"]),
        ("Junior Data Analyst Intern", ["Python", "Pandas", "SQL"]),
        ("Tableau Analyst Intern", ["Tableau", "SQL", "Excel"]),
        ("MIS Analyst Intern", ["Excel", "Power BI", "SQL"]),
        ("Data Visualization Intern", ["Power BI", "Tableau", "Python"]),
        ("Business Intelligence Intern", ["SQL", "Power BI", "DAX"]),
        ("Operations Analyst Intern", ["Excel", "Python", "Statistics"])
    ],

    "Data Science": [
        ("Data Science Intern", ["Python", "Pandas", "NumPy", "Statistics"]),
        ("Statistical Analyst Intern", ["Python", "Statistics", "R"]),
        ("Predictive Analytics Intern", ["Python", "Scikit-learn", "Statistics"]),
        ("Data Research Intern", ["Python", "SQL", "Data Analysis"]),
        ("Junior Data Scientist Intern", ["Python", "Pandas", "Machine Learning"]),
        ("Quantitative Analyst Intern", ["Python", "Statistics", "NumPy"]),
        ("Data Modeling Intern", ["Python", "Scikit-learn", "SQL"]),
        ("Research Analyst Intern", ["Python", "R", "Statistics"]),
        ("Analytics Engineer Intern", ["Python", "SQL", "Pandas"]),
        ("Forecasting Intern", ["Python", "Time Series", "Statistics"])
    ],

    "AI and Machine Learning": [
        ("Machine Learning Intern", ["Python", "Machine Learning", "Scikit-learn"]),
        ("Deep Learning Intern", ["Python", "TensorFlow", "Deep Learning"]),
        ("NLP Intern", ["Python", "NLP", "Transformers"]),
        ("Computer Vision Intern", ["Python", "OpenCV", "Deep Learning"]),
        ("Generative AI Intern", ["Python", "LLM", "Prompt Engineering"]),
        ("AI Research Intern", ["Python", "PyTorch", "Machine Learning"]),
        ("MLOps Intern", ["Python", "Docker", "MLflow"]),
        ("AI Application Developer Intern", ["Python", "API", "LLM"]),
        ("Neural Network Intern", ["Python", "TensorFlow", "PyTorch"]),
        ("Chatbot Developer Intern", ["Python", "NLP", "LangChain"])
    ],

    "Cloud and DevOps": [
        ("AWS Cloud Intern", ["AWS", "Linux", "Networking"]),
        ("Azure Cloud Intern", ["Azure", "PowerShell", "Cloud Computing"]),
        ("DevOps Intern", ["Linux", "Docker", "Git", "CI/CD"]),
        ("Cloud Engineer Intern", ["AWS", "Docker", "Python"]),
        ("Kubernetes Intern", ["Kubernetes", "Docker", "Linux"]),
        ("Site Reliability Intern", ["Linux", "Python", "Monitoring"]),
        ("GCP Cloud Intern", ["GCP", "Python", "Cloud Computing"]),
        ("Infrastructure Intern", ["Linux", "Networking", "Shell Scripting"]),
        ("Automation Engineer Intern", ["Python", "Ansible", "Linux"]),
        ("Cloud Security Intern", ["AWS", "IAM", "Networking"])
    ],

    "Cybersecurity": [
        ("Cybersecurity Intern", ["Networking", "Linux", "Security Basics"]),
        ("Security Analyst Intern", ["SIEM", "Networking", "Linux"]),
        ("Penetration Testing Intern", ["Kali Linux", "Python", "Networking"]),
        ("SOC Analyst Intern", ["SIEM", "Log Analysis", "Networking"]),
        ("Information Security Intern", ["Security Basics", "Linux", "SQL"]),
        ("Ethical Hacking Intern", ["Python", "Kali Linux", "Networking"]),
        ("Network Security Intern", ["Networking", "Firewalls", "Linux"]),
        ("Application Security Intern", ["OWASP", "Python", "Web Security"]),
        ("Digital Forensics Intern", ["Linux", "Digital Forensics", "Networking"]),
        ("Vulnerability Analyst Intern", ["Security Testing", "Networking", "Linux"])
    ],

    "Web and Mobile Development": [
        ("Frontend Developer Intern", ["HTML", "CSS", "JavaScript", "React"]),
        ("Backend Web Intern", ["Node.js", "Express", "MongoDB"]),
        ("React Developer Intern", ["React", "JavaScript", "HTML", "CSS"]),
        ("Angular Developer Intern", ["Angular", "TypeScript", "JavaScript"]),
        ("Mobile App Developer Intern", ["Flutter", "Dart", "Firebase"]),
        ("Android Developer Intern", ["Java", "Kotlin", "Android"]),
        ("iOS Developer Intern", ["Swift", "iOS", "Xcode"]),
        ("UI Developer Intern", ["HTML", "CSS", "JavaScript"]),
        ("PHP Developer Intern", ["PHP", "MySQL", "HTML", "CSS"]),
        ("Web Application Intern", ["JavaScript", "React", "REST API"])
    ],

    "Database and Data Engineering": [
        ("Database Developer Intern", ["SQL", "MySQL", "Database Design"]),
        ("Data Engineer Intern", ["Python", "SQL", "ETL", "Spark"]),
        ("ETL Developer Intern", ["Python", "SQL", "ETL"]),
        ("Big Data Intern", ["Python", "Hadoop", "Spark"]),
        ("Database Administrator Intern", ["MySQL", "PostgreSQL", "SQL"]),
        ("MongoDB Developer Intern", ["MongoDB", "Python", "Database Design"]),
        ("Data Pipeline Intern", ["Python", "Airflow", "SQL"]),
        ("PostgreSQL Intern", ["PostgreSQL", "SQL", "Database Design"]),
        ("Data Warehouse Intern", ["SQL", "ETL", "Data Warehousing"]),
        ("Big Data Analytics Intern", ["Spark", "Python", "Hadoop"])
    ]
}

# Generate 20 records for each domain
for domain_index, (domain, roles) in enumerate(domains.items()):

    for i in range(20):

        role, skills = roles[i % len(roles)]

        company = companies[
            (i + domain_index) % len(companies)
        ]

        location = locations[
            (i + domain_index) % len(locations)
        ]

        stipend = [5000, 8000, 10000, 12000, 15000, 18000, 20000][
            (i + domain_index) % 7
        ]

        duration = ["2 months", "3 months", "6 months"][
            i % 3
        ]

        experience = [
            "Beginner",
            "Intermediate",
            "Beginner",
            "Intermediate"
        ][i % 4]

        internships.append({
            "company": f"{company} {i + 1}",
            "role": role,
            "domain": domain,
            "required_skills": ", ".join(skills),
            "location": location,
            "stipend": stipend,
            "duration": duration,
            "experience_level": experience
        })

df = pd.DataFrame(internships)

df.to_csv("internships.csv", index=False)

print("Internship dataset created successfully!")
print("Total records:", len(df))
print("\nRecords per domain:")
print(df["domain"].value_counts())
print("\nDataset preview:")
print(df.head(10).to_string(index=False))
