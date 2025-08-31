from connection import config
from dotenv import load_dotenv
from agents import Agent, Runner, RunContextWrapper, function_tool
from pydantic import BaseModel
import asyncio

load_dotenv()

class SeatPreference(BaseModel):
    seat_preference: str 
    travel_experience: str

user1 = SeatPreference(seat_preference="Window", travel_experience="First-time")


def my_dynamic_instructions(wrapper: RunContextWrapper[SeatPreference], agent: Agent):
    if wrapper.context.seat_preference == "Window" and wrapper.context.travel_experience == "First-time":
        return "Explain window benefits, mention scenic views, reassure about flight experience"
    elif wrapper.context.seat_preference == "Middle" and wrapper.context.travel_experience == "Frequent":
        return "Acknowledge the compromise, suggest strategies, offer alternatives"
    elif wrapper.context.seat_preference == "Any" and wrapper.context.travel_experience == "Preminum":
        return "Highlight luxury options, upgrades, priority boarding"
    
airline_seat_preference_agent = Agent(
    name="Airline Seat Preference Agent",
    instructions=my_dynamic_instructions
)

async def main():
    result = await Runner.run(
        airline_seat_preference_agent, input="What do you recommend?", context=user1, run_config=config
    )
    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
