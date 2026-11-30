

import os
import time
from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Gemini API key not found!")
else:
    client = genai.Client(api_key=api_key)

    print("Welcome to Gemini AI Chatbot!")
    print("Type 'exit' to stop the chatbot.\n")

    while True:
        question = input("You: ")

        if question.lower() == "exit":
            print("Goodbye!")
            break

        for attempt in range(3):
            try:
                response = client.models.generate_content(
                    model="gemini-3.8-flash",
                    contents=question
                )

                print("\nGemini:", response.text, "\n")
                break

            except Exception as e:
                if "503" in str(e) and attempt < 2:
                    wait_time = 5 * (attempt + 1)
                    print(f"Server busy. Retrying in {wait_time} seconds...")
                    time.sleep(wait_time)
                else:
                    print("Error:", e)
                    break



