from flask import Flask, request, jsonify
from flask_cors import CORS
from openai import OpenAI

# 🔑 Add your API key
client = OpenAI(api_key="sk-xxxx")

app = Flask(__name__)
CORS(app)

# 👤 Demo users
users = [
    {"email": "test@gmail.com", "password": "1234"},
    {"email": "demo@gmail.com", "password": "5678"}
]

# 💾 Store user data
user_data = {}

# 🔐 LOGIN API
@app.route("/login", methods=["POST"])
def login():
    data = request.json
    email = data.get("email")
    password = data.get("password")

    for user in users:
        if user["email"] == email and user["password"] == password:
            return jsonify({"status": "success", "user": email})

    return jsonify({"status": "fail", "message": "Invalid credentials"})

# 🤖 AI ADVICE API
@app.route("/advice", methods=["POST"])
def advice():
    try:
        data = request.json
        salary = data.get("salary")
        expenses = data.get("expenses")
        question = data.get("question")
        user = data.get("user")

        print("Received:", salary, expenses, question)

        # Save user data
        user_data[user] = {
            "salary": salary,
            "expenses": expenses
        }

        prompt = f"""
        You are a professional financial advisor AI.

        User Details:
        - Salary: {salary}
        - Expenses: {expenses}

        User Question:
        {question}

        Give response in this format:
        1. Summary
        2. Advice
        3. Investment Suggestion
        4. Risk Warning

        Keep it simple and clear.
        """

        # 🔥 OpenAI call
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}]
        )

        answer = response.choices[0].message.content

        return jsonify({"answer": answer})

    except Exception as e:
       return jsonify({"answer": str(e)})

if __name__ == "__main__":
    app.run(debug=True)