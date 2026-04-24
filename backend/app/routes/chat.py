from flask import Blueprint, jsonify, request, session
import traceback
from app.services import agent_service
from app.utils.exceptions import APIError
from pprint import pprint

chat_bp = Blueprint('chat', __name__)

@chat_bp.route("/chat", methods=['POST'])
def chat():
    try:
        data = request.get_json()
        user_message = data.get('message')
        
        if not user_message:
            return jsonify({"status": 0, "message": "Message is required"}), 400

        # Retrieve chat history from session or initialize
        chat_history = session.get('chat_history', [])
        
        # Run agent
        response_text = agent_service.run_agent(user_message, chat_history)
        
        chat_history.append({
            "role": "user",
            "content": user_message
        })
        chat_history.append({
            "role": "assistant",
            "content": response_text
        })

        session['chat_history'] = chat_history


        return jsonify({
            "status": 1,
            "data": {
                "response": response_text
            }
        }), 200

    except Exception as e:
        raise APIError(e, str(e), traceback.format_tb(e.__traceback__))
