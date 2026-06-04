from crewai import Task

from agents import weather_agent
from agents import description_agent


def create_weather_task(location):

    return Task(

        description=f"""
        Fetch current weather information
        for {location}.

        Return:
        - city
        - temperature
        - humidity
        - wind speed
        - weather condition
        """,

        expected_output="""
        Structured weather information.
        """,

        agent=weather_agent
    )




def create_description_task(weather_task):

    return Task(

        description="""
        Analyze the weather data obtained
        from the previous task.

        Generate:

        1. Weather Summary
        2. How it feels
        3. Travel Advice
        4. Outdoor Activity Suggestions
        """,

        expected_output="""
        Detailed weather explanation and
        recommendations.
        """,

        agent=description_agent,

        context=[weather_task]
    )