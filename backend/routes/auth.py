@app.route('/api/register', methods=['POST'])
def register():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"error": "Email and password are required"}), 400

    # Check if user already exists
    if User.query.filter_by(email=email).first():
        return jsonify({"error": "User already exists"}), 400

    # Hash password
    hashed_pw = bcrypt.generate_password_hash(password).decode("utf-8")

    # Save user
    new_user = User(email=email, password=hashed_pw)
    db.session.add(new_user)
    db.session.commit()

    # ✅ Create JWT token (cast user.id to str)
    token = create_access_token(identity=str(new_user.id))

    return jsonify({"message": "User registered successfully", "token": token}), 201
