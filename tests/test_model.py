
import joblib
import pandas as pd
from pathlib import Path
from sklearn.metrics import f1_score

# Localizar e carregar o modelo treinado
caminho_modelo = Path(__file__).resolve().parent.parent / "artifacts" / "modelo_churn.joblib"

modelo = joblib.load(caminho_modelo)


def test_modelo_carrega_corretamente():
    """Verifica se o modelo foi carregado."""
    assert modelo is not None


def test_modelo_realiza_previsao():
    """Verifica se o modelo consegue prever o cancelamento."""

    cliente = pd.DataFrame([{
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
    }])

    previsao = modelo.predict(cliente)

    assert len(previsao) == 1
    assert previsao[0] in ["Yes", "No"]

def test_desempenho_minimo_modelo():
    """Verifica se o modelo atinge o F1-score mínimo."""

    # Localizar o arquivo com os dados de teste
    caminho_dados = Path(__file__).parent / "dados_teste.csv"

    # Carregar os dados
    dados = pd.read_csv(caminho_dados)

    # Separar as características das respostas corretas
    X_teste = dados.drop(columns=["Churn"])
    y_verdadeiro = dados["Churn"]

    # Fazer as previsões
    y_previsto = modelo.predict(X_teste)

    # Calcular o F1-score
    resultado = f1_score(
        y_verdadeiro,
        y_previsto,
        pos_label="Yes"
    )

    # Verificar se o resultado atingiu o mínimo esperado
    assert resultado >= 0.55, (
        f"F1-score abaixo do esperado: {resultado:.4f}"
    )
