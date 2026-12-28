"""
This is the emotion detector web app.
"""
import requests

def extract_emotions(response_dict):
    """Extract emotion scores and find the dominant emotion"""
    emotions = response_dict['emotionPredictions'][0]['emotion']
    dominant_emotion = max(emotions, key=emotions.get)
    return {
        "anger": emotions['anger'],
        "disgust": emotions['disgust'],
        "fear": emotions['fear'],
        "joy": emotions['joy'],
        "sadness": emotions['sadness'],
        "dominant_emotion": dominant_emotion
    }

def emotion_detector(text_to_analyze):
    """This is the function"""
    text_to_analyze = text_to_analyze.strip()   
    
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
    
    if response.status_code == 400:
        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }
    
    formatted_response = response.json()
    result = extract_emotions(formatted_response)
    return result
    
if __name__ == "__main__":
    emotion_detector(text_to_analyze)
