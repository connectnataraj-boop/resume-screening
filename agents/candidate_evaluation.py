from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
import os
import re
import json
from dotenv import load_dotenv
from typing import List, Optional
from candidate_evaluation_prompt import Candidate_evaluation

load_dotenv()


def evaluate_candidate(resume_details: str, jd: str):

    llm = ChatGroq(api_key=os.getenv("LLAMA_API_KEY"),
                   model="llama-3.3-70b-versatile", temperature=0.0,)

    prompt = ChatPromptTemplate.from_messages([
        ('system', Candidate_evaluation),
        ('human', 'Evaluate the candidate for the job.')
    ])

    try:
        response_chain = prompt | llm
        result = response_chain.invoke({
            "resume_details_extract": resume_details,
            "extract_jd": jd
        })

        raw = result.content

        match = re.search(r'\{.*\}', raw, re.DOTALL)
        if match:
            return json.loads(match.group())
        return {"error": "Could not parse response", "raw": raw}

    except Exception as e:
        return {"error": str(e)}
