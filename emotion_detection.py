"""
This is the emotion detector web app.
"""
import requests
from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def emotion_detector():
    """This is the function"""
    text_to_analyze = request.args.get('textToAnalyze', '').strip()   
    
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
    return response.json()
    
if __name__ == "__main__":
    app.run(debug=True)
