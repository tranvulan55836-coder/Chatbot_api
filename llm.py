from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

SYSTEM_PROMPT = """
You are a helpful AI assistant.
"""


def chat_with_ai(history):
    messages = [
                   {
                       "role": "system",
                       "content": SYSTEM_PROMPT
                   }
               ] + history

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=messages
    )

    return response.choices[0].message.content
