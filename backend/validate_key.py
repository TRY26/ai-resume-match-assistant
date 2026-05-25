import os
from google import genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

print("--- GEMINI API KEY VALIDATION ---")
if not api_key:
    print("❌ ERROR: GEMINI_API_KEY is not set in your environment or .env file.")
    print("Please make sure to create a file named '.env' in the backend folder containing:")
    print("GEMINI_API_KEY=your_actual_api_key")
else:
    print(f"🔑 Key detected: {api_key[:6]}...{api_key[-4:] if len(api_key) > 10 else ''}")
    print("⏳ Testing API call to Google Gemini...")
    try:
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents="Say 'API key is valid!' in one line."
        )
        print(f"✅ SUCCESS! Response from Gemini: {response.text.strip()}")
    except Exception as e:
        print("❌ ERROR calling Gemini API:")
        print(str(e))
