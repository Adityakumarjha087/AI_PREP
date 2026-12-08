
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API key kaha hai bhai")

client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-120b"

role = "user"
prompt = "Do you know India?"

# System message
System_message = {
    "role": "system",
    "content": "You are a helpful AI assistant."
}

# User message
message = {
    "role": role,
    "content": prompt
}

messages = [System_message, message]

response = client.chat.completions.create(
    model=model,
    messages=messages,
    temperature=2
)

print("#######################################")

answer = response.choices[0].message.content
print(answer)
