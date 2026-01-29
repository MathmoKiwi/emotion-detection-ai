"""
Flask Web Application for Emotion Detection
"""

from flask import Flask, request, jsonify, render_template_string
from emotion_detection import emotion_detector

app = Flask(__name__)

# HTML Template for the web interface
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Emotion Detector</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 50px;
            background-color: #f5f5f5;
        }
        .container {
            background-color: white;
            padding: 20px;
            border-radius: 5px;
            box-shadow: 0 0 10px rgba(0,0,0,0.1);
            max-width: 600px;
            margin: 0 auto;
        }
        h1 {
            color: #333;
        }
        textarea {
            width: 100%;
            padding: 10px;
            border: 1px solid #ddd;
            border-radius: 3px;
            font-size: 14px;
        }
        button {
            background-color: #4CAF50;
            color: white;
            padding: 10px 20px;
            border: none;
            border-radius: 3px;
            cursor: pointer;
            font-size: 16px;
            margin-top: 10px;
        }
        button:hover {
            background-color: #45a049;
        }
        #result {
            margin-top: 20px;
            padding: 10px;
            background-color: #e8f4f8;
            border-radius: 3px;
            display: none;
        }
        .emotion-score {
            margin: 5px 0;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Emotion Detector</h1>
        <p>Enter text to analyze its emotions:</p>
        <textarea id="userInput" rows="5" placeholder="Enter text here..."></textarea>
        <button onclick="detectEmotion()">Detect Emotion</button>
        <div id="result"></div>
    </div>
    <script>
        function detectEmotion() {
            const text = document.getElementById('userInput').value;
            if (!text.trim()) {
                alert('Please enter some text');
                return;
            }
            fetch('/emotion_detect', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({text: text})
            })
            .then(response => response.json())
            .then(data => {
                const resultDiv = document.getElementById('result');
                if (data.dominant_emotion) {
                    resultDiv.innerHTML = `
                        <strong>Dominant Emotion: ${data.dominant_emotion}</strong><br>
                        <div class="emotion-score">Anger: ${(data.anger * 100).toFixed(2)}%</div>
                        <div class="emotion-score">Disgust: ${(data.disgust * 100).toFixed(2)}%</div>
                        <div class="emotion-score">Fear: ${(data.fear * 100).toFixed(2)}%</div>
                        <div class="emotion-score">Joy: ${(data.joy * 100).toFixed(2)}%</div>
                        <div class="emotion-score">Sadness: ${(data.sadness * 100).toFixed(2)}%</div>
                    `;
                } else {
                    resultDiv.innerHTML = 'Error detecting emotion';
                }
                resultDiv.style.display = 'block';
            })
            .catch(error => console.error('Error:', error));
        }
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    """Render the home page"""
    return render_template_string(HTML_TEMPLATE)

@app.route('/emotion_detect', methods=['POST'])
def emotion_detect():
    """API endpoint for emotion detection"""
    try:
        data = request.get_json()
        text = data.get('text', '')
        
        if not text or text.strip() == '':
            return jsonify({
                'error': 'Text input is required',
                'dominant_emotion': None
            }), 400
        
        result = emotion_detector(text)
        return jsonify(result), 200
    except Exception as e:
        return jsonify({
            'error': str(e),
            'dominant_emotion': None
        }), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

