from connection import config
from dotenv import load_dotenv
from agents import Agent, Runner, RunContextWrapper, function_tool
from pydantic import BaseModel
import asyncio

load_dotenv()

class TravelRecommendation(BaseModel):
    trip_type: str 
    traveler_profile: str

user1 = TravelRecommendation(trip_type="Adventure", traveler_profile="Solo")


def my_dynamic_instructions(wrapper: RunContextWrapper[TravelRecommendation], agent: Agent):
    if wrapper.context.trip_type == "Adventure" and wrapper.context.traveler_profile == "Solo":
        return "Suggest exciting activities, focus on safety tips, recommend social hostels and group tours for meeting people"
    elif wrapper.context.trip_type == "Cultural" and wrapper.context.traveler_profile == "Family":
        return "Focus on educational attractions, kid-friendly museums, interactive experiences, family accommodations"
    elif wrapper.context.trip_type == "Business" and wrapper.context.traveler_profile == "Executive":
        return "Emphasize efficiency, airport proximity, business centers, reliable wifi, premium lounges"
    
    return "Provide general travel recommendations with a balance of activities, accommodations, and safety tips."

    
travel_planning_agent = Agent(
    name="Travel Planning Agent",
    instructions=my_dynamic_instructions
)

async def main():
    result = await Runner.run(
        travel_planning_agent, input="Give me travel recommendations", context=user1, run_config=config
    )
    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
