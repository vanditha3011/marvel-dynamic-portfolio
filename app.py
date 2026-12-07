from flask import Flask, jsonify, request, render_template

app = Flask(__name__)

port_data = {
    "name": "Vanditha DR",
    "college": "UVCE — 1st Year B.Tech CSE",
    "bio": "I'm an amateur here to explore this ocean of CSE, passionate about mathematics, problem solving, and building things from scratch.",
    "skills": [
        {"id": 1, "name": "Mathematics", "level": "Advanced"},
        {"id": 2, "name": "Physics", "level": "Advanced"},
        {"id": 3, "name": "Python Basics", "level": "Beginner"}
    ],
    "projects": [
        {
            "id": 1,
            "title": "Dynamic Portfolio & Admin Dashboard",
            "description": "A dynamic portfolio website with a full REST API and admin panel built using Python Flask, HTML, CSS, and JavaScript.",
            "tech": "Python, Flask, HTML, CSS, JS"
        }
    ],
    "achievements": [
        {"id": 1, "title": "100/100 in Physics, Mathematics, and Computer Science (PUC Board)"},
        {"id": 2, "title": "1st Place — National-Level Vedic Mathematics Competition"},
        {"id": 3, "title": "Selected for MARVEL R&D Lab at UVCE"}
    ]
}

def next_id(items):
    return max((item["id"] for item in items), default=0) + 1

# --- WEBPAGE ROUTES ---
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/admin")
def admin():
    return render_template("admin.html")

# --- READ ALL DATA ---
@app.route("/api/portfolio", methods=["GET"])
def get_portfolio():
    return jsonify(port_data), 200

# --- UPDATE PROFILE ---
@app.route("/api/profile", methods=["PUT"])
def update_profile():
    data = request.get_json()
    if not data or not data.get("name") or not data.get("bio"):
        return jsonify({"error": "Name and bio are required"}), 400
    port_data["name"] = data["name"].strip()
    port_data["college"] = data.get("college", "").strip()
    port_data["bio"] = data["bio"].strip()
    return jsonify({"message": "Profile updated"}), 200

# --- SKILLS CRUD ---
@app.route("/api/skills", methods=["POST"])
def add_skill():
    data = request.get_json()
    if not data or not data.get("name"):
        return jsonify({"error": "Skill name is required"}), 400
    new_skill = {
        "id": next_id(port_data["skills"]),
        "name": data["name"].strip(),
        "level": data.get("level", "Beginner").strip()
    }
    port_data["skills"].append(new_skill)
    return jsonify(new_skill), 201

@app.route("/api/skills/<int:skill_id>", methods=["PUT"])
def update_skill(skill_id):
    data = request.get_json()
    if not data or not data.get("name"):
        return jsonify({"error": "Skill name is required"}), 400
    for s in port_data["skills"]:
        if s["id"] == skill_id:
            s["name"] = data["name"].strip()
            s["level"] = data.get("level", s["level"]).strip()
            return jsonify(s), 200
    return jsonify({"error": "Skill not found"}), 404

@app.route("/api/skills/<int:skill_id>", methods=["DELETE"])
def delete_skill(skill_id):
    for s in port_data["skills"]:
        if s["id"] == skill_id:
            port_data["skills"].remove(s)
            return jsonify({"message": "Deleted"}), 200
    return jsonify({"error": "Skill not found"}), 404

# --- PROJECTS CRUD ---
@app.route("/api/projects", methods=["POST"])
def add_project():
    data = request.get_json()
    if not data or not data.get("title") or not data.get("description"):
        return jsonify({"error": "Title and description are required"}), 400
    new_proj = {
        "id": next_id(port_data["projects"]),
        "title": data["title"].strip(),
        "description": data["description"].strip(),
        "tech": data.get("tech", "Python").strip()
    }
    port_data["projects"].append(new_proj)
    return jsonify(new_proj), 201

@app.route("/api/projects/<int:proj_id>", methods=["PUT"])
def update_project(proj_id):
    data = request.get_json()
    if not data or not data.get("title") or not data.get("description"):
        return jsonify({"error": "Title and description are required"}), 400
    for p in port_data["projects"]:
        if p["id"] == proj_id:
            p["title"] = data["title"].strip()
            p["description"] = data["description"].strip()
            p["tech"] = data.get("tech", p["tech"]).strip()
            return jsonify(p), 200
    return jsonify({"error": "Project not found"}), 404

@app.route("/api/projects/<int:proj_id>", methods=["DELETE"])
def delete_project(proj_id):
    for p in port_data["projects"]:
        if p["id"] == proj_id:
            port_data["projects"].remove(p)
            return jsonify({"message": "Deleted"}), 200
    return jsonify({"error": "Project not found"}), 404

# --- ACHIEVEMENTS CRUD ---
@app.route("/api/achievements", methods=["POST"])
def add_achievement():
    data = request.get_json()
    if not data or not data.get("title"):
        return jsonify({"error": "Achievement title is required"}), 400
    new_ach = {"id": next_id(port_data["achievements"]), "title": data["title"].strip()}
    port_data["achievements"].append(new_ach)
    return jsonify(new_ach), 201

@app.route("/api/achievements/<int:ach_id>", methods=["DELETE"])
def delete_achievement(ach_id):
    for a in port_data["achievements"]:
        if a["id"] == ach_id:
            port_data["achievements"].remove(a)
            return jsonify({"message": "Deleted"}), 200
    return jsonify({"error": "Achievement not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)
