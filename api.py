"""
REST API Entrypoint for AI Sales Forecasting
Launches the enterprise REST API microservice.
"""
import sys
import os

# Ensure project root is in sys.path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.api_service import app, create_app

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    print(f"Starting AI Sales Forecasting REST API on http://127.0.0.1:{port}")
    app.run(host="0.0.0.0", port=port, debug=False)
