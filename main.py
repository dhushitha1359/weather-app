from flask import Flask, request, render_template_string
import requests
import os

app = Flask(__name__)

INDEX_HTML = """
<!doctype html>
<html>
  <head>
    <title>Weather Info</title>
    <style>
      body {
        font-family: Arial, Helvetica, sans-serif;
        margin: 0;
        padding: 0;
        height: 100vh;
        display: flex;
        justify-content: center;
        align-items: center;
        background: linear-gradient(135deg, #89f7fe, #66a6ff);
      }
      .container {
        background: white;
        padding: 30px;
        border-radius: 12px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        width: 360px;
        text-align: center;
        animation: fadeIn 1s ease-in-out;
      }
      @keyframes fadeIn {
        from {opacity: 0; transform: translateY(-20px);}
        to {opacity: 1; transform: translateY(0);}
      }
      h2 {
        margin-bottom: 20px;
        color: #333;
      }
      input, button {
        width: 90%;
        padding: 10px;
        margin: 8px 0;
        border: 1px solid #ccc;
        border-radius: 8px;
        font-size: 14px;
      }
      button {
        background: #66a6ff;
        color: white;
        border: none;
        cursor: pointer;
        font-weight: bold;
        transition: 0.3s;
      }
      button:hover {
        background: #4a90e2;
      }
      .result-box {
        background: #f9f9f9;
        margin-top: 20px;
        padding: 12px;
        border-radius: 8px;
        font-size: 15px;
        color: #222;
        box-shadow: inset 0 0 5px rgba(0,0,0,0.1);
      }
      .footer {
        margin-top: 15px;
        font-size: 12px;
        color: #555;
      }
    </style>
  </head>
  <body>
    <div class="container">
      <h2>🌦 Weather Info App</h2>
      <form id="weatherForm" action="/weather" method="get">
        <input name="username" placeholder="Enter your name" required><br>
        <input name="email" type="email" placeholder="Enter your email" required><br>
        <input name="city" placeholder="Enter city (e.g. Chennai)" required><br>
        <button type="submit">Get Weather</button>
        <button type="button" onclick="clearForm()">Clear</button>
      </form>
      {% if result %}
        <div class="result-box">{{ result }}</div>
      {% endif %}
      <div class="footer">
        Data provided by <a href="https://wttr.in" target="_blank">wttr.in</a>
      </div>
    </div>

    <script>
      function clearForm() {
        document.getElementById("weatherForm").reset();
      }
    </script>
  </body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(INDEX_HTML)

@app.route('/weather')
def weather():
    city = request.args.get('city', '').strip()
    if not city:
        return render_template_string(INDEX_HTML, result="⚠️ Please provide a city.")
    url = f"http://wttr.in/{city}?format=3"   # short format weather info
    try:
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        return render_template_string(INDEX_HTML, result=resp.text)
    except Exception as e:
        return render_template_string(INDEX_HTML, result=f"❌ Error fetching weather: {e}")

if __name__ == '__main__':
    # Use dynamic PORT for Heroku, default to 8080 locally
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port, debug=True)
