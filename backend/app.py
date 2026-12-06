from flask import Flask, send_from_directory
from pathlib import Path
from .routes import api

ROOT = Path(__file__).resolve().parent.parent
app = Flask(__name__, static_folder=None)
app.register_blueprint(api)

@app.get("/")
def home():
    return send_from_directory(ROOT / "frontend", "index.html")

@app.get("/<path:page>")
def frontend(page):
    target = ROOT / "frontend" / page
    if target.is_file():
        return send_from_directory(ROOT / "frontend", page)
    return {"error":"Page not found"}, 404

@app.get("/visualizations/<path:filename>")
def visualization(filename):
    return send_from_directory(ROOT / "visualizations", filename)

if __name__ == "__main__":
    app.run(debug=True)
