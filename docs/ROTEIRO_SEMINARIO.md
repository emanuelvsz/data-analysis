# Roteiro de Seminário — Estimativa de Preço de Automóveis Usados

**Duração:** 12–15 min (+ 5 min perguntas)  
**Slides:** `docs/apresentacao_seminario.pptx`

---

## Slide 1 — Capa (~30s)

> "Somos [nomes] do IFAL Campus Arapiraca. Apresentamos nosso projeto de Inteligência Computacional: estimativa de preço de automóveis usados com Random Forest."

---

## Slide 2 — Roteiro (~30s)

> "Cinco blocos: contexto, dados e EDA, pipeline, resultados, ética e conclusões."

---

## Slide 3 — Contexto e Motivação (~2 min)

> "O mercado de usados movimenta bilhões. Avaliação manual é lenta e subjetiva. Nossa solução: regressão supervisionada com 371 mil registros, R² de 0,83."

---

## Slide 4 — Base de Dados (~1 min 30s) · Aluno 1

> "Dataset Craigslist no Kaggle. 371.655 registros, 8 variáveis + feature derivada `car_age`. Download via kagglehub."

---

## Slides 5–6 — EDA (~2 min 30s)

> "Correlações coerentes: ano ↑ preço, km ↑ preço ↓. Distribuição assimétrica, mediana ~US$ 15.900."

---

## Slide 7 — Pipeline (~1 min 30s)

> "Quatro fases modulares: ingestão, pré-processamento, modelagem, avaliação."

---

## Slide 8 — Metodologia (~1 min 30s) · Aluno 2

> "Imputação, One-Hot, `car_age`, hold-out 80/20, StandardScaler sem data leakage."

---

## Slide 9 — Resultados (~2 min) · Alunos 3 e 4

> "MAE ~US$ 2.584, RMSE ~US$ 6.090, R² 0,83. Gráficos: predito vs. real e importância das features."

---

## Slides 10–12 — Ética, Conclusão, Obrigado (~2 min)

> "Ferramenta auxiliar, viés possível, transparência sobre erro. Próximos passos: XGBoost, API REST."

---

## Perguntas da banca

1. **Por que Random Forest?** — Relações não-lineares, robusto.
2. **Por que hold-out?** — Dataset grande, 74k amostras de teste.
3. **O que é data leakage?** — Scaler fit só no treino.
4. **Feature `car_age`?** — Depreciação temporal complementar ao ano.
5. **Limitações?** — Dados EUA, sem fotos/descrição.

---

## Checklist pré-apresentação

- [ ] `python main.py` — pipeline completo
- [ ] `pytest tests/ -v` — 5 testes passando
- [ ] `python scripts/generate_presentation.py` — slides atualizados
- [ ] Notebook EDA executado
- [ ] Repositório no GitHub publicado
