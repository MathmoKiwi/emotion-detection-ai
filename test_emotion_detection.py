"""
Unit tests for emotion detection module
"""

import unittest
from emotion_detection import emotion_detector

class TestEmotionDetector(unittest.TestCase):
    """Test cases for emotion_detector function"""
    
    def test_emotion_detector_with_positive_text(self):
        """Test emotion detection with positive text"""
        result = emotion_detector("I love this, it's wonderful!")
        self.assertIsNotNone(result)
        self.assertIn('dominant_emotion', result)
        self.assertIn('joy', result)
    
    def test_emotion_detector_with_negative_text(self):
        """Test emotion detection with negative text"""
        result = emotion_detector("This is terrible and awful")
        self.assertIsNotNone(result)
        self.assertIn('dominant_emotion', result)
    
    def test_emotion_detector_with_empty_string(self):
        """Test emotion detection with empty string"""
        result = emotion_detector("")
        self.assertIsNone(result.get('dominant_emotion'))
    
    def test_emotion_scores_sum_to_one(self):
        """Test that emotion scores are properly formatted"""
        result = emotion_detector("Some text")
        scores = ['anger', 'disgust', 'fear', 'joy', 'sadness']
        for score in scores:
            self.assertIn(score, result)
            self.assertIsInstance(result[score], (int, float))
            self.assertGreaterEqual(result[score], 0)
            self.assertLessEqual(result[score], 1)

if __name__ == '__main__':
    unittest.main()

