from google import genai
from config.settings import GEMINI_API_KEY

client = genai.Client(api_key = GEMINI_API_KEY)

def analyze_resume(prompt):
    response = client.models.generate_content(
        model = "gemini-1.5-flash",
        contents = prompt
    )
    return response.text