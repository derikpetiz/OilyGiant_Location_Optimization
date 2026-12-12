# 🛢️ Projeto de Otimização de Margem de Lucro: Seleção de Regiões para Poços de Petróleo (OilyGiant)

> **Result:** Linear Regression + 1,000 bootstrap resamples over 200 wells: best region expected profit US$4.54M with 2.30% risk of loss on a US$100M budget. This is an estimate under the stated assumptions, not a guaranteed profit.

---

## 📌 1. Apresentação e Contexto de Negócio
A empresa petrolífera **OilyGiant** busca identificar a melhor região para o desenvolvimento de **200 novos poços de petróleo**. O orçamento total alocado para a operação é de **$100.000.000** ($100 milhões de dólares), com dados disponíveis em três regiões distintas (Região 0, Região 1 e Região 2).

### 💡 Premissas Financeiras e Regras de Negócio:
* **Investimento total:** $100.000.000 (para 200 poços).
* **Custo por poço:** $500.000 ($100M / 200 poços).
* **Receita por unidade de volume:** $4.500 por unidade de volume (1 unidade = 1.000 barris).
* **Critério de Governança de Risco:** A região escolhida deve apresentar um risco de prejuízo financeiro **inferior a 2,5%**.

---

## 📐 2. Cálculo do Ponto de Equilíbrio (Break-Even Point)
Para que o investimento não gere prejuízo:

$$\text{Volume Total Necessário} = \frac{\$100.000.000}{\$4.500} = 22.222,22 \text{ unidades}$$

$$\text{Volume Médio Mínimo por Poço} = \frac{22.222,22}{200} = 111,11 \text{ unidades (mil barris)}$$

### 🔎 Análise Crítica Populacional:
* **Região 0:** Média populacional de ~92,50 mil barris/poço.
* **Região 1:** Média populacional de ~68,72 mil barris/poço.
* **Região 2:** Média populacional de ~95,00 mil barris/poço.

**Conclusão de Negócio:** Nenhuma região atinge a média mínima exigida de 111,11 mil barris via amostragem aleatória. Torna-se indispensável o desenvolvimento de um modelo preditivo de **Regressão Linear** para selecionar os 200 poços com maior potencial produtivo estimado em cada região.

---

## 🛠️ 3. Tecnologias e Metodologia Utilizada
* **Linguagem:** Python 3.x
* **Manipulação e Análise de Dados:** Pandas, NumPy
* **Visualização:** Matplotlib, Seaborn
* **Machine Learning:** Scikit-Learn (`LinearRegression`, `StandardScaler`, `train_test_split`)
* **Validação Estatística de Risco:** Amostragem por Bootstrap (1.000 reamostragens com reposição)

---

## 📊 4. Desempenho dos Modelos por Região
Os dados de cada região foram divididos na proporção de **75% Treino / 25% Validação**, aplicando `StandardScaler` nas variáveis numéricas de entrada:

| Região | Volume Médio Previsto (mil barris) | RMSE do Modelo | Desempenho Preditivo |
| :---: | :---: | :---: | :---: |
| **Região 0** | 92,59 | 37,58 | Alta variabilidade |
| **Região 1** | 68,73 | **0,89** | Erro de validação muito baixo neste conjunto |
| **Região 2** | 94,97 | 40,03 | Maior incerteza amostral |

---

## 🎲 5. Análise de Risco com Bootstrapping (1.000 Reamostragens)
Para simular o cenário real de exploração (onde 500 poços são mapeados e os 200 melhores são escolhidos pelo modelo), aplicou-se a técnica de Bootstrap para calcular a distribuição de lucros e o risco:

| Região | Lucro Médio Líquido (USD) | Intervalo de Confiança (95%) | Risco de Prejuízo | Status de Risco |
| :---: | :---: | :---: | :---: | :---: |
| **Região 0** | US$ 3.816.285,42 | [-US$ 974.513,12 ; US$ 8.785.099,43] | 7,30% | ❌ Reprovado (> 2,5%) |
| **Região 1** | **US$ 4.545.975,29** | **[+US$ 242.137,45 ; US$ 8.701.936,76]** | **2,30%** | **✅ APROVADO (< 2,5%)** |
| **Região 2** | US$ 4.125.023,03 | [-US$ 1.086.948,55 ; US$ 9.436.797,26] | 6,10% | ❌ Reprovado (> 2,5%) |

---

## 🎯 6. Conclusão e Recomendação Executiva

Embora a Região 1 possua o menor volume médio bruto por poço, seus dados apresentam um padrão linear muito forte entre as variáveis de entrada e a produção (RMSE de apenas 0,89 na validação). Isso permite ao modelo selecionar os poços com maior potencial estimado de forma mais precisa do que nas demais regiões.

**Recomendação:** Alocar o investimento de **$100 milhões na Região 1**. Nas simulações de bootstrap, o lucro esperado foi de **US$ 4,54 milhões**, com **risco estimado de prejuízo de 2,30%** e intervalo de confiança de 95% inteiramente positivo ([+US$ 242.137,45 ; US$ 8.701.936,76]). Esses números são estimativas sob as premissas adotadas — não um lucro garantido.

---

## 🚀 How to run / Como Executar

1. Clone o repositório:
   ```bash
   git clone https://github.com/derikpetiz/OilyGiant_Location_Optimization.git
   cd OilyGiant_Location_Optimization
   ```
2. Instale as dependências (Python 3.12 recomendado):
   ```bash
   pip install -r requirements.txt
   ```
3. Abra e execute o notebook:
   ```bash
   jupyter notebook OilyGiant.ipynb
   ```

---

## ⚠️ Limitations / Limitações

- As estimativas de lucro e risco dependem das premissas financeiras fixas ($100M de orçamento, $4.500 por unidade de volume); mudanças no preço do barril, nos custos ou no orçamento mudam o resultado.
- O bootstrap reamostra os mesmos dados históricos: ele mede a incerteza amostral, mas não captura choques de mercado, custos operacionais, impostos, licenciamento ou riscos geológicos reais.
- O RMSE muito baixo da Região 1 (0,89) reflete a relação quase linear presente neste conjunto de dados; em dados reais de campo, essa precisão pode não se repetir.
- A seleção dos 200 melhores poços assume que as previsões do modelo se mantêm fora da amostra; erro de previsão, viés de seleção e degradação dos poços ao longo do tempo não foram modelados.

---

## 👤 Autor

**Derik Petiz** — Cientista de Dados & IA

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Derik_Petiz-blue.svg)](https://www.linkedin.com/in/derikpetiz)
[![GitHub](https://img.shields.io/badge/GitHub-derikpetiz-black.svg)](https://github.com/derikpetiz)


---

## 🔁 Reprodutibilidade, seeds e testes

- **Seed verificada no código do notebook:** a divisão treino/validação usa `train_test_split(..., random_state=12345)`; no bootstrap, cada reamostragem usa `random_state=state` no laço de estados, o que torna a sequência de 1.000 reamostragens reproduzível com as versões fixadas em `requirements.txt`. (Observação honesta: um comentário em markdown do notebook menciona `random_state=42`, mas o valor efetivamente executado no código é `12345` — a lógica do notebook não foi alterada.)
- **Testes automatizados:** `pytest` valida o schema dos três arquivos `geo_data_*.csv` (colunas `id, f0, f1, f2, product`, valores numéricos, `product >= 0` — há poços com volume zero — e presença de valores positivos); o CI roda a suíte a cada push/PR.
