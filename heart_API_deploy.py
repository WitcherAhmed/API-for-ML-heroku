from fastapi import FastAPI
from pydantic import BaseModel
import pickle 
import json

app = FastAPI()

class model_input(BaseModel):
    Age : int
    Sex : int
    Cp : int
    Trestbps : int
    Chol: int
    Restecg : int
    Thalach : int
    Exang : int
    Oldpeak : float
    Slope : int 
    Ca : int
    Thal : int

heart_model = pickle.load(open('E:/Work/Python/Model Deployment/heart_disease_model.sav', 'rb'))


@app.post('/Heart_disease_Prediction')
def heart_pred(input_parameters : model_input):
    input_data = input_parameters.json()
    input_dictionary = json.loads(input_data)
    
    ag = input_dictionary['Age']
    gender = input_dictionary['Sex']
    cp = input_dictionary['Cp']
    trest = input_dictionary['Trestbps']
    cho = input_dictionary['Chol']
    rest = input_dictionary['Restecg']
    tha = input_dictionary['Thalach']
    exa = input_dictionary['Exang']
    old = input_dictionary['Oldpeak']
    slo = input_dictionary['Slope']
    ca = input_dictionary['Ca']
    thal = input_dictionary['Thal']
    
    input_list = [ag, gender, cp, trest, cho, rest, tha, exa, old, slo, ca, thal]
    
    prediction = heart_model.predict([input_list])
    
    if(prediction[0] == 0):
        return "The Person is Healthy"
    else:
        return "The person is Sick"