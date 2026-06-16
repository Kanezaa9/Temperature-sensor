from flask import Flask

app = Flask(__name__)

latest_temperature = "No data yet"

@app.route("/")
def home():
    return f"""
    <html>
    <head>
        <title>Temperature Dashboard</title>
    </head>
    <body>
        <h1>Temperature Monitoring Dashboard</h1>
        <h2>Current Temperature: {latest_temperature} °C</h2>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)