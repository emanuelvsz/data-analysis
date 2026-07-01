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

### Engenharia de Features (§4.5)

| Feature | Origem | Justificativa |
|---------|--------|---------------|
| `brand` | Original | Marca influencia valor de revenda e percepção de qualidade |
| `year` | Original | Reflete geração do modelo e avanço tecnológico |
| `mileage` | Original | Indica desgaste e uso acumulado |
| `car_age` | **Derivada** (`2024 − year`) | Captura depreciação temporal |
| `fuel` | Original | Afeta custo de manutenção e demanda regional |
| `transmission` | Original | Perfil de compradores (automática vs. manual) |
| `condition` | Original | Estado declarado impacta preço pedido |
| `type` | Original | Segmento de carroceria define faixa de preço |

Implementação: `src/features/engineering.py`

## 🛠️ Tecnologias e Bibliotecas Utilizadas

- **Linguagem:** Python 3.10+
- **Ambiente Virtual:** `venv`
- **Manipulação e EDA:** `pandas`, `numpy`, `matplotlib`, `seaborn`, `plotly`
- **Machine Learning:** `scikit-learn`
- **Persistência & Testes:** `joblib`, `pytest`
- **Download de dados:** `kagglehub`

## 🔄 Como o Projeto Funciona

O pipeline é executado pelo `main.py` em **4 fases modulares**:

```
Kaggle/CSV  →  [1] Ingestão  →  [2] Pré-processamento  →  [3] Modelagem  →  [4] Avaliação
                  load_data        preprocess + features      train_model       evaluate + plots
```

| Fase | Módulo | O que faz |
|------|--------|-----------|
| **1** | `src/ingestion/` | Download Kaggle, normalização, filtro de preços/anos |
| **2** | `src/preprocessing/` + `src/features/` | Imputação, `car_age`, One-Hot, split 80/20, StandardScaler |
| **3** | `src/models/` | RandomForestRegressor (100 árvores) → salva `.pkl` |
| **4** | `src/evaluation/` | MAE, MSE, RMSE, R² + gráficos predito vs. real e importância |

**Algoritmo:** `RandomForestRegressor` (`n_estimators=100`, `random_state=42`)  
**Validação:** Hold-out 80/20 — 297.324 treino / 74.331 teste  
**Reprodutibilidade:** `random_state=42` em split e modelo

> Guia completo para apresentação: [`docs/GUIA_APRESENTACAO.md`](docs/GUIA_APRESENTACAO.md)

## ⚙️ Como Executar o Projeto

> **Importante:** todos os comandos abaixo devem ser executados **com o ambiente virtual ativo** (`(.venv)` no prompt). Sem isso, o Linux usa o `python3` do sistema e os pacotes não serão encontrados.

1. **Clonar o Repositório e Entrar na Pasta:**

   ```bash
   git clone https://github.com/emanuelvsz/data-analysis.git
   cd data-analysis
   ```

