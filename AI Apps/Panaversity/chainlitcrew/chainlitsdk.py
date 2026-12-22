import chainlit as cl
from agents import Agent, RunConfig, AsyncOpenAI, OpenAIChatCompletionsModel, Runner
from dotenv import load_dotenv, find_dotenv
import os 

load_dotenv(find_dotenv())

gemini_api = os.getenv("GEMINI_API_KEY")
Model= os.getenv("MODEL")



def run_chain():
    provider = AsyncOpenAI(
    api_key=gemini_api,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"     
    )

    model = OpenAIChatCompletionsModel(
        model=Model,
        provider=provider
    )
    # run_config=run_config
    run_config = RunConfig(
        model=model,
        model_provider=provider,
        tracing_disabled=True
    )

    agent=Agent(
        instructions="You are a helpful assistant that can answer questions regarding AI.",
        name="AI Assistant"
    )

    result = Runner.run_sync(
        input="Best framework for creating Ai agents?",
        run_config=run_config
    )
    print(result)

# @cl.on_message 
# async def handle_message(message: cl.Message):
#     await cl.Message(content=f"Hello {message.content}").send()