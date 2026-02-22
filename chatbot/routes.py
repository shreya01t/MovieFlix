# from flask import Blueprint, render_template, request, jsonify
# from .chatbot_api import get_chatbot_response

# chatbot_bp = Blueprint("chatbot", __name__)

# @chatbot_bp.route("/chatbot")
# def chatbot_page():
#     return render_template("user/chatbot.html")

# @chatbot_bp.route("/chatbot/message", methods=["POST"])
# def chatbot_message():
#     user_message = request.json.get("message")
#     reply = get_chatbot_response(user_message)
#     return jsonify({"reply": reply})
# from flask import Blueprint, render_template, request, jsonify, session
# from .service import get_chatbot_response

# chatbot_bp = Blueprint("chatbot", __name__)

# @chatbot_bp.route("/chatbot")
# def chatbot_page():
#     if "chat_history" not in session:
#         session["chat_history"] = []
#     return render_template("user/chatbot.html")

# @chatbot_bp.route("/chatbot/message", methods=["POST"])
# def chatbot_message():
#     data = request.get_json()
#     user_message = data.get("message")

#     chat_history = session.get("chat_history", [])
#     reply = get_chatbot_response(user_message, chat_history)

#     chat_history.append({"role": "user", "content": user_message})
#     chat_history.append({"role": "assistant", "content": reply})
#     session["chat_history"] = chat_history

#     return jsonify({"reply": reply})
from flask import Blueprint, request, jsonify, render_template
from .service_textxgen import get_chatbot_response

chatbot_bp = Blueprint("chatbot", __name__)

# 🔹 PAGE ROUTE (VERY IMPORTANT)
@chatbot_bp.route("/chatbot", methods=["GET"])
def chatbot_page():
    return render_template("user/chatbot.html")

# 🔹 API ROUTE
@chatbot_bp.route("/chatbot/message", methods=["POST"])
def chatbot_message():
    data = request.get_json()
    user_message = data.get("message")

    reply = get_chatbot_response(user_message)
    return jsonify({"reply": reply})
