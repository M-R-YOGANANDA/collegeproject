from functools import wraps
from flask import request, jsonify, session, current_app

def frontend_only_api(f):
    @wraps(f)
    def decorated(*args, **kwargs):

        # 1️⃣ Must be logged in
        if 'user_id' not in session:
            return jsonify({"error": "Login required"}), 401

        # 2️⃣ Must be AJAX request
        if request.headers.get("X-Requested-With") != "XMLHttpRequest":
            return jsonify({"error": "Direct access blocked"}), 403

        # 3️⃣ Frontend token check
        token = request.headers.get("X-Frontend-Token")
        if token != current_app.config["FRONTEND_API_TOKEN"]:
            return jsonify({"error": "Invalid token"}), 403

        return f(*args, **kwargs)

    return decorated