2. **Criar e Ativar o Ambiente Virtual:**

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate        # Linux/Mac — prompt deve mostrar (.venv)
   .venv\Scripts\activate           # Windows
   ```

3. **Instalar Dependências:**

   ```bash
   pip install -r requirements.txt
   ```

   Isso instala todas as bibliotecas necessárias, incluindo `jupyter`, `python-pptx` e `kagglehub`.

4. **Baixar o Dataset do Kaggle** *(pule se `data/raw/used_cars.csv` já existir)*:

   ```bash
   python -m src.ingestion.load_data --download
   ```

5. **Executar o Pipeline Completo** *(~1–3 min com dataset completo)*:

   ```bash
   python main.py
   ```

6. **Análise Exploratória (Notebook):**

   ```bash
   jupyter notebook notebooks/01_eda_used_cars.ipynb
   ```

   No navegador: **Cell → Run All**. Figuras são salvas em `notebooks/figures/`.

7. **Rodar os Testes:**

   ```bash
   pytest tests/ -v
   ```

   Resultado esperado: `5 passed`.

8. **Gerar Apresentação:**

   ```bash
   python scripts/generate_presentation.py
   ```

   Arquivos gerados:
   - `docs/apresentacao_seminario.pptx` — slides para o seminário
   - `docs/GUIA_APRESENTACAO.md` — guia completo: execução, explicação e respostas ao Arquivo de Requisitos
   - `docs/ROTEIRO_SEMINARIO.md` — roteiro de fala resumido

### Atalho — executar tudo em sequência

```bash
cd data-analysis
source .venv/bin/activate
pip install -r requirements.txt
python -m src.ingestion.load_data --download   # opcional se CSV já existir
python main.py
pytest tests/ -v
python scripts/generate_presentation.py
jupyter notebook notebooks/01_eda_used_cars.ipynb
```

## 📈 Resultados Obtidos

Métricas no conjunto de teste (74.331 amostras, hold-out 20%):

| Métrica | Valor | Interpretação |
|---------|-------|---------------|
| **MAE** | 2.584,73 | Erro médio de ~US$ 2.585 por veículo |
| **MSE** | 37.093.115,63 | Penaliza erros grandes ao quadrado |
| **RMSE** | 6.090,41 | Desvio típico das predições em USD |
| **R²** | 0,8313 | O modelo explica ~83% da variação de preço |

**Split:** 297.324 treino / 74.331 teste (80/20, `random_state=42`)

**Justificativa do hold-out:** Com ~370 mil registros, a divisão simples 80/20 oferece amostras suficientes para treino e teste, mantendo reprodutibilidade e eficiência computacional. Cross-validation pode ser adicionada como melhoria futura.

Artefatos gerados:
- Modelo: `models_saved/random_forest_car_model.pkl`
- Métricas: `metrics/results.json`
- Dados processados: `data/processed/used_cars_processed.csv`
- Gráficos de avaliação: `metrics/figures/predicted_vs_actual.png`, `metrics/figures/feature_importance.png`
- EDA: `notebooks/01_eda_used_cars.ipynb`
- Apresentação: `docs/apresentacao_seminario.pptx`
- Guia de apresentação: `docs/GUIA_APRESENTACAO.md`
- Roteiro do seminário: `docs/ROTEIRO_SEMINARIO.md`

## ✅ Conformidade com o Arquivo de Requisitos

| Seção PDF | Critério | Atendido? | Onde ver |
|-----------|----------|-----------|----------|
| §2 | Estrutura de pastas | ✅ | Árvore abaixo |
| §3 | Python, venv, Git, README | ✅ | Este arquivo + GitHub |
| §4.1 | Problema de regressão | ✅ | Seção "O Problema" |
| §4.2 | Fonte, registros, variáveis | ✅ | Tabelas acima |
| §4.3 | EDA | ✅ | `notebooks/01_eda_used_cars.ipynb` |
| §4.4 | Pré-processamento | ✅ | `src/preprocessing/preprocess.py` |
| §4.5 | Engenharia de features | ✅ | `src/features/engineering.py` |
| §4.6 | Random Forest Regressor | ✅ | `src/models/train_model.py` |
| §4.7 | Hold-out justificado | ✅ | Seção "Resultados" |
| §4.8 | MAE, MSE, RMSE, R² | ✅ | `metrics/results.json` |
| §5 | Código modular + docstrings | ✅ | `src/` |
| §6 | Testes pytest (5) | ✅ | `tests/test_pipeline.py` |
| §7 | Modelo + métricas persistidos | ✅ | `models_saved/`, `metrics/` |
| §8 | Gráficos + interpretação | ✅ | `metrics/figures/`, README |
| §10 | README, dataset, PPTX | ✅ | Repositório + `docs/` |
| §11 | Referências ABNT | ✅ | Final deste arquivo |
| §13 | Considerações éticas | ✅ | Seção dedicada |

## 🚀 Repositório

https://github.com/emanuelvsz/data-analysis

## 📁 Estrutura do Projeto

```
data-analysis/
├── data/raw/              # Dados brutos (used_cars.csv)
├── notebooks/             # EDA e figuras
├── src/
│   ├── ingestion/         # Fase 1: Carregamento + download Kaggle
│   ├── preprocessing/     # Fase 2: Limpeza, encoding, scaling
│   ├── features/          # Engenharia de features (car_age)
│   ├── models/            # Fase 3: Treinamento Random Forest
│   ├── evaluation/        # Fase 4: Métricas de regressão
│   └── utils/             # Configurações e utilitários de I/O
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
| 1 | Levid Lima | Ingestão de Dados |
| 2 | Carlos Eduardo | Pré-processamento |
| 3 | Emanuel Vilela | Modelagem |
| 4 | Alice Julia | Avaliação e Testes |

## ⚖️ Considerações Éticas

- Os dados são listings públicos do Craigslist, sem identificação pessoal direta.
- Listings incompletos ou preços atípicos podem introduzir viés no modelo.
- A estimativa é auxiliar e não substitui avaliação profissional de veículos.
- Recomenda-se transparência sobre a margem de erro (~US$ 2.584 em média) ao usar o sistema.

## 📚 Referências

REESE, Austin. **Craigslist Cars and Trucks Dataset**. Kaggle, 2019. Disponível em: https://www.kaggle.com/datasets/austinreese/craigslist-carstrucks-data. Acesso em: 21 jun. 2025.

PEDREGOSA, Fabian et al. **Scikit-learn: Machine Learning in Python**. *Journal of Machine Learning Research*, v. 12, p. 2825-2830, 2011.

McKINNEY, Wes. **Data Structures for Statistical Computing in Python**. *Proceedings of the 9th Python in Science Conference*, p. 56-61, 2010.

HUNTER, John D. **Matplotlib: A 2D Graphics Environment**. *Computing in Science & Engineering*, v. 9, n. 3, p. 90-95, 2007.

SANTOS, Edvonaldo Horácio dos. **Projeto de Inteligência Computacional — Critérios e Requisitos**. Instituto Federal de Alagoas, Campus Arapiraca, 2025.
