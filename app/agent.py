from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

question = input("Ask me something: ")

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {
            "role": "system",
            "content": "You are an HR assistant."
        },
        {
            "role": "user",
            "content": question
        }
    ]
)

print(response.choices[0].message.content)