# Resume Optimiser
Finding a job is already hard enough. Tailoring your resume for every application can make it even more time-consuming, something which I as a university student and job-seeker, have found only too often. This application aims to fix just that issue: it is a analysis tool that compares a user's resume against a job description to identify relevant skills, highlight gaps and provide insights into how well the resume aligns with a role.

# Overview

The goal of this project is to simplify the process of tailoring resumes for different job applications. By comparing resume content with the requirements of a job description, users can better understand which skills they already demonstrate and which areas may need improvement.

# Features

PDF Resume Upload: Upload a resume in PDF format.

Text Extraction: Extract text from uploaded resumes using pdfplumber.

Resume Parsing: Identify relevant skills and technologies from resume content.

Job Description Parsing: Extract required and preferred skills from job descriptions.

Skill Matching: Compare resume skills against job requirements.

Match Score: Calculate a percentage based on matched required skills.

Skill Gap Detection: Identify missing required and preferred skills.

Tech Stack

Area

Technologies

Backend

Python, FastAPI

Data Validation

Pydantic

PDF Processing

pdfplumber

Frontend

React, Vite

Project Structure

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

# Current Implementation

The backend currently supports:

Uploading PDF resumes through a FastAPI endpoint.

Extracting and parsing resume content.

Parsing job descriptions to identify required and preferred skills.

Comparing resume skills with job requirements.

Returning analysis results, including match scores, matched skills, missing skills and detected technologies.

The analysis functionality has also been tested using sample inputs.

A basic React frontend is being developed to provide a user-friendly interface for uploading resumes and viewing analysis results.

Future Improvements

Improve resume parsing and skill extraction accuracy.

Introduce AI-assisted resume improvement suggestions.

Generate tailored resume bullet points based on job descriptions.

Support downloading updated resumes in PDF or DOCX format.

Expand support for different resume formats.

# Project Goal

Build a resume optimisation engine that helps job seekers understand job requirements, identify skill gaps and make more informed improvements to their resumes before applying