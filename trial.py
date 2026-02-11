import json 
import requests


url = 'https://docilely-overflat-versie.ngrok-free.dev//Heart_disease_Prediction'

input_data = {  'Age' : 37,
                'Sex' : 1,
                 'Cp' : 2,
                'Trestbps' : 130,
                'Chol': 250,
                'Restecg' : 1,
                'Thalach' : 187,
                'Exang' : 0,
                'Oldpeak' : 3.5,
                'Slope' : 0 ,
                'Ca' : 0,
                'Thal' : 2}

input_json = json.dumps(input_data)

response = requests.post(url, data=input_json)

print(response.text)