from flask import Flask, render_template, request, redirect, url_for, session, jsonify
import os, random, datetime

app = Flask(__name__)
app.secret_key = "CHANGE_ME_dev_only"
app.permanent_session_lifetime = datetime.timedelta(days=7)  # keep stickiness for a week

# --- Config ---
AB_SPLIT = 0.5  # 50/50 split; change to 0.7 for 70% A, etc.
DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
os.makedirs(DATA_DIR, exist_ok=True)
CLICKS_FILE = os.path.join(DATA_DIR, "clicks.csv")

@app.route("/")
def intro():
    return render_template("intro.html")

# ---- Login (fake/simple) ----
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        if username:
            session.permanent = True
            session["user"] = username
            # Assign variant once if not already assigned
            if "variant" not in session:
                session["variant"] = "A" if random.random() < AB_SPLIT else "B"
            return redirect(url_for("home"))
    return render_template("login.html")

# ---- Home (sticky A/B) ----
@app.route("/home")
def home():
    if "user" not in session:
        return redirect(url_for("login"))
    # Ensure variant exists (in case user hit /home directly)
    if "variant" not in session:
        session["variant"] = "A" if random.random() < AB_SPLIT else "B"
    variant = session["variant"]
    if variant == "A":
        return render_template("A.html", user=session["user"])
    else:
        return render_template("B.html", user=session["user"])

# ---- Track clicks (POST) ----
@app.route("/track", methods=["POST"])
def track():
    # Expect JSON: { "button_id": "..." }
    payload = request.get_json(silent=True) or {}
    button_id = payload.get("button_id", "unknown")

    username = session.get("user", "anon")
    variant = session.get("variant", "unknown")
    ip = request.headers.get("X-Forwarded-For", request.remote_addr)
    ts = datetime.datetime.utcnow().isoformat() + "Z"

    line = f'{ts},{username},{variant},{button_id},{ip}\n'
    with open(CLICKS_FILE, "a", encoding="utf-8") as f:
        # header if file just created
        if f.tell() == 0:
            f.write("timestamp,username,variant,button_id,ip\n")
        f.write(line)

    return jsonify({"ok": True})
    
if __name__ == "__main__":
    app.run(debug=True)
