from crewai import Crew, Process

from tasks import (
    create_weather_task,
    create_description_task
)

def run_weather_crew(location):

    weather_task = create_weather_task(location)

    description_task = create_description_task(
        weather_task
    )

    crew = Crew(
        agents=[
            weather_task.agent,
            description_task.agent
        ],

        tasks=[
            weather_task,
            description_task
        ],

        process=Process.sequential,

        verbose=True
    )

    result = crew.kickoff()

    return result