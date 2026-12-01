from flask import Flask, request, jsonify
from flask_cors import CORS
from waste_engine import analyze_waste
from fuzzy_engine import calculate_priority
from route_optimizer import optimize_route

app = Flask(__name__)
CORS(app)

POINTS = [
    {"id":"P1","name":"College Main Gate","lat":15.1394,"lng":76.9214,"fill":85},
    {"id":"P2","name":"Market Road","lat":15.1470,"lng":76.9238,"fill":62},
    {"id":"P3","name":"City Park","lat":15.1328,"lng":76.9340,"fill":92},
    {"id":"P4","name":"Bus Stand","lat":15.1502,"lng":76.9295,"fill":48},
    {"id":"P5","name":"Residential Area","lat":15.1360,"lng":76.9140,"fill":75},
]

@app.get("/api/health")
def health():
    return jsonify({"status":"ok","project":"EcoSort AI"})

@app.post("/api/analyze")
def analyze():
    data = request.get_json(silent=True) or {}
    description = (data.get("description") or "").strip()
    if not description:
        return jsonify({"error":"Please enter a waste description."}), 400
    result = analyze_waste(description)
    result["priority"] = calculate_priority(result["recyclability"], result["contamination"], result["hazard_score"])
    return jsonify(result)

@app.get("/api/collection-points")
def points():
    return jsonify({"points":POINTS})

@app.post("/api/optimize-route")
def route():
    data = request.get_json(silent=True) or {}
    ids = data.get("point_ids") or [p["id"] for p in POINTS]
    chosen = [p for p in POINTS if p["id"] in ids]
    if len(chosen) < 2:
        return jsonify({"error":"Select at least two collection points."}), 400
    return jsonify(optimize_route(chosen))

if __name__ == "__main__":
    app.run(debug=True, port=5000)
