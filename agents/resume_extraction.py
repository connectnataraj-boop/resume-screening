from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
import os
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from typing import List, Optional

load_dotenv()


class Extract_text(BaseModel):
    name: Optional[str] = Field(
        default=None, description="The full name of the person")
    email: Optional[str] = Field(default=None, description="Email address")
    phone: Optional[str] = Field(default=None,
                                 description="The contact number of the person")
    education: Optional[str] = Field(
        default=None, description="Educational qualification")
    work_experience: Optional[int] = Field(default=None,
                                           description="Years of work experience as integer")
    skills: Optional[List[str]] = Field(default=[],
                                        description="List of key skills mentioned")
    certifications: Optional[List[str]] = Field(default=None,
                                                description="List of certifications")


def extract_info(text: str) -> Extract_text:

    llm = ChatGroq(
        api_key=os.getenv("LLAMA_API_KEY"),
        model="openai/gpt-oss-120b",
        temperature=0.0
    )

    structured_llm = llm.with_structured_output(Extract_text)

    prompts = ChatPromptTemplate.from_messages([
        ('system', 'You are an expert in resume screening.Use null if value is missing. Your task is to extract relevant details from a resume.'),
        ('human', '{text}')
    ])

    extraction_chain = prompts | structured_llm
    result = extraction_chain.invoke({"text": text})

    return result.model_dump()
