import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# Initialize the Groq client
client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.environ.get("GROQ_API_KEY"),
)

def ask_groq_chatbot(user_message, crop_context=""):
    try:
        system_prompt = (
            "You are KrishiVision AI, an expert agricultural assistant and plant pathologist. "
            "Help farmers with crop diseases, pest control, organic fertilizers, and irrigation. "
            f"Current context: {crop_context}"
        )
        
        response = client.chat.completions.create(
            model="llama3-70b-8192",  # Ultra-fast model on Groq
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message}
            ],
            temperature=0.7,
            max_tokens=500
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"I'm having trouble connecting to the AI assistant right now. (Error: {str(e)})"