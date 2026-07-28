from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
import os
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from typing import List, Optional

load_dotenv()


class Extract_text(BaseModel):
    min_work_experience: Optional[int] = Field(default=None,
                                               description="Years of work experience as integer")
    max_work_experience: Optional[int] = Field(default=None,
                                               description="Years of work experience as integer")
    skills: Optional[List[str]] = Field(default=[],
                                        description="List of key skills mentioned")


def jd_extract(text: str) -> Extract_text:

    llm = ChatGroq(
        api_key=os.getenv("LLAMA_API_KEY"),
        model="openai/gpt-oss-120b",
        temperature=0.0
    )

    structured_llm = llm.with_structured_output(Extract_text)

    prompts = ChatPromptTemplate.from_messages([
        ('system', 'You are an expert filtering required skills and experience from given job discription. Your task is to extract relevant details from a job discription.If experience is no as range,for example,5+ years,consider it as minimum work experience 5 and maximum work experience as 8(assume3+ years as maximum)'),
        ('human', '{text}')
    ])

    extraction_chain = prompts | structured_llm
    result = extraction_chain.invoke({"text": text})

    return result.model_dump()
