from models.resume import Resume


resume = Resume(
    name="Shree",
    email="shree@email.com",
    skills=[
        "Python",
        "FastAPI",
        "React"
    ],
    education=[
        "Bachelor of Software Engineering"
    ],
    experience=[
        "Software Engineering Intern"
    ],
    projects=[
        "Security Log Analyzer"
    ],
    certifications=[
        "AWS Cloud Practitioner"
    ]
)


print(resume)