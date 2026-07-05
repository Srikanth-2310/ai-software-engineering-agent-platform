# import google.generativeai as genai
# from dotenv import load_dotenv
# import os

# load_dotenv()

# api_key = os.getenv("GEMINI_API_KEY")

# print("API Key Loaded:", api_key[:10] + "...")

# genai.configure(api_key=api_key)

# model = genai.GenerativeModel("gemini-2.5-flash")

# response = model.generate_content(
#     "Generate 5 modules for a Hospital Management System."
# )

# print(response.text)


from llm.llm_manager import LLMManager


manager = LLMManager("gemini")

response = manager.generate(
    "Say hello in one short sentence."
)

print(response)