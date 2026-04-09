import requests
from app.config import LINEAR_API_KEY

LINEAR_URL = "https://api.linear.app/graphql"

def fetch_linear_ticket(issue_id: str):
    headers = {
        "Authorization": f"Bearer {LINEAR_API_KEY}",
        "Content-Type": "application/json"
    }

    query = f"""
    {{
      issue(id: \"{issue_id}\") {{
        title
        description
      }}
    }}
    """

    response = requests.post(LINEAR_URL, json={"query": query}, headers=headers)
    data = response.json()

    issue = data["data"]["issue"]
    return issue["title"], issue["description"]