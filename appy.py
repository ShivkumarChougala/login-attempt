from flask import Flask, render_template, request, redirect, url_for
import datetime

app = Flask(__name__)

# -----------------------------
# Log every visitor (Firewall-style log)
# -----------------------------
@app.before_request
def log_all_requests():
    print(f"[+] {request.remote_addr} accessed {request.path}")


# -----------------------------
# Show Login Page
# -----------------------------
@app.route('/')
def home():
    error = request.args.get('error')
    return render_template("login.html", error=error)


# -----------------------------
# Handle Login Submission
# -----------------------------
@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    password = request.form.get('password')

    ip = request.remote_addr
    user_agent = request.headers.get('User-Agent')
    time = datetime.datetime.now()

    # ---- Print to Terminal ----
    print("\n===== LOGIN ATTEMPT RECEIVED =====")
    print(f"Time       : {time}")
    print(f"IP Address : {ip}")
    print(f"Browser    : {user_agent}")
    print(f"Username   : {username}")
    print(f"Password   : {password}")
    print("==================================\n")

    # ---- Save to File ----
    with open("log.txt", "a") as f:
        f.write(f"""
===== LOGIN ATTEMPT =====
Time       : {time}
IP Address : {ip}
Browser    : {user_agent}
Username   : {username}
Password   : {password}
-------------------------------
""")

    # ---- Redirect Back (PRG Pattern) ----
    return redirect(url_for('home', error="1"))


# -----------------------------
# Run Server
# -----------------------------
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
