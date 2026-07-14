"""
Run the jyotishganit API server.

Usage:
    python run_api.py
    # or
    uvicorn jyotishganit.api:app --reload --host 0.0.0.0 --port 8000
"""

import uvicorn

from jyotishganit.api import app

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
