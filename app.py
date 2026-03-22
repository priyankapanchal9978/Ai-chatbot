from flask import Flask, render_template, request, jsonify
import datetime
import random

app = Flask(__name__)

def get_bot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return random.choice(["Hello!", "Hi there!", "Hey!"])

    elif "how are you" in user_input:
        return "I'm doing great 😊"

    elif "time" in user_input:
        return datetime.datetime.now().strftime("%H:%M:%S")

    elif "date" in user_input:
        return str(datetime.date.today())

    elif "bye" in user_input:
        return "Goodbye! 👋"

    else:
        return "Sorry, I don't understand 🤔"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chatbot():
    user_msg = request.json.get("message")
    response = get_bot_response(user_msg)
    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(debug=True)