
from flask import Flask, request
app = Flask(__name__)

# ❌ Hardcoded secret (Gitleaks)
API_KEY = "sk_test_123456789SECRET"

@app.route("/")
def index():
    name = request.args.get("name", "")
    # ❌ XSS vulnerability (Semgrep / ZAP)
    return f"<h1>Hello {name}</h1>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
