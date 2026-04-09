import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
LINEAR_API_KEY = os.getenv("LINEAR_API_KEY")