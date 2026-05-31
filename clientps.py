from openai import OpenAI
import os


OPENAI_API_KEY = os.getenv("api key")
client = OpenAI(
    api_key= OPENAI_API_KEY

)
def ask_ai(question):
    response = client.responses.create(
        model="gpt-4o-mini",
        input=[
            {
                "role": "system",
                "content": "You are Jarvis, a calm, intelligent and slightly witty AI assistant like in Iron Man."
            },
            {
                "role": "user",
                "content": question
            }
        ]
    )

    return response.output[0].content[0].text

reply = ask_ai("Introduce yourself.")
print(reply)
