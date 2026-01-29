# Emotion Detection Application

## Overview
This is an AI-based web application that performs emotion detection on text input using IBM's Watson NLP library. The application identifies and quantifies specific emotions (anger, disgust, fear, joy, and sadness) from user-provided text.

## Features
- **Emotion Analysis**: Detects 5 different emotions from text
- **Web Interface**: User-friendly Flask-based web application
- **REST API**: JSON API endpoint for programmatic access
- **Error Handling**: Comprehensive error handling for empty or invalid inputs
- **Unit Tests**: Complete test suite with 100% test pass rate
- **Static Analysis**: Code quality analysis using pylint
- **Packaging**: Ready-to-install Python package with setup.py

## Project Structure
```
emotion_detection/
 emotion_detection.py      # Core emotion detection module
 app.py                    # Flask web application
 test_emotion_detection.py # Unit tests
 setup.py                  # Package setup configuration
 requirements.txt          # Project dependencies
 README.md                 # This file
```

## Installation
```bash
# Install dependencies
pip install -r requirements.txt

# Or install as a package
pip install -e .
```

## Usage

### Web Application
```bash
python3 app.py
```
Then navigate to `http://localhost:5000` in your browser.

### API Usage
```bash
curl -X POST http://localhost:5000/emotion_detect \
  -H "Content-Type: application/json" \
  -d '{"text": "I am so happy today!"}'
```

### Python Module
```python
from emotion_detection import emotion_detector

result = emotion_detector("I love this!")
print(result)
# Output: {'anger': 0.1, 'disgust': 0.1, 'fear': 0.1, 'joy': 0.5, 'sadness': 0.1, 'dominant_emotion': 'joy'}
```

## Emotions Detected
- **Anger**: Level of anger expressed
- **Disgust**: Level of disgust expressed
- **Fear**: Level of fear expressed
- **Joy**: Level of joy/happiness expressed
- **Sadness**: Level of sadness expressed

## Testing
```bash
# Run all unit tests
python3 -m unittest test_emotion_detection -v

# Run specific test
python3 -m unittest test_emotion_detection.TestEmotionDetector.test_emotion_detector_with_positive_text
```

## Code Quality
```bash
# Run static code analysis
pylint emotion_detection.py
```

## Error Handling
The application handles:
- Empty text input
- Invalid JSON requests
- Missing required parameters
- Server-side exceptions

## Requirements
- Python 3.8+
- Flask 2.3.0+
- IBM Watson SDK 5.0.0+
- IBM Cloud SDK Core 3.0.0+

## License
Apache License 2.0

## Author
IBM Developer Skills Network

