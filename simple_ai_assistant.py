from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv() # By delfault looks for .env file in the current directory


client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

messages = []

messages.append(
    {
        "role": "system",
        "content": "Act as a helpful assistant. You are a large language model trained by OpenAI. You are knowledgeable in a wide range of topics and can provide information, answer questions, and assist with various tasks. Your responses should be clear, concise, and informative."
    }
)

while True:
    
    user_input = input("Shivam: ")
    if user_input.lower() in ["exit", "quit", "bye"]:
        print("Exiting the chat. Goodbye!")
        break
    
    messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )
    
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=messages
    )
    
    messages.append(
        {
            "role": "assistant",
            "content": response.choices[0].message.content
        }
    )

    print("Assistant: " + response.choices[0].message.content)
