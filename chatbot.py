import os

from dotenv import load_dotenv
from google import genai
from google.genai import errors, types

load_dotenv()  # .env file nundi key load chestundi

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = "gemini-3.8-flash"
SYSTEM = "You are a helpful study assistant for a college student."


def ask_llm(prompt, system=SYSTEM):
    """Oka prompt pampi, text reply return chestundi."""
    try:
        client = genai.Client(api_key=API_KEY)
        response = client.models.generate_content(
            model=MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(system_instruction=system),
        )
        return response.text or "No answer came back. Please rephrase your question."
    except errors.APIError as e:
        if e.code == 429:
            return "Free-tier limit reached. Wait a while and try again."
        return f"API error ({e.code}). Check your API key and model name."
    except Exception:
        return "Could not reach the API. Check your internet connection and setup."


def main():
    if not API_KEY:
        print("GEMINI_API_KEY not found. Add it to your .env file.")
        return

    subject = input("Which subject? (e.g. Python, DBMS; Enter to skip): ").strip()
    system = SYSTEM
    if subject:
        system += f" Keep your answers focused on {subject}."

    print("StudyBuddy ready! Type 'quit' to exit.")
    while True:
        question = input("\nYou: ").strip()
        if question.lower() == "quit":
            print("Bye, happy studying!")
            break
        if question:
            print("StudyBuddy:", ask_llm(question, system))


if __name__ == "__main__":
    main()
