import openai
import pandas as pd

openai.api_key = "YOUR_API_KEY"

def generate_test_cases(user_story):
    prompt = f"""
You are a QA expert.

Analyze the below user story and generate test cases.
- Cover positive, negative, edge cases
- Include boundary values
- Include UI and API scenarios
- Include validation scenarios
- Include error handling
User Story:
{user_story}

Generate output in this format:
Test Case ID | Title | Preconditions | Steps | Expected Result | Priority

Return at least 8-10 test cases.
"""

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )

    return response['choices'][0]['message']['content']


def convert_to_csv(text_output):
    rows = []
    for line in text_output.split("\n"):
        if "|" in line:
            cols = [col.strip() for col in line.split("|")]
            rows.append(cols)

    df = pd.DataFrame(rows[1:], columns=rows[0])  # skip header row
    df.to_csv("test_cases.csv", index=False)
    print("✅ CSV file generated: test_cases.csv")


# 🔹 Paste Linear ticket here
user_story = """
User should be able to login using email and password.
System should show error for invalid credentials.
Forgot password option should be available.
"""

output = generate_test_cases(user_story)
print(output)

convert_to_csv(output)