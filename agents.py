import os

from dotenv import load_dotenv

from crewai import Agent, LLM

from tools import WeatherTool

load_dotenv()

weather_tool = WeatherTool()

llm = LLM(
    model="gemini/gemini-2.5-flash",
    api_key=os.getenv("GEMINI_API_KEY")
)

weather_agent = Agent(
    role="Senior Weather Data Analyst",

    goal="""
    Retrieve accurate weather information
    for a given location using weather APIs.
    """,

    backstory="""
    You are a weather specialist with years of
    experience gathering and validating weather
    information from trusted meteorological sources.

    Your responsibility is to fetch accurate
    weather details and provide structured data
    to other agents.
    """,

    tools=[weather_tool],

    llm=llm,

    verbose=True
)

description_agent = Agent(
    role="Weather Intelligence Specialist",

    goal="""
    Analyze weather information and generate
    meaningful descriptions and recommendations.
    """,

    backstory="""
    You are an experienced climate analyst who
    converts raw weather metrics into simple
    and useful explanations.
    """,

    llm=llm,

    verbose=True
)