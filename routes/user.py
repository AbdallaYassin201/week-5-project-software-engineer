from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import User

user_bp = Blueprint("user", __name__)

@user_bp.route("/me", methods=["GET"])
@jwt_required()
def get_profile():
    user_id = get_jwt_identity()
    user = User.query.get(int(user_id))

    return jsonify({
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "skills": [
            {
                "name": us.skill.name,
                "level": us.proficiency_level
            } for us in user.skills
        ]
    })