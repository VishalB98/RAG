from langchain_google_genai import GoogleGenerativeAI
import os
from dotenv import load_dotenv

load_dotenv()

llm = GoogleGenerativeAI(model="gemini-3.5-flash", api_key=os.getenv("GEMINI_API_KEY"))
print(llm.invoke("Tell me a joke"))
