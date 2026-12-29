import json
import requests

def emotion_detector(text_to_analyze):
    """Run Watson NLP emotion detection and return formatted scores."""
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    input_json = {"raw_document": {"text": text_to_analyze}}

    response = requests.post(url, json=input_json, headers=headers)

    # Blank input: the server returns status code 400
    if response.status_code == 400:
        keys = ['anger', 'disgust', 'fear', 'joy', 'sadness', 'dominant_emotion']
        return dict.fromkeys(keys, None)

    response_dict = json.loads(response.text)
    emotions = response_dict['emotionPredictions'][0]['emotion']

    result = {
        'anger': emotions['anger'],
        'disgust': emotions['disgust'],
        'fear': emotions['fear'],
        'joy': emotions['joy'],
        'sadness': emotions['sadness']
    }
    result['dominant_emotion'] = max(result, key=result.get)

    return result