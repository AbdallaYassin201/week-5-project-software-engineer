from flask import Blueprint, request, jsonify
from models import User, Skill, UserSkill
from extensions import db
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.json

    hashed_password = generate_password_hash(data["password"])

    user = User(
        username=data["username"],
        email=data["email"],
        password=hashed_password,
        phone=data.get("phone"),
        age=data.get("age"),
        major=data.get("major")
    )

    db.session.add(user)
    db.session.commit()

    # Add skills
    for skill_name in data.get("skills", []):
        skill = Skill.query.filter_by(name=skill_name).first()
        if not skill:
            skill = Skill(name=skill_name)
            db.session.add(skill)
            db.session.commit()

        user_skill = UserSkill(
            user_id=user.id,
            skill_id=skill.id,
            proficiency_level=3
        )
        db.session.add(user_skill)

    db.session.commit()

    token = create_access_token(identity=str(user.id))

    return jsonify({
        "user": {
            "id": user.id,
            "username": user.username,
            "email": user.email
        },
        "token": token
    })


@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.json

    user = User.query.filter_by(email=data["email"]).first()

    if not user or not check_password_hash(user.password, data["password"]):
        return jsonify({"msg": "Invalid credentials"}), 401

    token = create_access_token(identity=str(user.id))

    return jsonify({
        "user": {
            "id": user.id,
            "username": user.username,
            "email": user.email
        },
        "token": token
    })