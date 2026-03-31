# routes/agent.py

from flask import Blueprint, jsonify

agent_bp = Blueprint("agent", __name__)

# Dummy data (replace with DB later)
agents = {
    1: {
        "name": "John Doe",
        "email": "john@example.com",
        "phone": "+123456789"
    },
    2: {
        "name": "Sarah Smith",
        "email": "sarah@example.com",
        "phone": "+987654321"
    }
}


@agent_bp.route("/<int:agent_id>", methods=["GET"])
def get_agent(agent_id):
    agent = agents.get(agent_id)

    if not agent:
        return jsonify({"error": "Agent not found"}), 404

    return jsonify(agent)