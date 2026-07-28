from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
from typing import List
import os
from dotenv import load_dotenv
from candidate_evaluation_prompt import Candidate_evaluation

load_dotenv()


class CandidateEvaluation(BaseModel):
    candidate_status: str = Field(..., description="'selected' or 'rejected'")
    reason: str = Field(...,
                        description="Explain the reason in detail, minimum 2-3 lines")
    matched_skills: List[str] = Field(default_factory=list)
    skills_matched_percentage: float = Field(..., ge=0, le=100)
    work_experience: int = Field(..., ge=0, description="Years of experience")


def evaluate_candidate(resume_details: str, jd: str):

    llm = ChatGroq(
        api_key=os.getenv("LLAMA_API_KEY"),
        model="openai/gpt-oss-120b",
        temperature=0.0
    )

    structured_llm = llm.with_structured_output(CandidateEvaluation)

    prompt = ChatPromptTemplate.from_messages([
        ('system', Candidate_evaluation),
        ('human', 'Evaluate the candidate for the job.')
    ])

    try:
        response_chain = prompt | structured_llm
        result: CandidateEvaluation = response_chain.invoke({
            "resume_details_extract": resume_details,
            "extract_jd": jd
        })

        return result.model_dump()

    except Exception as e:
        return {"error": str(e)}
