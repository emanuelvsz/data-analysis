# Guia de Apresentação — Projeto IFAL

Documento de apoio para o seminário. Use junto com o [README](../README.md) e os slides em `docs/apresentacao_seminario.pptx`.

**Repositório:** https://github.com/emanuelvsz/data-analysis

---

## 1. Como executar tudo (passo a passo)

```bash
git clone https://github.com/emanuelvsz/data-analysis.git
cd data-analysis
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m src.ingestion.load_data --download   # baixa dados do Kaggle
python main.py                     # pipeline completo (~1–3 min)
pytest tests/ -v                   # deve mostrar: 5 passed
python scripts/generate_presentation.py
jupyter notebook notebooks/01_eda_used_cars.ipynb
```

> **Atenção:** sempre com `(.venv)` ativo no terminal. Use o link com `token` que o Jupyter imprime ao iniciar.

### O que cada comando faz

| Comando | O que acontece |
|---------|----------------|
| `load_data --download` | Baixa Craigslist/Kaggle, normaliza colunas, salva `data/raw/used_cars.csv` |
| `python main.py` | Roda as 4 fases: ingestão → pré-processamento → treino → avaliação |
| `pytest tests/ -v` | Valida métricas, split, features e fallback de dados |
| `generate_presentation.py` | Gera `docs/apresentacao_seminario.pptx` |
| Notebook EDA | Estatísticas, correlações, outliers e gráficos exploratórios |

### Executar fases separadamente

```bash
python -m src.ingestion.load_data
python -m src.preprocessing.preprocess
python -m src.models.train_model
python -m src.evaluation.evaluate
```

---

## 2. Como o projeto funciona (explicar na apresentação)

```
[Dados Kaggle] → [Fase 1: Ingestão] → [Fase 2: Pré-processamento]
                                              ↓
[Fase 4: Avaliação] ← [Fase 3: Random Forest] ← dados escalonados
```

### Fase 1 — Ingestão (`src/ingestion/load_data.py`)
- Baixa dataset via `kagglehub` ou carrega CSV local
- Renomeia `manufacturer` → `brand`, `odometer` → `mileage`
- Filtra preços (US$ 500–200.000) e anos (1990–2024)
- Se não houver arquivo, gera dados simulados (não quebra o pipeline)

### Fase 2 — Pré-processamento (`src/preprocessing/preprocess.py`)
- Remove linhas sem preço
- Imputa nulos: **mediana** (numéricas) / **moda** (categóricas)
- Cria feature **`car_age = 2024 − year`** (`src/features/engineering.py`)
- One-Hot Encoding com `drop_first=True`
- Split **80/20** (`random_state=42`)
- **StandardScaler** ajustado só no treino (evita data leakage)
- Salva `data/processed/used_cars_processed.csv`

### Fase 3 — Modelagem (`src/models/train_model.py`)
- **RandomForestRegressor**: 100 árvores, `random_state=42`, `n_jobs=-1`
- Salva modelo em `models_saved/random_forest_car_model.pkl`

### Fase 4 — Avaliação (`src/evaluation/evaluate.py`)
- Calcula **MAE, MSE, RMSE, R²**
- Salva `metrics/results.json`
- Gera gráficos: predito vs. real + importância das features

---

## 3. Respostas por critério do PDF (IFAL)

### §2 — Estrutura do projeto
**Pergunta:** "O projeto está organizado?"
**Resposta:** Sim. Pastas `data/`, `notebooks/`, `src/` (ingestion, preprocessing, features, models, evaluation, utils), `tests/`, `metrics/`, `models_saved/`, `main.py`, `requirements.txt`, `.gitignore`.

### §3.1 — Python 3.10+
**Resposta:** Python 3.10+, ambiente virtual `venv`, dependências em `requirements.txt`.

### §3.3 — Git
**Resposta:** Repositório no GitHub com commits incrementais no padrão `feat:`, `docs:`, `chore:`.

### §3.4 — Documentação
**Resposta:** README com problema, execução, bibliotecas, resultados e referências ABNT.

### §4.1 — Definição do problema
**Pergunta:** "Qual o problema?"
**Resposta:** **Regressão supervisionada** — prever preço de veículos usados (USD) a partir de atributos técnicos e comerciais. Contexto: mercado automotivo usado, precificação automatizada.

### §4.2 — Coleta de dados
**Pergunta:** "De onde vêm os dados?"
**Resposta:**
- **Fonte:** Kaggle — Craigslist Cars & Trucks
- **Registros:** 371.655 após filtragem
- **Variáveis:** brand, year, mileage, price, fuel, transmission, condition, type (+ car_age derivada)
- **Tipos:** numéricas e categóricas documentadas no README

### §4.3 — EDA
**Pergunta:** "Fizeram análise exploratória?"
**Resposta:** Sim, notebook `notebooks/01_eda_used_cars.ipynb` com:
- Estatísticas descritivas
- Distribuições (matplotlib, seaborn, plotly)
- Matriz de correlação
- Análise de outliers (IQR + boxplots)
- Gráficos em `notebooks/figures/`

**Destaques para citar:**
- Preço mediano ~US$ 15.900
- Ano ↑ → preço ↑ | Quilometragem ↑ → preço ↓

