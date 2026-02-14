from dotenv import load_dotenv
import os
from openai import OpenAI, OpenAIError, RateLimitError

load_dotenv(dotenv_path=".env", override=True)

# print("DEBUG KEY =", os.getenv("OPENAI_API_KEY"))

api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=api_key)

def explain(resume_text, job_description):
    prompt = f"""
    Compare the following resume with the job description.
    Give strengths, weaknesses, and a match score.

    Resume:
    {resume_text}

    Job Description:
    {job_description}
    """
    try:
        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.5
        )
        return response.choices[0].message.content

    except RateLimitError:
        # Quota exceeded → return a mock response
        return "Quota exceeded. Cannot generate explanation right now. [Mock response]"

    except OpenAIError as e:
        # Catch any other OpenAI errors
        return f"OpenAI API error: {e}"
