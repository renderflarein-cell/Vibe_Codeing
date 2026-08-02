from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return {"message": "Hello from Render!"}

# No need for ssl_context or custom port here
# Gunicorn will handle serving in production
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
