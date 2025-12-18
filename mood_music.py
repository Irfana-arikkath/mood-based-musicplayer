from flask import Flask, render_template, request

app = Flask(__name__)

# Song links based on mood
songs = {
    "happy": "https://www.youtube.com/embed/lZKL6kW6P7Y",
    "sad": "https://www.youtube.com/embed/sVRwZEkXepg",
    "angry": "https://www.youtube.com/embed/a0goLSCAcBw",
    "stress": "https://www.youtube.com/embed/6LD30ChPsSs",
    "romantic": "https://www.youtube.com/embed/MQoColHyGzQ"
}

# Function to detect mood from text
def detect_feeling(text):
    text = text.lower()

    if any(word in text for word in ["happy", "good", "nice"]):
        return "happy"

    elif any(word in text for word in ["sad", "upset"]):
        return "sad"

    elif any(word in text for word in ["angry", "mad"]):
        return "angry"

    elif any(word in text for word in ["stress", "tension"]):
        return "stress"

    elif any(word in text for word in ["love", "romantic"]):
        return "romantic"

    else:
        return "neutral"

# Main route
@app.route("/", methods=["GET", "POST"])
def index():
    feeling = None
    song = None

    if request.method == "POST":
        user_text = request.form["feeling"]
        feeling = detect_feeling(user_text)

        if feeling in songs:
            song = songs[feeling]

    return render_template("index.html", feeling=feeling, song=song)

# Run the app
if __name__ == "__main__":
    app.run(debug=True)
