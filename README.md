# Resume Optimiser

Finding a job is already hard enough. Tailoring your resume for every application can make it even more time-consuming.

I started building Resume Optimiser to make that process a little easier. The idea is to help job seekers understand how well their resume aligns with a particular job description, identify skills they might be missing, and see where they could improve before applying.

The project is currently a work in progress, with a focus on building the core resume analysis functionality first.

## What does it do?

The current version focuses on comparing a resume with a job description.

- **Resume upload:** Upload a resume in PDF format.
- **Text extraction:** Extract text from the uploaded PDF for further processing.
- **Resume parsing:** Process the extracted text to identify relevant skills and technologies.
- **Job description analysis:** Identify required and preferred skills from a job description.
- **Skill matching:** Compare the skills found in the resume against those requested in the job description.
- **Match score:** Calculate a percentage based on the required skills matched.
- **Skill gaps:** Highlight required and preferred skills that are missing from the resume.

## How it's built

I'm using the following technologies:

**Backend**
- Python – core application logic
- FastAPI – building the API and handling requests
- Pydantic – working with structured data
- pdfplumber – extracting text from PDF resumes

**Frontend**
- React – building the user interface
- Vite – frontend development environment

## Project structure

```text
Resume-Optimiser/
├── backend/
│   ├── app/
│   │   ├── algorithms/    # Skill matching and gap detection
│   │   ├── models/        # Resume and job description models
│   │   ├── parsers/       # Resume and job description parsing
│   │   ├── services/      # PDF extraction and analysis
│   │   └── main.py        # FastAPI application
│   └── requirements.txt
│
└── frontend/
    └── src/               # React application
```

## What's working so far?

The backend currently supports uploading a PDF resume, extracting and parsing its contents, and analysing it against a supplied job description.

The analysis returns a match score, matched skills, missing skills, detected technologies and identified skill gaps. I've also been testing the analysis logic with sample inputs.

A basic React interface is being developed to make these features accessible without needing to interact directly with the API.

## What's the goal?

The longer-term goal is to turn this into a simple, practical tool that helps people improve their resumes for specific opportunities.

Some features I'd like to explore next include:

- Providing more useful suggestions for improving resume content.
- Using AI to help tailor resume bullet points to a job description.
- Improving the accuracy of resume and skill extraction.
- Allowing users to download an updated version of their resume.
- Supporting additional resume formats.

This is an ongoing personal project, and I'm building it incrementally while learning more about backend development, API design and frontend integration.