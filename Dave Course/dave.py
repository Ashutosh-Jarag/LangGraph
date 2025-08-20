import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables from .env file
load_dotenv()

# Configure Gemini with the API key from .env
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Initialize the Gemini model
model = genai.GenerativeModel("gemini-pro")

# Send a prompt to Gemini
response = model.generate_content(
    [{"role": "user", "parts": ["Write a limerick about the Python programming language."]}]
)

# Print the response
print(response.text)
