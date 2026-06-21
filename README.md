# 🚗 Estimativa de Preço de Automóveis Usados

Este projeto aplica técnicas de Inteligência Computacional e Engenharia de Software para estimar o valor de mercado de veículos usados com base em suas características técnicas e comerciais.

## 📊 O Problema e a Base de Dados

O objetivo é resolver um problema de **Regressão**. Utilizando a base de dados [Craigslist Cars & Trucks](https://www.kaggle.com/datasets/austinreese/craigslist-carstrucks-data) (Kaggle), o modelo aprende a prever a variável contínua `price` (preço em USD) a partir de atributos como ano de fabricação, quilometragem, marca, combustível, transmissão, condição e tipo de veículo.

| Item | Detalhe |
|------|---------|
| **Fonte** | Kaggle — Austin Reese / Craigslist scrape |
| **Registros** | 371.655 (após filtragem na ingestão) |
| **Tipo do problema** | Regressão supervisionada |
| **Variável alvo** | `price` (contínua, USD) |

### Variáveis do Dataset

| Coluna | Tipo | Descrição |
|--------|------|-----------|
| `brand` | Categórica | Marca do fabricante (ex.: toyota, ford, chevrolet) |
| `year` | Numérica | Ano de fabricação (1990–2024) |
| `mileage` | Numérica | Quilometragem percorrida (odômetro) |
| `price` | Numérica | Preço de venda — **variável alvo** |
| `fuel` | Categórica | Tipo de combustível (gas, diesel, electric, etc.) |
| `transmission` | Categórica | Tipo de transmissão (automatic, manual, other) |
| `condition` | Categórica | Estado do veículo (good, excellent, fair, etc.) |
| `type` | Categórica | Tipo de carroceria (sedan, pickup, SUV, etc.) |

> Colunas originais `manufacturer` e `odometer` são renomeadas para `brand` e `mileage` na ingestão.

## 🛠️ Tecnologias e Bibliotecas Utilizadas

- **Linguagem:** Python 3.10+
- **Ambiente Virtual:** `venv`
- **Manipulação e EDA:** `pandas`, `numpy`, `matplotlib`, `seaborn`, `plotly`
- **Machine Learning:** `scikit-learn`
- **Persistência & Testes:** `joblib`, `pytest`
- **Download de dados:** `kagglehub`

## ⚙️ Como Executar o Projeto

1. **Clonar o Repositório e Entrar na Pasta:**

   ```bash
   git clone https://github.com/seu-usuario/data-analysis.git
   cd data-analysis
   ```

2. **Criar e Ativar o Ambiente Virtual:**

   ```bash
   python -m venv .venv
   source .venv/bin/activate        # Linux/Mac
   .venv\Scripts\activate           # Windows
   ```

3. **Instalar Dependências:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Baixar o Dataset do Kaggle:**

   ```bash
   python -m src.ingestion.load_data --download
   ```

5. **Executar o Pipeline Completo:**

   ```bash
   python main.py
   ```

6. **Análise Exploratória (Notebook):**

   ```bash
   pip install jupyter
   jupyter notebook notebooks/01_eda_used_cars.ipynb
   ```

7. **Rodar os Testes:**

   ```bash
   pytest tests/ -v
   ```

8. **Gerar Apresentação:**

   ```bash
   pip install python-pptx
   python scripts/generate_presentation.py
   ```

## 📈 Resultados Obtidos

Métricas no conjunto de teste (74.331 amostras, hold-out 20%):

| Métrica | Valor | Interpretação |
|---------|-------|---------------|
| **MAE** | 2.583,86 | Erro médio de ~US$ 2.584 por veículo |
| **MSE** | 37.093.115,63 | Penaliza erros grandes ao quadrado |
| **RMSE** | 6.090,41 | Desvio típico das predições em USD |
| **R²** | 0,8313 | O modelo explica ~83% da variação de preço |

**Split:** 297.324 treino / 74.331 teste (80/20, `random_state=42`)

**Justificativa do hold-out:** Com ~370 mil registros, a divisão simples 80/20 oferece amostras suficientes para treino e teste, mantendo reprodutibilidade e eficiência computacional. Cross-validation pode ser adicionada como melhoria futura.

Artefatos gerados:
- Modelo: `models_saved/random_forest_car_model.pkl`
- Métricas: `metrics/results.json`
- EDA: `notebooks/01_eda_used_cars.ipynb`
- Apresentação: `docs/apresentacao.pptx`

## 📁 Estrutura do Projeto

```
data-analysis/
├── data/raw/              # Dados brutos (used_cars.csv)
├── notebooks/             # EDA e figuras
├── src/
│   ├── ingestion/         # Fase 1: Carregamento + download Kaggle
│   ├── preprocessing/     # Fase 2: Limpeza, encoding, scaling
│   ├── models/            # Fase 3: Treinamento Random Forest
│   └── evaluation/        # Fase 4: Métricas de regressão
├── tests/                 # Testes unitários (pytest)
├── metrics/               # Resultados JSON
├── models_saved/          # Modelos .pkl
├── docs/                  # Apresentação
├── scripts/               # Utilitários (geração de slides)
└── main.py                # Orquestrador do pipeline
```

## 👥 Equipe

| Fase | Responsável | Módulo |
|------|-------------|--------|
| 1 | Aluno 1 | Ingestão de Dados |
| 2 | Aluno 2 | Pré-processamento |
| 3 | Aluno 3 | Modelagem |
| 4 | Aluno 4 | Avaliação e Testes |

## ⚖️ Considerações Éticas

- Os dados são listings públicos do Craigslist, sem identificação pessoal direta.
- Listings incompletos ou preços atípicos podem introduzir viés no modelo.
- A estimativa é auxiliar e não substitui avaliação profissional de veículos.
- Recomenda-se transparência sobre a margem de erro (~US$ 2.584 em média) ao usar o sistema.

## 📚 Referências (ABNT)

REESE, Austin. **Craigslist Cars and Trucks Dataset**. Kaggle, 2019. Disponível em: https://www.kaggle.com/datasets/austinreese/craigslist-carstrucks-data. Acesso em: 21 jun. 2025.

PEDREGOSA, Fabian et al. **Scikit-learn: Machine Learning in Python**. *Journal of Machine Learning Research*, v. 12, p. 2825-2830, 2011.

McKINNEY, Wes. **Data Structures for Statistical Computing in Python**. *Proceedings of the 9th Python in Science Conference*, p. 56-61, 2010.

HUNTER, John D. **Matplotlib: A 2D Graphics Environment**. *Computing in Science & Engineering*, v. 9, n. 3, p. 90-95, 2007.

SANTOS, Edvonaldo Horácio dos. **Projeto de Inteligência Computacional — Critérios e Requisitos**. Instituto Federal de Alagoas, Campus Arapiraca, 2025.
