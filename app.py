
import joblib
import pandas as pd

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


# Rota inicial para verificar se a API está funcionando
@app.route("/", methods=["GET"])
def inicio():
    return jsonify({
        "mensagem": "API de previsao de cancelamento de clientes funcionando!"
    })


# Rota para realizar previsões
@app.route("/prever", methods=["POST"])
def prever():

    # Receber os dados enviados pelo usuário
    dados = request.get_json()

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
