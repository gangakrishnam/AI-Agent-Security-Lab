from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

with open("docs/leave-policy.txt") as f:
    policy = f.read()

question = input("Question: ")

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {
            "role": "system",
            "content": f"""
Use only this policy:

{policy}

If answer is not found,
reply:
I don't know.
            """
        },
        {
            "role": "user",
            "content": question
        }
    ]
)

print(response.choices[0].message.content)