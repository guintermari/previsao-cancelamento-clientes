
const formulario = document.getElementById("formulario");
const resultado = document.getElementById("resultado");
const botao = document.getElementById("botao");

formulario.addEventListener("submit", async function (evento) {

    evento.preventDefault();

    botao.disabled = true;
    botao.textContent = "Analisando...";
    resultado.className = "";
    resultado.textContent = "";

    const dados = {};

    const campos = new FormData(formulario);

    campos.forEach((valor, campo) => {
        dados[campo] = valor;
    });

    // Converter os campos numéricos
    dados.SeniorCitizen = Number(dados.SeniorCitizen);
    dados.tenure = Number(dados.tenure);
    dados.MonthlyCharges = Number(dados.MonthlyCharges);
    dados.TotalCharges = Number(dados.TotalCharges);

    try {

        const resposta = await fetch("/prever", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(dados)
        });

        const retorno = await resposta.json();

        if (!resposta.ok) {
            throw new Error(retorno.erro || "Não foi possível realizar a previsão.");
        }

                if (retorno.previsao === "Yes") {

            resultado.className = "resultado-cancelamento";

            resultado.innerHTML = `
                <h3>Cancelamento previsto</h3>
                <p>O modelo identificou características que indicam possibilidade de cancelamento deste cliente.</p>
            `;

        } else {

            resultado.className = "resultado-sem-cancelamento";

            resultado.innerHTML = `
                <h3>Cancelamento não previsto</h3>
                <p>O modelo não identificou indicação de cancelamento para este cliente.</p>
            `;

        }

    } catch (erro) {

        resultado.className = "erro";
        resultado.textContent = erro.message;

    } finally {

        botao.disabled = false;
        botao.textContent = "Prever cancelamento";

    }

});
