# Resume Optimiser

Finding a job is already hard enough. Tailoring your resume for every application can make it even more time-consuming, as I have personally experienced being a university student and job-seeker. I started building Resume Optimiser to make that process a little easier. The idea is to help job seekers understand how well their resume aligns with a particular job description, identify skills they might be missing, and see where they could improve before applying. Finally, the application  generates a customised tailored version that better highlights their relevant experience and skills.

## What does it do?

- **Resume upload:** Upload a resume in PDF format.
- **Text extraction:** Extract text from the uploaded PDF for further processing.
- **Resume parsing:** Process the extracted text to identify relevant skills and technologies.
- **Job description analysis:** Identify required and preferred skills from a job description.
- **Skill matching:** Compare the skills found in the resume against those requested in the job description.
- **Match score:** Calculate a percentage based on the required skills matched.
- **Skill gaps:** Highlight required and preferred skills that are missing from the resume.
- **Updated resume:** Provide a tailored resume to download in either PDF/Word format

## How it's built

The following technologies were used:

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
│   │   ├── algorithms/    
│   │   ├── models/       
│   │   ├── parsers/       
│   │   ├── services/      
│   │   └── main.py        
│   └── requirements.txt
│
└── frontend/
    └── src/              
```

## What's working?

The backend currently supports uploading a PDF resume, extracting and parsing its contents, and analysing it against a supplied job description.

The analysis returns a match score, matched skills, missing skills, detected technologies and identified skill gaps. I've also been testing the analysis logic with sample inputs. 


## What's the goal?

The goal is to use this as a simple, practical tool that helps people improve their resumes for specific opportunities.

Some features I'd like to explore next include:

- Providing more useful suggestions for improving resume content
- Improving the accuracy of resume and skill extraction
- Allowing users to download an updated version of their resume
- Supporting additional resume formats

This is an complete personal project, and I'm building it while learning more about backend development, API design and frontend integration.