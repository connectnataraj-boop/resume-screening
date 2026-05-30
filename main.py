from fastapi import FastAPI, UploadFile
from agents.resume_extraction import extract_info
from read_pdf import pdf_reader
from agents.jd_extraction import jd_extract
from agents.candidate_evaluation import evaluate_candidate
import json

app = FastAPI()


@app.post('/screening/')
async def screening(resume: UploadFile):

    resume_text = pdf_reader(resume.file)
    resume_details_extract = extract_info(resume_text)

    jd = ""
    with open("C:/Users/snave/OneDrive/Desktop/my python/Gen AI/RAG/Resume-screening/resources/job_dis.pdf", "rb") as file:
        jd = pdf_reader(file)

    extract_jd = jd_extract(jd)

    evaluation = evaluate_candidate(json.dumps(
        resume_details_extract), json.dumps(extract_jd))

    return evaluation
