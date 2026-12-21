"""
This is the emotion detector
"""
import requests
from flask import flask

emotion_detector = Flask("Emotion Detector")
@emotion_detector.route('/')
def emotion_detector(text_to_analyze: str) -> dict:
    """This is the function"""
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    headers = {
       "accept": "application/json",
       "content-type": "application/json",
       "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
    }
    input_json = {
        "raw_document": {"text": text_to_analyze} 
        }
    response = requests.post(url, headers=headers, json=input_json)
    print(response.json())
    return response.json()
    
if name=="main""
    emotion_detector.run()