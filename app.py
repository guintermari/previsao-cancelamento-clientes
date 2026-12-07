
import joblib
import pandas as pd
import numpy as np

from flask import Flask, request, jsonify

# Criar a aplicação Flask
app = Flask(__name__)

# Carregar o modelo treinado
modelo = joblib.load("artifacts/modelo_churn.joblib")


# Colunas utilizadas pelo modelo
colunas = [
    "gender",
    "SeniorCitizen",
    "Partner",
    "Dependents",
    "tenure",
    "PhoneService",
    "MultipleLines",
    "InternetService",
    "OnlineSecurity",
    "OnlineBackup",
    "DeviceProtection",
    "TechSupport",
    "StreamingTV",
    "StreamingMovies",
    "Contract",
    "PaperlessBilling",
    "PaymentMethod",
    "MonthlyCharges",
    "TotalCharges"
]


# Valores permitidos para cada campo categórico
valores_permitidos = {
    "gender": ["Female", "Male"],
    "Partner": ["Yes", "No"],
    "Dependents": ["Yes", "No"],
    "PhoneService": ["Yes", "No"],
    "MultipleLines": ["Yes", "No", "No phone service"],
    "InternetService": ["DSL", "Fiber optic", "No"],
    "OnlineSecurity": ["Yes", "No", "No internet service"],
    "OnlineBackup": ["Yes", "No", "No internet service"],
    "DeviceProtection": ["Yes", "No", "No internet service"],
    "TechSupport": ["Yes", "No", "No internet service"],
    "StreamingTV": ["Yes", "No", "No internet service"],
    "StreamingMovies": ["Yes", "No", "No internet service"],
    "Contract": ["Month-to-month", "One year", "Two year"],
    "PaperlessBilling": ["Yes", "No"],
    "PaymentMethod": [
        "Electronic check",
        "Mailed check",
        "Bank transfer (automatic)",
        "Credit card (automatic)"
    ]
}



# Rota inicial para verificar se a API está funcionando
@app.route("/", methods=["GET"])
def inicio():
    return jsonify({
        "mensagem": "API de previsao de cancelamento de clientes funcionando!"
    })


# Rota para verificar a saude da API
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "mensagem": "API funcionando corretamente!"
    }), 200


# Rota para realizar previsões
@app.route("/prever", methods=["POST"])
def prever():

    # Receber os dados enviados pelo usuário
    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify({"erro": "Envie os dados em formato JSON."}), 400

    # Verificar se todos os campos foram enviados
    campos_faltantes = [
        coluna for coluna in colunas if coluna not in dados
    ]

    if campos_faltantes:
        return jsonify({
            "erro": "Existem campos obrigatorios nao informados.",
            "campos_faltantes": campos_faltantes
        }), 400

    # Verificar se os valores categóricos são permitidos
    for campo, valores in valores_permitidos.items():
        if dados[campo] not in valores:
            return jsonify({
                "erro": f"Valor inválido para o campo {campo}.",
                "valores_permitidos": valores
            }), 400

    try:
        # Organizar os dados em uma tabela
        entrada = pd.DataFrame(
            [[dados[coluna] for coluna in colunas]],
            columns=colunas
        )

        # Converter os campos numéricos
        entrada["SeniorCitizen"] = pd.to_numeric(
            entrada["SeniorCitizen"], errors="raise"
        )

        entrada["tenure"] = pd.to_numeric(
            entrada["tenure"], errors="raise"
        )

        entrada["MonthlyCharges"] = pd.to_numeric(
            entrada["MonthlyCharges"], errors="raise"
        )

        entrada["TotalCharges"] = pd.to_numeric(
            entrada["TotalCharges"], errors="raise"
            
        )

        # Verificar se os campos numéricos possuem valores válidos
        if entrada[["SeniorCitizen", "tenure", "MonthlyCharges", "TotalCharges"]].isna().any().any():
            return jsonify({
                "erro": "Os campos numericos nao podem ficar vazios."
            }), 400

        # Verificar se os campos numéricos possuem valores finitos
        if not np.isfinite(
            entrada[["SeniorCitizen", "tenure", "MonthlyCharges", "TotalCharges"]]
        ).all().all():
            return jsonify({
                "erro": "Os campos numericos devem conter valores finitos."
            }), 400

        if entrada["SeniorCitizen"].iloc[0] not in [0, 1]:
            return jsonify({
                "erro": "SeniorCitizen deve ser 0 ou 1."
            }), 400

        if not 0 <= entrada["tenure"].iloc[0] <= 72:
            return jsonify({
                "erro": "Tenure deve estar entre 0 e 72 meses."
            }), 400

        if entrada["MonthlyCharges"].iloc[0] < 0:
            return jsonify({
                "erro": "MonthlyCharges nao pode ser negativo."
            }), 400

        if entrada["TotalCharges"].iloc[0] < 0:
            return jsonify({
                "erro": "TotalCharges nao pode ser negativo."
            }), 400


        # Fazer a previsão
        resultado = modelo.predict(entrada)[0]

        # Retornar o resultado
        return jsonify({
            "previsao": str(resultado),
            "mensagem": (
                "Cliente com previsao de cancelamento."
                if resultado == "Yes"
                else "Cliente sem previsao de cancelamento."
            )
        })

    except (ValueError, TypeError) as erro:
        return jsonify({
            "erro": "Verifique os valores informados.",
            "detalhe": str(erro)
        }), 400


# Executar a aplicação
if __name__ == "__main__":
    app.run(debug=True)
