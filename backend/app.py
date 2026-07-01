from flask import Flask
from flask_cors import CORS
from database import init_db
from routes import api

app = Flask(__name__)
CORS(app) # Enable CORS for all routes so frontend can connect easily

# Initialize database
init_db()

# Register API routes
app.register_blueprint(api, url_prefix='/api')

@app.route('/')
def home():
    return "Hotel Management System API is running."

if __name__ == '__main__':
    app.run(debug=True, port=5000)
