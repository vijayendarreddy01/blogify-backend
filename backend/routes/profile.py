from flask import Blueprint, request, jsonify
from app import db
from models import User, Post
from flask_jwt_extended import jwt_required, get_jwt_identity

profile_bp = Blueprint("profile", __name__)

@profile_bp.route("/<int:user_id>", methods=["GET"])
def get_profile(user_id):
    user = User.query.get_or_404(user_id)
    posts_count = Post.query.filter_by(author_id=user.id).count()
    data = user.to_dict()
    data["posts_count"] = posts_count
    return jsonify(data), 200

@profile_bp.route("/<int:user_id>", methods=["PUT"])
@jwt_required()
def update_profile(user_id):
    current_user_id = get_jwt_identity()
    if current_user_id != user_id:
        return jsonify({"error": "Permission denied"}), 403

    user = User.query.get_or_404(user_id)
    data = request.get_json() or {}
    user.username = data.get("username", user.username)
    user.bio = data.get("bio", user.bio)
    user.profile_pic = data.get("profile_pic", user.profile_pic)
    db.session.commit()
    return jsonify({"message": "Profile updated successfully", "user": user.to_dict()}), 200
