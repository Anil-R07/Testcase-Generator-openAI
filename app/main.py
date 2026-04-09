from fastapi import FastAPI
from app.linear_service import fetch_linear_ticket
from app.ai_service import generate_test_cases
from app.csv_service import text_to_csv

app = FastAPI()


@app.get("/generate-from-linear")
def generate_from_linear(issue_url: str):
    try:
        # Extract issue ID from URL
        issue_id = issue_url.split("/")[-2]

        title, description = fetch_linear_ticket(issue_id)
        user_story = f"{title}\n{description}"

        ai_output = generate_test_cases(user_story)
        file_name = text_to_csv(ai_output)

        return {
            "message": "Test cases generated",
            "file": file_name,
            "preview": ai_output
        }

    except Exception as e:
        return {
            "error": str(e)
        }


@app.post("/generate-from-text")
def generate_from_text(user_story: str):
    try:
        ai_output = generate_test_cases(user_story)
        file_name = text_to_csv(ai_output)

        return {
            "message": "Test cases generated",
            "file": file_name,
            "preview": ai_output
        }

    except Exception as e:
        return {
            "error": str(e)
        }