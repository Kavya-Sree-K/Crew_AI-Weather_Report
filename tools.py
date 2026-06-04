import os
import requests

from crewai.tools import BaseTool


class WeatherTool(BaseTool):

    name: str = "Weather Tool"

    description: str = (
        "Fetches current weather information for a city."
    )

    def _run(self, location: str):

        api_key = os.getenv("WEATHER_API_KEY")

        url = (
            f"https://api.openweathermap.org/data/2.5/weather"
            f"?q={location}"
            f"&appid={api_key}"
            f"&units=metric"
        )

        response = requests.get(url)

        return response.json()