import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

def summarize_text(text):
    if not text.strip():
        return "No research data available to summarize."

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=(
                "Summarize the following research into clear, concise bullet points. "
                "Highlight the most important facts, findings, and conclusions.\n\n"
                + text
            ),
        )

        return response.text

    except Exception as e:
        return f"Error while generating summary: {e}"