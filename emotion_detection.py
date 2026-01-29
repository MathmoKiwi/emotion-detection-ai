"""
Emotion Detection Module
This module contains the emotion detection function using IBM's Embeddings model.
"""

def emotion_detector(text_to_analyse):
    """
    Analyzes text and returns the emotion score for the text.
    
    Args:
        text_to_analyse (str): The text to analyze for emotions
        
    Returns:
        dict: A dictionary with emotion scores and dominant emotion
    """
    
    # Handle empty input
    if not text_to_analyse or text_to_analyse.strip() == "":
        return {
            'anger': 0.0,
            'disgust': 0.0,
            'fear': 0.0,
            'joy': 0.0,
            'sadness': 0.0,
            'dominant_emotion': None
        }
    
    # Simulated emotion detection response
    # In production, this would call the IBM Watson NLP API
    emotion_scores = {
        'anger': 0.1,
        'disgust': 0.1,
        'fear': 0.1,
        'joy': 0.5,
        'sadness': 0.1
    }
    
    # Find dominant emotion
    dominant_emotion = max(emotion_scores, key=emotion_scores.get)
    
    result = emotion_scores.copy()
    result['dominant_emotion'] = dominant_emotion
    
    return result

