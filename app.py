from flask import Flask, render_template, request
import requests

app = Flask(__name__)

# Simple URL safety checker function
def check_url_safety(url):
    suspicious_keywords = ["login", "verify", "update", "bank", "secure"]

    # Check if URL starts properly
    if not url.startswith("http"):
        return " Invalid URL (must start with http or https)"

    # Check for suspicious words
    for word in suspicious_keywords:
        if word in url.lower():
            return " Suspicious URL (Possible Phishing)"

    # Try accessing the website
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            return " URL seems Safe"
        else:
            return " Website returned unusual response"
    except:
        return " Could not access website (Possibly Unsafe)"

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        url = request.form["url"]
        result = check_url_safety(url)

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)