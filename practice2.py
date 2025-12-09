from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
clientKey = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=clientKey)

responses = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "user", "content": "Expalin Hygies as a home platform in 3 bullet point"}
    ]
)

print(responses.choices[0].message.content)