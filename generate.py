
import os
from dotenv import load_dotenv
import google.generativeai as genai

from prompts import RAG_PROMPT_TEMPLATE

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Error: Could not find GEMINI_API_KEY. Check your .env file.")
    exit()

genai.configure(api_key=api_key)

def get_ai_response(retrieved_text, user_question):
    """Formats the prompt and generates a response from Gemini."""
    
    model = genai.GenerativeModel('gemini-2.5-flash')

    final_prompt = RAG_PROMPT_TEMPLATE.format(
        context=retrieved_text,
        question=user_question
    )

    print("Sending prompt to Gemini...\n")
    
    try:
        response = model.generate_content(final_prompt)
        return response.text
    except Exception as e:
        return f"An error occurred: {e}"

if __name__ == "__main__":
    
    sample_context = """
    The 'Amaze' smartwatch features a 7-day battery life, heart rate monitoring, 
    and is water-resistant up to 50 meters. It does not have built-in GPS.
    """
    
    sample_question = "Can I use the Amaze watch to track my runs with GPS?"
    
    print("--- Starting Generation Test ---")
    print(f"Question: {sample_question}")
    print("-" * 30)
    
    answer = get_ai_response(retrieved_text=sample_context, user_question=sample_question)
    
    print(answer)
    print("\n--- Test Complete ---")