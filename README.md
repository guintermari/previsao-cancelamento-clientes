
# Previsão de Cancelamento de Clientes (Customer Churn Prediction)

## Sobre o projeto

Este projeto foi desenvolvido como parte do MVP da pós-graduação em Engenharia de Software.

O objetivo é desenvolver um modelo de Machine Learning capaz de prever a possibilidade de cancelamento de clientes de uma empresa de telecomunicações, utilizando informações sobre contratos, serviços contratados, tempo de relacionamento e valores pagos.

A solução contempla o desenvolvimento de um modelo de classificação e de uma aplicação Full Stack, permitindo que novos dados sejam informados pelo usuário e analisados pelo modelo treinado.

## Dataset

Foi utilizado o dataset **Telco Customer Churn**, disponibilizado publicamente no GitHub.

O conjunto de dados contém informações de clientes de uma empresa de telecomunicações, incluindo características demográficas, serviços contratados, informações financeiras e a indicação de cancelamento.

**Fonte dos dados:**

https://raw.githubusercontent.com/cc-jones001/customer-churn-prediction/main/data/Telco-Customer-Churn.csv

A variável alvo utilizada foi `Churn`, que indica se o cliente cancelou ou não o serviço.

## Tecnologias utilizadas

- Python
- Pandas
- NumPy
- Scikit-Learn
- Flask
- HTML
- CSS
- JavaScript
- Joblib
- PyTest
- Google Colab

## Desenvolvimento do modelo

Foram utilizados quatro algoritmos clássicos de classificação:

- K-Nearest Neighbors (KNN)
- Árvore de Decisão
- Naive Bayes
- Support Vector Machine (SVM)

O desenvolvimento contemplou as seguintes etapas:

1. Carregamento e exploração dos dados.
2. Tratamento de valores ausentes e preparação das variáveis.
3. Separação dos dados em conjuntos de treino e teste (Holdout).
4. Transformação das variáveis numéricas e categóricas.
5. Construção de pipelines de processamento e modelagem.
6. Treinamento dos algoritmos de classificação.
7. Otimização dos hiperparâmetros utilizando Cross-Validation.
8. Avaliação e comparação dos modelos.
9. Seleção e exportação do modelo com melhor desempenho.

### Resultado dos modelos

O modelo selecionado foi a Árvore de Decisão otimizada, que apresentou o melhor F1-score entre os modelos avaliados.

| Métrica | Resultado |
|---|---:|
| Acurácia | 79,70% |
| Precisão | 63,10% |
| Recall | 56,68% |
| F1-score | 59,72% |

O modelo completo, incluindo as etapas de pré-processamento, foi exportado utilizando Joblib.

## Aplicação Full Stack

A aplicação foi desenvolvida utilizando Flask no back-end e HTML, CSS e JavaScript no front-end.

O sistema permite que o usuário informe os dados de um cliente por meio de um formulário. Essas informações são enviadas para a API, que realiza as validações necessárias e utiliza o modelo treinado para gerar a previsão.

O resultado é exibido diretamente na interface, indicando se o modelo prevê ou não a possibilidade de cancelamento.

### Funcionalidades

- Formulário para entrada dos dados do cliente.
- Validação das informações recebidas.
- Integração entre front-end e back-end.
- Carregamento do modelo treinado no back-end.
- Previsão de cancelamento.
- Exibição do resultado na tela.

## Testes automatizados

Foram desenvolvidos testes utilizando PyTest para verificar:

- Se o modelo é carregado corretamente.
- Se o modelo consegue realizar previsões.
- Se o desempenho do modelo atende ao limite mínimo estabelecido.

Foi definido um F1-score mínimo de 0,55 como requisito de desempenho.

Dessa forma, o teste verifica se o modelo atinge o limite estabelecido antes de ser utilizado na aplicação.


## Como executar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/guintermari/previsao-cancelamento-clientes
```

Entre na pasta do projeto:

```bash
cd customer-churn-prediction
```

### 2. Criar o ambiente virtual

```bash
python -m venv .venv
```

Ative o ambiente virtual no Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4. Executar a aplicação

```bash
python app.py
```

Acesse a aplicação pelo navegador:

http://127.0.0.1:5000/

### 5. Executar os testes automatizados

Com o ambiente virtual ativado, execute:

```bash
python -m pytest tests/test_model.py -v
```

Os testes verificarão o carregamento, a capacidade de previsão e o desempenho mínimo do modelo.

## Segurança e proteção de dados

A segurança e a privacidade das informações são aspectos importantes no desenvolvimento da solução.

Entre as boas práticas consideradas estão:

- Remoção de identificadores individuais, como a coluna `customerID`, durante o pré-processamento.
- Anonimização de informações que possam identificar os clientes.
- Validação dos dados recebidos pela API.
- Proteção das informações durante o armazenamento e a transmissão.
- Controle de acesso para evitar a utilização indevida dos dados.

Essas práticas contribuem para preservar a privacidade dos clientes e aumentar a confiabilidade da aplicação.

## Considerações finais

O projeto permitiu aplicar conceitos de Machine Learning e desenvolvimento Full Stack em um problema de classificação.

A partir da comparação de diferentes algoritmos, foi possível selecionar um modelo de Árvore de Decisão otimizado para prever a possibilidade de cancelamento de clientes.

A integração com uma aplicação web possibilitou utilizar o modelo treinado para analisar novos dados e apresentar os resultados ao usuário.

Além disso, a implementação de testes automatizados contribuiu para verificar se o modelo atende ao requisito mínimo de desempenho estabelecido.
