import os 
from dotenv import load_dotenv
from groq import Groq
import json
from pydantic import BaseModel

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key : raise ValueError("Groq API key is not found")
 
client = Groq(api_key = my_api_key)
model = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")

class Resume(BaseModel):
    name: str

    email: str

    skills: list[str]

    projects: list[str]

    experience: str

    match_percentage: int

    missing_skills: list[str]

    recommendation: str

    

    
resume_schema = Resume.model_json_schema()


def ask_llm(resume_text, job_description):

        system_prompt = f"""
You are an AI Resume Analyzer.

Compare the resume with the Job Description.

Extract:

1. Name
2. Email
3. Skills
4. Projects
5. Experience

Then analyze:

6. Match Percentage (0-100)
7. Missing Skills
8. Recommendation

Rules:

- Compare the resume against the job description.
- Match Percentage should be based on skills, projects and experience.
- Return ONLY valid JSON.
- Follow this schema:

{resume_schema}
"""

        user_prompt = f"""
Job Description

{job_description}


Resume

{resume_text}
"""

        messages = [
            {
                "role" : "system",
                "content" : system_prompt
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ]

        response = client.chat.completions.create(model = model , messages = messages , response_format = {
            "type" : "json_object"
        }
        )

        answer = response.choices[0].message.content

        data = json.loads(answer)

        resume = Resume(**data)

        return resume
        



        

        


        

