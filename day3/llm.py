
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
prompt1 = "Do you know India?"
prompt2 = "Do you know mumbai?"
prompt3 = "What is physics?"


prompts = [prompt1,prompt2,prompt3]

for prompt in prompts:
    message = {
    "role": role,
    "content": prompt
}
    messages = [message]
    response = client.chat.completions.create(
    model=model,
    messages=messages,
    temperature=2,
    max_tokens=50
    )
    usuage = response.usage
    print(f"prompt : {prompt}, completion token : {usuage.completion_tokens}, total token:{usuage.total_tokens}, finish reason: {response.choices[0].finish_reason}")

# System message
"""
System_message = {
    "role": "system",
    "content": "You are a helpful AI assistant."
}

# User message


messages = [System_message, message]



print("#######################################")

answer = response.choices[0].message.content
print(answer)"""