### §4.4 — Pré-processamento
**Pergunta:** "Como trataram os dados?"
**Resposta:**
| Técnica | Implementação |
|---------|---------------|
| Valores ausentes | Mediana / moda |
| Codificação categórica | One-Hot (`drop_first=True`) |
| Normalização | StandardScaler |
| Split | Hold-out 80/20 |
| Balanceamento de classes | N/A — é regressão, não classificação |

### §4.5 — Engenharia de features
**Pergunta:** "Criaram novas features?"
**Resposta:** Sim. **`car_age = 2024 − year`** captura depreciação temporal. Seleção e justificativa de cada atributo em `src/features/engineering.py` e no README.

### §4.6 — Modelagem
**Pergunta:** "Qual algoritmo usaram e por quê?"
**Resposta:** **Random Forest Regressor** — captura relações não-lineares entre marca, ano, km e preço; robusto com muitas features após One-Hot; reprodutível com `random_state=42`.

### §4.7 — Validação
**Pergunta:** "Por que hold-out e não cross-validation?"
**Resposta:** Dataset com ~370 mil registros. Split 80/20 gera **74.331 amostras de teste** — amostra grande o suficiente. Hold-out é eficiente computacionalmente e reprodutível. Cross-validation seria melhoria futura.

### §4.8 — Métricas
**Pergunta:** "Quais métricas e o que significam?"

| Métrica | Valor | Significado |
|---------|-------|-------------|
| MAE | 2.584,73 | Erro médio de ~US$ 2.585 por carro |
| MSE | 37.093.115,63 | Penaliza erros grandes |
| RMSE | 6.090,41 | Desvio típico das predições |
| R² | 0,8313 | Modelo explica ~83% da variação de preço |

### §5 — Qualidade de código
**Resposta:** Código modular em `src/`, docstrings em todas as funções principais, type hints, sem scripts monolíticos (`main.py` só orquestra).

### §6 — Testes
**Pergunta:** "Têm testes?"
**Resposta:** 5 testes `pytest`:
1. Métricas perfeitas → MAE=0, R²=1
2. Dimensões corretas do split 80/20
3. Feature `car_age` criada corretamente
4. Features selecionadas incluem `car_age`
5. Fallback quando CSV não existe

### §7 — Persistência
**Resposta:** Modelo `.pkl` (joblib), métricas `.json`, dados processados `.csv`. Pipeline reexecutável com `random_state=42`.

### §8 — Visualização
**Resposta:**
- EDA: histogramas, heatmap, boxplots, scatter plots
- Avaliação: `predicted_vs_actual.png`, `feature_importance.png`
- Tabelas no README e `metrics/results.json`

### §13 — Ética
**Pergunta:** "Quais considerações éticas?"
**Resposta:**
- Dados públicos, sem identificação pessoal
- Viés: listings incompletos, preços atípicos
- Transparência: informar margem de erro (~US$ 2.585)
- Uso responsável: ferramenta auxiliar, não substitui avaliador humano

### §10 — Entregáveis
| Entregável | Onde |
|------------|------|
| Código + README | GitHub |
| Dataset / link | Kaggle + script download |
| Modelo (opcional) | `models_saved/` |
| Apresentação | `docs/apresentacao_seminario.pptx` |

---

## 4. Perguntas difíceis da banca (prepare-se)

**"O que é data leakage?"**
> Ajustar o StandardScaler com treino + teste juntos. Nós ajustamos (`fit`) só no treino e aplicamos (`transform`) no teste.

**"Por que não Regressão Linear?"**
> Relações não-lineares (marca × ano × condição). Random Forest captura isso sem engenharia manual pesada.

**"Por que RMSE > MAE?"**
> RMSE penaliza erros grandes. Indica que alguns veículos atípicos (luxo, outliers) têm predição pior.

**"Limitações do projeto?"**
> Dados só dos EUA (Craigslist); sem usar descrição textual ou fotos; sem deploy/API ainda.

**"O que melhorariam?"**
> XGBoost, cross-validation, API REST, dashboard.

---

## 5. Roteiro rápido de fala (12–15 min)

| Tempo | Tópico | O que dizer |
|-------|--------|-------------|
| 0–1 min | Capa + equipe | Nome, disciplina, professor |
| 1–3 min | Problema | Regressão, mercado usado, 371k registros |
| 3–5 min | EDA | Correlações, distribuição, outliers |
| 5–7 min | Pipeline | 4 fases, car_age, hold-out, scaler |
| 7–10 min | Resultados | MAE, R², gráficos predito vs real |
| 10–12 min | Ética + conclusão | Viés, limitações, entregáveis |
| 12–15 min | Perguntas | Usar seção 4 acima |

---

## 6. Checklist antes de apresentar

- [ ] Clonar repo e rodar `python main.py` na máquina de apresentação
- [ ] Confirmar `pytest tests/ -v` → 5 passed
- [ ] Abrir slides `docs/apresentacao_seminario.pptx`
- [ ] Ter notebook EDA executado (gráficos prontos)
- [ ] Saber explicar cada fase do pipeline
- [ ] Decorar MAE (~2.585) e R² (0,83)

---

## 7. Arquivos importantes para mostrar ao professor

| Arquivo | Por quê mostrar |
|---------|-----------------|
| `main.py` | Orquestra o pipeline |
| `src/features/engineering.py` | Feature derivada + justificativas |
| `metrics/results.json` | Métricas persistidas |
| `metrics/figures/` | Gráficos de avaliação |
| `tests/test_pipeline.py` | Garantia de qualidade |
| `notebooks/01_eda_used_cars.ipynb` | EDA completa |
