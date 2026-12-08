"""
SceneSpeak - main entry point.

Run:  python main.py
Then open http://127.0.0.1:8000 in a browser.

The server and the API are in backend/server.py. The screens are in frontend/.
"""

from backend.server import run

if __name__ == "__main__":
    run()
