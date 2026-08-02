from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return {"message": "Hello from PC server!"}

if __name__ == "__main__":
    # Use a non-privileged port like 8443 instead of 443
    app.run(host="0.0.0.0", port=5000)
