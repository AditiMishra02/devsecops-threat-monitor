from flask import Flask, jsonify
from flask_jwt_extended import JWTManager
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)

# Configure JWT secret key
app.config["JWT_SECRET_KEY"] = os.getenv(
    "JWT_SECRET_KEY",
    "super-secret-key"
)

# Initialize JWT manager
jwt = JWTManager(app)

# Home route
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to DevSecOps Threat Monitor Platform"
    }), 200

# Health check route
@app.route("/health", methods=["GET"])
def health_check():
    return jsonify({
        "status": "healthy",
        "message": "API is running successfully"
    }), 200

# Run app
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )