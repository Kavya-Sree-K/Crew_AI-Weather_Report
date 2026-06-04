from dotenv import load_dotenv

load_dotenv()



from flask import Flask
from flask import render_template
from flask import request

from crew_setup import run_weather_crew

app = Flask(__name__)


@app.route(
    '/',
    methods=['GET', 'POST']
)
def home():

    result = None

    if request.method == "POST":

        location = request.form.get(
            "location"
        )

        result = run_weather_crew(
            location
        )

    return render_template(
        "index.html",
        result=result
    )


if __name__ == "__main__":

    app.run(
        debug=True
    )