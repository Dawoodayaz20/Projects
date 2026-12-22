#!/usr/bin/env python
import os
import sys
import warnings

from litellm import completion
# from chainlitcrew.crew import Chainlitcrew
from dotenv import load_dotenv
import chainlit as cl

load_dotenv()
MODEL = os.getenv("MODEL")
# This main file is intended to be a way for you to run your
# crew locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information

@cl.on_message
async def main(message: cl.Message):
    # Your custom logic goes here...
    user_message = {
        "role": "user",
        "content": message.content
    }
    
    response = completion(
        model=MODEL,
        messages=[user_message]
    )
    # Send a response back to the user
    await cl.Message(
        content=f"Received: {response['choices'][0]['message']['content']}",
    ).send()