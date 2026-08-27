from flask import Flask, jsonify, render_template
import random  # for demo, simulates sensor values

# Tell Flask to look for HTML templates in the ../dashboard folder
app = Flask(__name__, template_folder='../dashboard')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/data')
def data():
    # Simulated sensor values
    temperature = round(random.uniform(20, 60), 2)
    vibration = round(random.uniform(0, 15), 2)
    return jsonify({"temperature": temperature, "vibration": vibration})

if __name__ == '__main__':
    app.run(debug=True)
