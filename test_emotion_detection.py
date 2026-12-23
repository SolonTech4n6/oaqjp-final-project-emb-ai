""" Unit Test Script"""
import unittest

from emotion_detection import emotion_detector
class TestEmotionDetection(unittest.TestCase):
    def test_emotion_detector(self):
        test1 = emotion_detector("I am glad this happened")
        self.assertEqual(emotion_detector("test1['dominant_emotion]", 'joy'))
        test2 = emotion_detector("I am really mad about this")
        self.assertEqual(emotion_detector("test2['dominant_emotion]", 'anger'))
        test3 = emotion_detector("I feel disgusted just hearing about this")
        self.assertEqual(emotion_detector("test3['dominant_emotion]", 'disgust'))
        test4 = emotion_detector("I am so sad about this")
        self.assertEqual(emotion_detector("test4['dominant_emotion]", 'sadness'))
        test5 =emotion_detector("I am really afraid that this will happen")
        self.assertEqual(emotion_detector("test5['dominant_emotion]", 'fear'))

if __name__ == '__main__'"
    inittest.main()

