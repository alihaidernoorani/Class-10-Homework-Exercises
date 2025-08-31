from connection import config
from dotenv import load_dotenv
from agents import Agent, Runner, RunContextWrapper, function_tool
from pydantic import BaseModel
import asyncio

load_dotenv()

class Consultation(BaseModel):
    user_type: str

consultantion1 = Consultation(user_type="Doctor")


def my_dynamic_instructions(wrapper: RunContextWrapper[Consultation], agent: Agent):
    if wrapper.context.user_type == "Patient":
        return "Use simple, non-technical language. Explain medical terms in everyday words. Be empathetic and reassuring."
    elif wrapper.context.user_type == "Medical Student":
        return "Use moderate medical terminology with explanations. Include learning opportunities."
    elif wrapper.context.user_type == "Doctor":
        return "Use full medical terminology, abbreviations, and clinical language. Be concise and professional."
    
medical_consultant_agent = Agent(
    name="Medical Consultant",
    instructions=my_dynamic_instructions
)

async def main():
    result = await Runner.run(
        medical_consultant_agent, input="What is cancer?", context=consultantion1, run_config=config
    )
    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
