
from flask import Flask, request, render_template


app = Flask(__name__)


def predict_rain(city):
    if city.lower() == "uyo":
        return "Yes! Bring an umbrella!"
    else:
        return "No rain today! ☀️"


@app.route("/")
def home():
    return '''
        <h1>Weather AI Assistant</h1>
        <form action="/check" method="POST">
            <input type="text" name="city" placeholder="Enter your city">
            <button type="submit">Ask AI</button>
        </form>
    '''


@app.route("/check", methods=["POST"])
def check():
    city = request.form["city"]  
    advice = predict_rain(city) 
    return f'''
        <h2>Weather Advice for {city}:</h2>
        <p>{advice}</p>
        <a href="/">Ask again</a>
    '''


if __name__ == "__main__":
    app.run(debug=True)  