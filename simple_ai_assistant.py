import json
import requests
from openai import OpenAI
from dotenv import load_dotenv
import os

from tools import TOOLS, FUNCTION_NAME_TO_FUNCTION_MAP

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
        messages=messages,
        tools=TOOLS
    )
    
    msg = response.choices[0].message
    if msg.tool_calls:
        messages.append(msg)
        for tool_call in msg.tool_calls:
            func_name = tool_call.function.name
            func_args = json.loads(tool_call.function.arguments or "{}")
            
            fn = FUNCTION_NAME_TO_FUNCTION_MAP[func_name]
            result = fn(**func_args)
            
            messages.append(
                {
                    "role": "tool",
                    "tool_id": tool_call.id,
                    "content": str(result)
                }  
            )
        #2nd call to the model after tool execution
        response = client.chat.completions.create(
            model=os.getenv("MODEL"),
            messages=messages,
            tools=TOOLS
        )
        
        msg = response.choices[0].message
        
    messages.append(
        {
            "role": "assistant",
            "content": msg.content
        }
    )
    
    print(f"Assistant: {msg.content}")