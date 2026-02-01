from flask import Blueprint, jsonify
from security import frontend_only_api

api = Blueprint("api", __name__)

@api.route("/data")
@frontend_only_api
def get_data():
    return jsonify({
        "status": "success",
        "data": "This is protected API data"
    })
