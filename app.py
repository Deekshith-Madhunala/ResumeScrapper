# app.py
import os
import shutil
from fastapi import FastAPI, UploadFile, File
from dotenv import load_dotenv

from utils.resume_reader import read_resume
from scraper.job_scraper import scrape_job_description
from resume.resume_generator import generate_tailored_resume_api  # Gemini version

load_dotenv()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

app = FastAPI()

# You can keep your resilient requests session for scraping if needed
import requests
session = requests.Session()

# Dummy function for extracting job links from Excel (replace with your logic)
from utils.excel_reader import extract_job_links

@app.post("/process-jobs", summary="Process Excel, scrape JDs and generate tailored resumes")
async def process_jobs(file: UploadFile = File(...), master_resume: UploadFile = File(...)):
    """
    Upload Excel file and MASTER RESUME (PDF/Word). 
    Scrapes Job Descriptions and returns tailored resumes using Gemini API.
    """
    try:
        # Save uploaded files
        excel_path = os.path.join(UPLOAD_DIR, file.filename)
        with open(excel_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        resume_path = os.path.join(UPLOAD_DIR, master_resume.filename)
        with open(resume_path, "wb") as buffer:
            shutil.copyfileobj(master_resume.file, buffer)

        # Extract job URLs and companies
        job_entries = extract_job_links(excel_path)
        results = []

        # Read master resume text
        master_text = read_resume(resume_path)

        for entry in job_entries:
            url = entry.get("url")
            company = entry.get("company", "")

            # Scrape JD
            jd_text = scrape_job_description(url)

            # Generate tailored resume using Gemini
            try:
                tailored_resume = generate_tailored_resume_api(master_text, jd_text)
            except Exception as e:
                tailored_resume = f"Error generating resume: {e}"

            results.append({
                "url": url,
                "company": company,
                "job_description": jd_text,
                "tailored_resume": tailored_resume
            })

        return {"message": "Jobs processed successfully", "jobs": results}

    except Exception as e:
        return {"message": f"Error: {e}"}
