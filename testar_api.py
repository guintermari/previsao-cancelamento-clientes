
import requests

# Dados de exemplo de um cliente
cliente = {
    "gender": "Female",
    "SeniorCitizen": 0,
    "Partner": "Yes",
    "Dependents": "No",
    "tenure": 5,
    "PhoneService": "Yes",
    "MultipleLines": "No",
    "InternetService": "Fiber optic",
    "OnlineSecurity": "No",
    "OnlineBackup": "No",
    "DeviceProtection": "No",
    "TechSupport": "No",
    "StreamingTV": "Yes",
    "StreamingMovies": "Yes",
    "Contract": "Month-to-month",
    "PaperlessBilling": "Yes",
    "PaymentMethod": "Electronic check",
    "MonthlyCharges": 89.85,
    "TotalCharges": 450.50
}

# Enviar os dados para o backend
resposta = requests.post(
    "http://127.0.0.1:5000/prever",
    json=cliente
)

# Mostrar o resultado
print("Status:", resposta.status_code)
print("Resultado:", resposta.json())
