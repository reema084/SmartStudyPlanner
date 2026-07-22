from dotenv import load_dotenv
from google import genai
import os

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

for model in client.models.list():
    try:
        methods = getattr(model, "supported_actions", None)
        print(model.name, methods)
    except Exception:
        print(model.name)