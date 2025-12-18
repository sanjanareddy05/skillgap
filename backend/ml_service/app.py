from flask import Flask, request, jsonify
import json

app = Flask(__name__)

# Load role-skill data
with open("roles_skills.json") as f:
    ROLES = json.load(f)

def normalize(skills):
    mapping = {
        "js": "javascript",
        "dsa": "data structures",
        "ml": "machine learning",
        "oop": "object-oriented design",
        "dbms": "databases",
        "rest": "rest apis"
    }

    normalized = []
    for s in skills:
        s = s.lower().strip()
        normalized.append(mapping.get(s, s))

    return list(set(normalized))

@app.route("/recommend", methods=["POST"])
def recommend():
    data = request.json
    skills = normalize(data.get("skills", []))
    role = data.get("role")

    role_data = ROLES.get(role)
    if not role_data:
        return jsonify({"error": "Invalid role"}), 400

    breakdown = {}
    total_match = 0

    for level, required_skills in role_data.items():
        req = [r.lower() for r in required_skills]
        match = (len(set(skills) & set(req)) / len(req)) * 100

        breakdown[level] = {
            "match": round(match, 2),
            "missing": list(set(req) - set(skills))
        }

        total_match += match

    overall_match = round(total_match / len(role_data), 2)

    return jsonify({
        "overall_match": overall_match,
        "breakdown": breakdown
    })

if __name__ == "__main__":
    app.run(port=5001, debug=True)
