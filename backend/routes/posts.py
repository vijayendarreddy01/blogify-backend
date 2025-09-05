from flask import Blueprint, request, jsonify
from app import db
from models import Post
from flask_jwt_extended import jwt_required, get_jwt_identity

posts_bp = Blueprint("posts", __name__)

# ---------------- Create Post ----------------
@posts_bp.route("/", methods=["POST"])
@jwt_required()
def create_post():
    user_id = int(get_jwt_identity())   # ✅ cast identity back to int
    data = request.get_json() or {}
    title = data.get("title")
    content = data.get("content")

    if not content:
        return jsonify({"error": "Content is required"}), 400
    if not title:
        title = "Untitled Post"   # default if title not given

    post = Post(title=title, content=content, author_id=user_id)
    db.session.add(post)
    db.session.commit()
    return jsonify({"message": "Post created successfully", "post": post.to_dict()}), 201


# ---------------- Get All Posts ----------------
@posts_bp.route("/", methods=["GET"])
def get_posts():
    posts = Post.query.order_by(Post.created_at.desc()).all()
    return jsonify([p.to_dict() for p in posts]), 200


# ---------------- Get Single Post ----------------
@posts_bp.route("/<int:post_id>", methods=["GET"])
def get_post(post_id):
    post = Post.query.get_or_404(post_id)
    return jsonify(post.to_dict()), 200


# ---------------- Update Post ----------------
@posts_bp.route("/<int:post_id>", methods=["PUT"])
@jwt_required()
def update_post(post_id):
    user_id = int(get_jwt_identity())   # ✅ cast identity back to int
    post = Post.query.get_or_404(post_id)
    if post.author_id != user_id:
        return jsonify({"error": "Permission denied"}), 403

    data = request.get_json() or {}
    post.title = data.get("title", post.title)
    post.content = data.get("content", post.content)
    db.session.commit()
    return jsonify({"message": "Post updated successfully", "post": post.to_dict()}), 200


# ---------------- Delete Post ----------------
@posts_bp.route("/<int:post_id>", methods=["DELETE"])
@jwt_required()
def delete_post(post_id):
    user_id = int(get_jwt_identity())   # ✅ cast identity back to int
    post = Post.query.get_or_404(post_id)
    if post.author_id != user_id:
        return jsonify({"error": "Permission denied"}), 403

    db.session.delete(post)
    db.session.commit()
    return jsonify({"message": "Post deleted successfully"}), 200
