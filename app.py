from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

# ---------------- CHATBOT LOGIC ----------------

def get_reply(message):
    message = message.lower().strip()

    if "hello" in message or "hi" in message:
        return "Hello! 👋 How can I help you?"

    elif "name" in message:
        return "I am your AI Student Assistant 🤖."

    elif "study" in message:
        return "Make a daily timetable and study one topic at a time 📚."

    elif "exam" in message:
        return "For exams, focus on syllabus, important questions and previous year papers."

    elif "python" in message:
        return "Python is used in AI, web development and data science 🐍."

    elif "dbms" in message:
        return "DBMS means Database Management System. Study SQL, keys, normalization and transactions."

    elif "daa" in message:
        return "DAA means Design and Analysis of Algorithms. Study sorting, searching, greedy and dynamic programming."

    elif "college" in message:
        return "I can help you with college subjects, assignments, exams and programming."

    elif "bye" in message:
        return "Goodbye! 👋 All the best for your studies!"

    else:
        return "I am still learning 🤖. Ask me about Python, DBMS, DAA, exams or college."


# ---------------- HTML + CSS ----------------

HTML = """
<!DOCTYPE html>
<html>

<head>

<title>AI Student Chatbot</title>

<style>

* {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}

body {

    font-family: Arial, sans-serif;

    /* BACKGROUND */
    background:
    linear-gradient(rgba(20, 30, 60, 0.75),
                    rgba(20, 30, 60, 0.75)),
    url("https://images.unsplash.com/photo-1497633762265-9d179a990aa6");

    background-size: cover;
    background-position: center;

    min-height: 100vh;

    display: flex;
    justify-content: center;
    align-items: center;
}


/* CHATBOT */

.chat-container {

    width: 430px;
    max-width: 90%;

    background: white;

    border-radius: 20px;

    overflow: hidden;

    box-shadow: 0 10px 40px rgba(0,0,0,0.5);
}


/* HEADER */

.header {

    background: #4f46e5;

    color: white;

    text-align: center;

    padding: 20px;

    font-size: 23px;

    font-weight: bold;
}

.header p {

    font-size: 13px;

    margin-top: 5px;

    font-weight: normal;
}


/* CHAT */

.chat-box {

    height: 400px;

    padding: 20px;

    overflow-y: auto;

    background: #f4f6fb;
}


/* BOT */

.bot-message {

    background: white;

    padding: 12px 15px;

    margin-bottom: 12px;

    border-radius: 15px 15px 15px 3px;

    width: fit-content;

    max-width: 80%;

    box-shadow: 0 2px 5px rgba(0,0,0,0.1);

    color: #333;
}


/* USER */

.user-message {

    background: #4f46e5;

    color: white;

    padding: 12px 15px;

    margin-bottom: 12px;

    border-radius: 15px 15px 3px 15px;

    width: fit-content;

    max-width: 80%;

    margin-left: auto;
}


/* INPUT */

.input-area {

    display: flex;

    padding: 15px;

    background: white;

    border-top: 1px solid #ddd;
}

.input-area input {

    flex: 1;

    padding: 12px;

    border: 1px solid #ccc;

    border-radius: 10px;

    outline: none;

    font-size: 15px;
}

.input-area button {

    margin-left: 8px;

    padding: 12px 18px;

    border: none;

    border-radius: 10px;

    background: #4f46e5;

    color: white;

    cursor: pointer;

    font-weight: bold;
}

.input-area button:hover {

    background: #3730a3;
}

</style>

</head>


<body>

<div class="chat-container">

    <div class="header">

        🤖 AI Student Assistant

        <p>Your Personal Study Helper</p>

    </div>


    <div id="chat-box" class="chat-box">

        <div class="bot-message">

            Hello! 👋<br>
            I am your AI Student Assistant.<br>
            Ask me about Python, DBMS, DAA, exams or college.

        </div>

    </div>


    <div class="input-area">

        <input
            type="text"
            id="message"
            placeholder="Ask your question..."
            onkeypress="handleKey(event)"
        >

        <button onclick="sendMessage()">
            Send 🚀
        </button>

    </div>

</div>


<script>

function handleKey(event) {

    if (event.key === "Enter") {

        sendMessage();

    }

}


function sendMessage() {

    const input = document.getElementById("message");

    const chatBox = document.getElementById("chat-box");

    const message = input.value.trim();


    if (message === "") {

        return;

    }


    // USER MESSAGE

    chatBox.innerHTML += `

        <div class="user-message">

            ${message}

        </div>

    `;


    input.value = "";


    // SEND TO PYTHON

    fetch("/chat", {

        method: "POST",

        headers: {

            "Content-Type": "application/json"

        },

        body: JSON.stringify({

            message: message

        })

    })


    .then(response => response.json())


    .then(data => {

        chatBox.innerHTML += `

            <div class="bot-message">

                ${data.reply}

            </div>

        `;


        chatBox.scrollTop = chatBox.scrollHeight;

    });

}

</script>


</body>

</html>
"""


# ---------------- HOME PAGE ----------------

@app.route("/")
def home():

    return render_template_string(HTML)


# ---------------- CHAT API ----------------

@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()

    message = data.get("message", "")

    reply = get_reply(message)

    return jsonify({

        "reply": reply

    })


# ---------------- START SERVER ----------------

if __name__ == "__main__":

    app.run(debug=True)