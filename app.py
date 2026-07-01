from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        msg = request.form["msg"].lower()

        if "hi" in msg or "hello" in msg:
            reply = "Hello! How are you?"
        elif "how are you" in msg:
            reply = "I'm fine. Thanks for asking!"
        elif "name" in msg:
            reply = "My name is Basic AI Chatbot."
        elif "bye" in msg:
            reply = "Goodbye! Have a nice day."
        elif "thanks" in msg:
            reply = "You're welcome!"
        elif "help" in msg:
            reply = "You can say Hi, Hello, Name, Thanks or Bye."
        else:
            reply = "Sorry, I don't understand that yet."

        return f"""
        <h2>Basic AI Chatbot</h2>
        <p><b>You:</b> {msg}</p>
        <p><b>Bot:</b> {reply}</p>
        <a href="/">Back</a>
        """

    return """
    <h2>Basic AI Chatbot</h2>
    <form method="POST">
        <input type="text" name="msg" placeholder="Type a message">
        <button type="submit">Send</button>
    </form>
    """

app.run(host="0.0.0.0", port=5000)
