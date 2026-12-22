from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel, function_tool
from agents.run import RunConfig
from dotenv import load_dotenv
import os

load_dotenv()

gemini_api_key = os.getenv("gemini_api")

#Reference: https://ai.google.dev/gemini-api/docs/openai
external_client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

model = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=external_client
)

config = RunConfig(
    model=model,
    model_provider=external_client,
    tracing_disabled=True
)

@function_tool
def multiply_tool(a:int, b:int) -> int:
    """ Multiply two numbers """
    return a * b

agent: Agent = Agent(
    name="Assistant", 
    instructions="You are a helpful assistant",
    model=model,
    tools=[multiply_tool]
    )

def main():
    result = Runner.run_sync(
            agent, 
            "Find the product of two numbers that are '10' and '2'.", 
            run_config=config
    )
    print(result.final_output)

if __name__ == "__main__":
    main()