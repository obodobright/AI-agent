from openai import  OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
clientKey = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=clientKey)

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "user", "content": "What is AI exactly?"}
    ]
)
# print(response.choices[0].message["content"])
print(response)