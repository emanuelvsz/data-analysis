"""Gera a apresentação do projeto em formato PPTX."""

from pathlib import Path

from pptx import Presentation
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "docs" / "apresentacao.pptx"


def add_title_slide(prs: Presentation, title: str, subtitle: str) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    slide.shapes.title.text = title
    slide.placeholders[1].text = subtitle


def add_bullet_slide(prs: Presentation, title: str, bullets: list[str]) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = title
    body = slide.placeholders[1].text_frame
    body.clear()
    for i, bullet in enumerate(bullets):
        p = body.paragraphs[0] if i == 0 else body.add_paragraph()
        p.text = bullet
        p.level = 0
        p.font.size = Pt(18)


def main() -> None:
    prs = Presentation()

    add_title_slide(
        prs,
        "Estimativa de Preço de Automóveis Usados",
        "Inteligência Computacional — IFAL Campus Arapiraca\nBacharelado em Sistemas de Informação",
    )

    add_bullet_slide(prs, "O Problema", [
        "Regressão: prever preço de mercado de veículos usados",
        "Base: Craigslist Cars & Trucks (Kaggle) — ~371 mil registros",
        "Atributos: marca, ano, quilometragem, combustível, transmissão, condição, tipo",
        "Aplicação: precificação automatizada e análise de mercado automotivo",
    ])

    add_bullet_slide(prs, "Arquitetura do Pipeline", [
        "Fase 1 — Ingestão: download Kaggle + normalização de colunas",
        "Fase 2 — Pré-processamento: imputação, One-Hot, split 80/20, StandardScaler",
        "Fase 3 — Modelagem: RandomForestRegressor (100 árvores, random_state=42)",
        "Fase 4 — Avaliação: MAE, MSE, RMSE, R² + testes pytest",
    ])

    add_bullet_slide(prs, "Análise Exploratória (EDA)", [
        "371.655 registros após filtragem de preços e anos inválidos",
        "Preço mediano ~US$ 15.900; distribuição assimétrica à direita",
        "Correlação positiva: ano ↔ preço | negativa: quilometragem ↔ preço",
        "Outliers em mileage e price — filtrados na ingestão (US$ 500–200.000)",
        "Notebook completo: notebooks/01_eda_used_cars.ipynb",
    ])

    add_bullet_slide(prs, "Metodologia", [
        "Hold-out 80/20 (297.324 treino / 74.331 teste)",
        "Justificativa: dataset grande (~370k) — split simples é eficiente e reprodutível",
        "StandardScaler ajustado apenas no treino (evita data leakage)",
        "One-Hot Encoding com drop_first=True (evita multicolinearidade)",
        "random_state=42 em todo o pipeline para reprodutibilidade",
    ])

    add_bullet_slide(prs, "Resultados", [
        "MAE  = 2.583,86  → erro médio de ~US$ 2.584 por veículo",
        "RMSE = 6.090,41  → penaliza erros grandes (luxo/outliers)",
        "R²   = 0,8313    → modelo explica ~83% da variação de preço",
        "Modelo salvo: models_saved/random_forest_car_model.pkl",
        "Métricas: metrics/results.json",
    ])

    add_bullet_slide(prs, "Tecnologias", [
        "Python 3.10+, pandas, numpy, scikit-learn",
        "Visualização: matplotlib, seaborn, plotly",
        "Persistência: joblib | Testes: pytest",
        "Download de dados: kagglehub",
        "Estrutura modular: src/ingestion, preprocessing, models, evaluation",
    ])

    add_bullet_slide(prs, "Considerações Éticas", [
        "Dados públicos do Craigslist — sem identificação pessoal direta",
        "Viés possível: listings incompletos, preços inflacionados/deflacionados",
        "Modelo auxilia estimativa — não substitui avaliação profissional",
        "Uso responsável: transparência sobre limitações e margem de erro",
    ])

    add_bullet_slide(prs, "Conclusão e Próximos Passos", [
        "Pipeline funcional de ponta a ponta com boas métricas (R² = 0,83)",
        "Próximos passos: XGBoost, cross-validation, API REST",
        "Repositório: GitHub (código + README + notebook EDA)",
        "Obrigado!",
    ])

    OUTPUT.parent.mkdir(exist_ok=True)
    prs.save(OUTPUT)
    print(f"Apresentação salva em: {OUTPUT}")


if __name__ == "__main__":
    main()
