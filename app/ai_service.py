from openai import OpenAI
from app.config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

def generate_test_cases(user_story: str):
    prompt = f"""
You are a QA expert.

Analyze the below user story and generate test cases.

User Story:
{user_story}

Rules:
- Cover positive, negative, edge cases
- Include UI + API scenarios
- Include validations

Output format STRICTLY:
Test Case ID | Title | Preconditions | Steps | Expected Result | Priority

Generate at least 10 test cases.
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )

    return response.choices[0].message.content