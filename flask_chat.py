from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

responses = {
    "greeting": "Hello! How can I help you today?",
    "help": "I can assist with general questions. Try asking about products or support.",
    "bye": "Goodbye! Have a great day!",
    "default": "I didn't understand that. Type 'help' for assistance.",
}


@app.route("/")
def home():
    return render_template_string(
        """
        <h1>Chatbot Demo</h1>
        <input id="message" placeholder="Type a message...">
        <button onclick="send()">Send</button>
        <div id="response" style="margin-top: 20px;"></div>
        <script>
            function send() {
                const message = document.getElementById("message").value;
                fetch("/chat", {
                    method: "POST",
                    headers: {"Content-Type": "application/json"},
                    body: JSON.stringify({"message": message})
                })
                .then(response => response.json())
                .then(data => {
                    document.getElementById("response").innerHTML = 
                        `<strong>You:</strong> ${message}<br>
                         <strong>Bot:</strong> ${data.response}`;
                });
            }
        </script>
    """
    )


@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    message = data.get("message", "").lower()

    if any(word in message for word in ["hi", "hello", "hey"]):
        return jsonify({"response": responses["greeting"]})
    elif "help" in message:
        return jsonify({"response": responses["help"]})
    elif any(word in message for word in ["bye", "goodbye"]):
        return jsonify({"response": responses["bye"]})
    else:
        return jsonify({"response": responses["default"]})


if __name__ == "__main__":
    app.run(debug=True)
