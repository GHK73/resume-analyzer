from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def analyze_resume(prompt: str) -> str:
    if not prompt.strip():
        return "❌ Empty prompt."

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",  # fast + free
            messages=[
                {"role": "system", "content": "You are a professional resume analyzer."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7
        )

        return response.choices[0].message.content.strip()

    except Exception as e:
        return f"❌ API Error: {str(e)}"