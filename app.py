from flask import Flask, request
from datetime import datetime
import random

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        msg = request.form["msg"].lower().strip()

        responses = {
            # Greetings
            "hi": "Hello! 👋",
            "hello": "Hi! Nice to meet you.",
            "hey": "Hey! How can I help you?",
            "good morning": "Good Morning! ☀️",
            "good afternoon": "Good Afternoon!",
            "good evening": "Good Evening!",
            "good night": "Good Night! 🌙",

            # Basic Questions
            "how are you": "I'm fine. Thanks for asking!",
            "what is your name": "My name is Basic AI Chatbot.",
            "your name": "I'm Basic AI Chatbot.",
            "name": "I'm Basic AI Chatbot.",
            "who are you": "I'm a chatbot created using Python and Flask.",
            "who made you": "I was created using Python and Flask.",
            "creator": "I was created using Python and Flask.",
            "bye": "Goodbye! Have a nice day. 👋",
            "thanks": "You're welcome!",
            "thank you": "My pleasure!",
            "help": "Ask me about AI, Python, Flask, date, time, jokes and more.",

            # Technology
            "python": "Python is a powerful programming language.",
            "flask": "Flask is a lightweight Python web framework.",
            "ai": "AI stands for Artificial Intelligence.",
            "chatbot": "A chatbot is software that talks with users.",
            "github": "GitHub is used to host source code.",
            "html": "HTML is used to create web pages.",
            "css": "CSS is used for styling web pages.",
            "javascript": "JavaScript makes websites interactive.",

            # Education
            "college": "Hope your project gets full marks! 😊",
            "project": "This is a simple chatbot project built using Flask.",
            "teacher": "Teachers help us learn new things.",
            "exam": "Best of luck for your exams!",

            # GK
            "capital of india": "New Delhi is the capital of India.",
            "capital of uttar pradesh": "Lucknow is the capital of Uttar Pradesh.",
            "india": "India is a beautiful country.",
            "taj mahal": "The Taj Mahal is located in Agra.",
            "prime minister": "The Prime Minister of India is the head of the government.",

            # Maths
            "2+2": "2 + 2 = 4",
            "5+5": "5 + 5 = 10",
            "10*10": "10 × 10 = 100",

            # Fun
            "love": "Love makes life beautiful ❤️",
            "your favourite language": "Python is my favourite language! 🐍"
        }

        if msg in responses:
            reply = responses[msg]

        elif "time" in msg:
            reply = "Current Time: " + datetime.now().strftime("%I:%M %p")

        elif "date" in msg:
            reply = "Today's Date: " + datetime.now().strftime("%d-%m-%Y")

        elif "day" in msg:
            reply = "Today is " + datetime.now().strftime("%A")

        elif "weather" in msg:
            reply = "Sorry, I can't check live weather."

        elif "age" in msg:
            reply = "I'm just a computer program, so I don't have an age."

        elif "joke" in msg:
            jokes = [
                "Why do programmers love Python? Because it's easy to read! 😂",
                "Why was the computer cold? It forgot to close Windows. 😄",
                "Debugging is like being the detective and the criminal at the same time. 😆"
            ]
            reply = random.choice(jokes)

        elif "motivate" in msg:
            quotes = [
                "Believe in yourself!",
                "Success comes from hard work.",
                "Never stop learning.",
                "Every expert was once a beginner."
            ]
            reply = random.choice(quotes)

        else:
            random_replies = [
                "Interesting question!",
                "Sorry, I don't know the answer yet.",
                "Can you ask something else?",
                "I'm still learning.",
                "Please try another question."
            ]
            reply = random.choice(random_replies)

        return f"""
<!DOCTYPE html>
<html>
<head>
    <title>Basic AI Chatbot</title>

    <style>

        body {{
            margin:0;
            font-family:Arial, sans-serif;
            background:#e9eef5;
            display:flex;
            justify-content:center;
            align-items:center;
            height:100vh;
        }}

        .chat {{
            width:420px;
            background:white;
            border-radius:15px;
            box-shadow:0 0 20px rgba(0,0,0,.2);
            overflow:hidden;
        }}

        .header {{
            background:#0078ff;
            color:white;
            padding:18px;
            font-size:22px;
            text-align:center;
            font-weight:bold;
        }}

        .messages {{
            padding:20px;
            min-height:220px;
        }}

        .user {{
            background:#DCF8C6;
            padding:12px;
            border-radius:10px;
            margin-bottom:12px;
        }}

        .bot {{
            background:#F1F1F1;
            padding:12px;
            border-radius:10px;
        }}

        .bottom {{
            padding:15px;
            border-top:1px solid #ddd;
        }}

        input {{
            width:75%;
            padding:12px;
            border-radius:25px;
            border:1px solid #ccc;
            outline:none;
        }}

        button {{
            padding:12px 18px;
            background:#0078ff;
            color:white;
            border:none;
            border-radius:25px;
            cursor:pointer;
            font-weight:bold;
        }}

        button:hover {{
            background:#005ed1;
        }}

    </style>

</head>

<body>

<div class="chat">

<div class="header">
🤖 AI Chatbot
</div>

<div class="messages">

<div class="user">
<b>👤 You:</b><br>
{msg}
</div>

<div class="bot">
<b>🤖 Bot:</b><br>
{reply}
</div>

</div>

<div class="bottom">

<form method="POST">

<input
type="text"
name="msg"
placeholder="Type your message..."
required
autocomplete="off">

<button>
➤ Send
</button>

</form>

</div>

</div>

</body>
</html>
        """

    return """
    <!DOCTYPE html>
<html>

<head>

<title>Basic AI Chatbot</title>

<style>

body{
margin:0;
background:#e9eef5;
display:flex;
justify-content:center;
align-items:center;
height:100vh;
font-family:Arial;
}

.chat{
width:420px;
background:white;
border-radius:15px;
box-shadow:0 0 20px rgba(0,0,0,.2);
overflow:hidden;
}

.header{
background:#0078ff;
color:white;
padding:18px;
font-size:22px;
font-weight:bold;
text-align:center;
}

.bottom{
padding:20px;
}

input{
width:75%;
padding:12px;
border-radius:25px;
border:1px solid #ccc;
}

button{
padding:12px 18px;
border:none;
background:#0078ff;
color:white;
border-radius:25px;
cursor:pointer;
}

button:hover{
background:#005ed1;
}

</style>

</head>

<body>

<div class="chat">

<div class="header">
🤖 AI Chatbot
</div>

<div class="bottom">

<form method="POST">

<input
type="text"
name="msg"
placeholder="Ask me anything..."
required>

<button>
➤ Send
</button>

</form>

</div>

</div>

</body>

</html>
    """

app.run(host="0.0.0.0", port=5000)
