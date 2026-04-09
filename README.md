"""
# AI Test Case Generator

## Setup

1. Clone repo
2. Create .env file:
   OPENAI_API_KEY=your_key
   LINEAR_API_KEY=your_key

3. Install dependencies:
   pip install -r requirements.txt

## Run Backend
uvicorn app.main:app --reload

## Run UI
streamlit run ui/streamlit_app.py

## Usage
- Paste user story OR enter Linear issue ID
- Generate test cases
- Download CSV

## Future Enhancements
- Playwright test generation
- Allure report integration
- CI/CD pipeline
"""