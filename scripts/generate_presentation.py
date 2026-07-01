"""Gera apresentação visual do projeto para seminário acadêmico."""

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "docs" / "apresentacao_seminario.pptx"
FIGURES = ROOT / "notebooks" / "figures"
METRICS_FIGURES = ROOT / "metrics" / "figures"

# Paleta visual
NAVY = RGBColor(15, 32, 65)
TEAL = RGBColor(0, 180, 216)
ORANGE = RGBColor(255, 107, 53)
WHITE = RGBColor(255, 255, 255)
LIGHT_GRAY = RGBColor(245, 247, 250)
DARK_TEXT = RGBColor(30, 41, 59)
MUTED = RGBColor(100, 116, 139)

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)


def _blank_slide(prs: Presentation):
    return prs.slides.add_slide(prs.slide_layouts[6])


def _add_rect(slide, left, top, width, height, fill_color):
    shape = slide.shapes.add_shape(1, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    shape.line.fill.background()
    return shape


def _set_text(text_frame, text: str, size: int, bold: bool = False,
              color: RGBColor = DARK_TEXT, align=PP_ALIGN.LEFT):
    text_frame.clear()
    p = text_frame.paragraphs[0]
    p.text = text
    p.font.size = Pt(size)
    p.font.bold = bold
    p.font.color.rgb = color
    p.alignment = align


def _add_footer_bar(slide, label: str = "Estimativa de Preço de Automóveis Usados") -> None:
    _add_rect(slide, Inches(0), SLIDE_H - Inches(0.35), SLIDE_W, Inches(0.35), NAVY)
    box = slide.shapes.add_textbox(Inches(0.4), SLIDE_H - Inches(0.32), Inches(8), Inches(0.3))
    tf = box.text_frame
    _set_text(tf, label, 10, color=WHITE)


def _add_section_header(slide, title: str, subtitle: str = "") -> None:
    _add_rect(slide, Inches(0), Inches(0), Inches(0.18), SLIDE_H, TEAL)
    _add_rect(slide, Inches(0), Inches(0), SLIDE_W, Inches(1.15), NAVY)

    title_box = slide.shapes.add_textbox(Inches(0.55), Inches(0.22), Inches(11), Inches(0.7))
    _set_text(title_box.text_frame, title, 32, bold=True, color=WHITE)

    if subtitle:
        sub_box = slide.shapes.add_textbox(Inches(0.55), Inches(0.78), Inches(11), Inches(0.35))
        _set_text(sub_box.text_frame, subtitle, 14, color=TEAL)


def add_title_slide(prs: Presentation) -> None:
    slide = _blank_slide(prs)
    _add_rect(slide, Inches(0), Inches(0), SLIDE_W, SLIDE_H, NAVY)
    _add_rect(slide, Inches(0), Inches(4.6), SLIDE_W, Inches(0.08), TEAL)
    _add_rect(slide, Inches(0), Inches(0), Inches(0.25), SLIDE_H, ORANGE)

    icon = slide.shapes.add_textbox(Inches(0.7), Inches(1.2), Inches(1), Inches(0.8))
    _set_text(icon.text_frame, "🚗", 44, color=WHITE)

    title = slide.shapes.add_textbox(Inches(0.7), Inches(2.0), Inches(11.5), Inches(1.2))
    _set_text(title.text_frame, "Estimativa de Preço de\nAutomóveis Usados", 40, bold=True, color=WHITE)

    sub = slide.shapes.add_textbox(Inches(0.7), Inches(3.5), Inches(11), Inches(0.8))
    _set_text(sub.text_frame,
              "Inteligência Computacional · Regressão com Random Forest",
              20, color=TEAL)

    info = slide.shapes.add_textbox(Inches(0.7), Inches(5.0), Inches(11), Inches(1.2))
    tf = info.text_frame
    tf.clear()
    for line in [
        "Instituto Federal de Alagoas — Campus Arapiraca",
        "Bacharelado em Sistemas de Informação",
        "Prof. Edvonaldo Horácio dos Santos",
    ]:
        p = tf.paragraphs[0] if line == tf.paragraphs[0].text or not tf.paragraphs[0].text else tf.add_paragraph()
        if tf.paragraphs[0].text == "" and line != "Instituto Federal de Alagoas — Campus Arapiraca":
            p = tf.add_paragraph()
        elif not tf.paragraphs[0].text:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph() if line != "Instituto Federal de Alagoas — Campus Arapiraca" else tf.paragraphs[0]
        p.text = line
        p.font.size = Pt(14)
        p.font.color.rgb = RGBColor(200, 210, 220)


def add_agenda_slide(prs: Presentation) -> None:
    slide = _blank_slide(prs)
    _add_section_header(slide, "Roteiro da Apresentação")
    _add_footer_bar(slide)

    items = [
        ("01", "Contexto e problema de regressão"),
        ("02", "Base de dados e Análise Exploratória"),
        ("03", "Pipeline de Machine Learning"),
        ("04", "Modelagem e Resultados"),
        ("05", "Ética, Conclusões e Próximos Passos"),
    ]

    for i, (num, text) in enumerate(items):
        top = Inches(1.55 + i * 1.05)
        _add_rect(slide, Inches(0.55), top, Inches(0.65), Inches(0.65), TEAL if i % 2 == 0 else ORANGE)
        num_box = slide.shapes.add_textbox(Inches(0.55), top + Inches(0.1), Inches(0.65), Inches(0.5))
        _set_text(num_box.text_frame, num, 18, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

        txt_box = slide.shapes.add_textbox(Inches(1.4), top + Inches(0.12), Inches(10), Inches(0.5))
        _set_text(txt_box.text_frame, text, 22, color=DARK_TEXT)


def _add_icon_card(slide, x, y, width, height, icon: str, title: str,
                   body: str, accent: RGBColor) -> None:
    """Card estilizado com faixa colorida, ícone e texto."""
    _add_rect(slide, Inches(x), Inches(y), Inches(width), Inches(height), LIGHT_GRAY)
    _add_rect(slide, Inches(x), Inches(y), Inches(width), Inches(0.12), accent)

    icon_box = slide.shapes.add_textbox(Inches(x + 0.2), Inches(y + 0.22), Inches(0.6), Inches(0.5))
    _set_text(icon_box.text_frame, icon, 22, color=accent)

    title_box = slide.shapes.add_textbox(Inches(x + 0.65), Inches(y + 0.2), Inches(width - 0.8), Inches(0.4))
    _set_text(title_box.text_frame, title, 15, bold=True, color=NAVY)

    body_box = slide.shapes.add_textbox(Inches(x + 0.2), Inches(y + 0.65), Inches(width - 0.35), Inches(height - 0.75))
    tf = body_box.text_frame
    tf.word_wrap = True
    _set_text(tf, body, 12, color=DARK_TEXT)


def _add_stat_highlight(slide, x, y, value: str, label: str, accent: RGBColor,
                        width: float = 1.38) -> None:
    """Bloco de destaque numérico."""
    _add_rect(slide, Inches(x), Inches(y), Inches(width), Inches(1.15), accent)
    val_box = slide.shapes.add_textbox(
        Inches(x + 0.08), Inches(y + 0.12), Inches(width - 0.16), Inches(0.55))
    _set_text(val_box.text_frame, value, 20, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    lbl_box = slide.shapes.add_textbox(
        Inches(x + 0.05), Inches(y + 0.65), Inches(width - 0.1), Inches(0.45))
    _set_text(lbl_box.text_frame, label, 9, color=WHITE, align=PP_ALIGN.CENTER)


def add_context_motivation_slide(prs: Presentation) -> None:
    """Slide rico de contexto: cenário de mercado, problema, abordagem e destaques."""
    slide = _blank_slide(prs)
    _add_section_header(
        slide,
        "Contexto e Motivação",
        "Mercado automotivo usado · Precificação inteligente · Regressão supervisionada",
    )
    _add_footer_bar(slide)

    # Faixa introdutória
    _add_rect(slide, Inches(0.55), Inches(1.35), Inches(12.2), Inches(0.95), RGBColor(230, 240, 248))
    intro = slide.shapes.add_textbox(Inches(0.75), Inches(1.48), Inches(11.8), Inches(0.8))
    tf = intro.text_frame
    tf.word_wrap = True
    _set_text(
        tf,
        "O mercado de veículos usados nos EUA movimenta bilhões de dólares anualmente. "
        "Compradores, revendas e plataformas digitais dependem de estimativas precisas de preço — "
        "mas a avaliação manual é lenta, subjetiva e difícil de escalar.",
        13,
        color=NAVY,
    )

    # Três cards: Cenário | Desafio | Solução
    cards = [
        ("🌐", "Cenário", "Milhares de anúncios diários no Craigslist com preços, "
         "quilometragem e atributos heterogêneos. Dados públicos e volumosos.", TEAL),
        ("⚠️", "Desafio", "Como estimar o valor justo de mercado de forma automática, "
         "reprodutível e baseada em evidências estatísticas?", ORANGE),
        ("🎯", "Solução", "Modelo de regressão que aprende padrões históricos e "
         "prevê preço (USD) a partir das características do veículo.", NAVY),
    ]
    for i, (icon, title, body, color) in enumerate(cards):
        _add_icon_card(slide, 0.55 + i * 4.05, 2.45, 3.85, 1.75, icon, title, body, color)

    # Coluna esquerda — definição formal do problema
    _add_rect(slide, Inches(0.55), Inches(4.4), Inches(7.5), Inches(2.35), LIGHT_GRAY)
    _add_rect(slide, Inches(0.55), Inches(4.4), Inches(7.5), Inches(0.42), NAVY)
    prob_title = slide.shapes.add_textbox(Inches(0.75), Inches(4.47), Inches(7), Inches(0.35))
    _set_text(prob_title.text_frame, "Definição do Problema", 14, bold=True, color=WHITE)

    prob_body = slide.shapes.add_textbox(Inches(0.75), Inches(4.95), Inches(7.1), Inches(1.65))
    tf = prob_body.text_frame
    tf.word_wrap = True
    tf.clear()
    lines = [
        ("Tipo: ", "Regressão supervisionada — variável alvo contínua (price em USD)"),
        ("Entrada: ", "Marca, ano, quilometragem, combustível, transmissão, condição e tipo"),
        ("Saída: ", "Preço estimado de mercado para um veículo usado"),
        ("Critério: ", "Minimizar erro entre preço real e predito (MAE, RMSE, R²)"),
    ]
    for i, (label, text) in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        run_label = p.add_run()
        run_label.text = label
        run_label.font.bold = True
        run_label.font.size = Pt(12)
        run_label.font.color.rgb = NAVY
        run_text = p.add_run()
        run_text.text = text
        run_text.font.size = Pt(12)
        run_text.font.color.rgb = DARK_TEXT
        p.space_after = Pt(6)

    # Coluna direita — estatísticas de mercado
    _add_rect(slide, Inches(8.25), Inches(4.4), Inches(4.5), Inches(2.35), RGBColor(250, 252, 255))
    mkt_title = slide.shapes.add_textbox(Inches(8.45), Inches(4.52), Inches(4.1), Inches(0.35))
    _set_text(mkt_title.text_frame, "Números do Projeto", 14, bold=True, color=NAVY)

    stats = [
        ("371 mil", "registros analisados", TEAL),
        ("US$ 15,9 mil", "preço mediano", ORANGE),
        ("83%", "variância explicada (R²)", NAVY),
    ]
    for i, (val, lbl, color) in enumerate(stats):
        _add_stat_highlight(slide, 8.45 + i * 1.48, 5.05, val, lbl, color)

    # Faixa inferior — abordagem técnica
    _add_rect(slide, Inches(0.55), Inches(6.78), Inches(12.2), Inches(0.32), NAVY)
    approach = slide.shapes.add_textbox(Inches(0.75), Inches(6.83), Inches(11.8), Inches(0.25))
    _set_text(
        approach.text_frame,
        "Abordagem: pipeline modular em Python · Random Forest · Engenharia de Software · IFAL",
        11,
        bold=True,
        color=TEAL,
        align=PP_ALIGN.CENTER,
    )


def add_bullet_content_slide(
    prs: Presentation, title: str, bullets: list[str], subtitle: str = "",
) -> None:
    slide = _blank_slide(prs)
    _add_section_header(slide, title, subtitle)
    _add_footer_bar(slide)

    body = slide.shapes.add_textbox(Inches(0.7), Inches(1.45), Inches(11.8), Inches(5.5))
    tf = body.text_frame
    tf.word_wrap = True
    tf.clear()

    for i, bullet in enumerate(bullets):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = bullet
        p.level = 0
        p.font.size = Pt(20)
        p.font.color.rgb = DARK_TEXT
        p.space_after = Pt(14)
        p.bullet = True


def add_two_column_slide(
    prs: Presentation, title: str,
    left_title: str, left_items: list[str],
    right_title: str, right_items: list[str],
) -> None:
    slide = _blank_slide(prs)
    _add_section_header(slide, title)
    _add_footer_bar(slide)

    for col, col_title, items, x in [
        (0, left_title, left_items, 0.55),
        (1, right_title, right_items, 6.85),
    ]:
        _add_rect(slide, Inches(x), Inches(1.4), Inches(5.9), Inches(5.6), LIGHT_GRAY)
        hdr = slide.shapes.add_textbox(Inches(x + 0.25), Inches(1.55), Inches(5.4), Inches(0.45))
        _set_text(hdr.text_frame, col_title, 18, bold=True, color=NAVY)

        body = slide.shapes.add_textbox(Inches(x + 0.25), Inches(2.05), Inches(5.4), Inches(4.7))
        tf = body.text_frame
        tf.word_wrap = True
        tf.clear()
        for i, item in enumerate(items):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.text = item
            p.font.size = Pt(16)
            p.font.color.rgb = DARK_TEXT
            p.space_after = Pt(10)
            p.bullet = True


def add_metrics_slide(prs: Presentation) -> None:
    slide = _blank_slide(prs)
    _add_section_header(slide, "Resultados do Modelo", "Conjunto de teste — 74.331 veículos (hold-out 20%)")
    _add_footer_bar(slide)

    metrics = [
        ("MAE", "2.584", "USD", "Erro médio por veículo"),
        ("RMSE", "6.090", "USD", "Penaliza erros grandes"),
        ("R²", "0,83", "", "Variância explicada"),
    ]

    for i, (label, value, unit, desc) in enumerate(metrics):
        x = Inches(0.55 + i * 4.2)
        _add_rect(slide, x, Inches(1.7), Inches(3.8), Inches(3.2), LIGHT_GRAY if i != 1 else NAVY)

        lbl = slide.shapes.add_textbox(x + Inches(0.3), Inches(1.95), Inches(3.2), Inches(0.4))
        _set_text(lbl.text_frame, label, 16, bold=True,
                  color=MUTED if i != 1 else TEAL)

        val = slide.shapes.add_textbox(x + Inches(0.3), Inches(2.45), Inches(3.2), Inches(1.0))
        _set_text(val.text_frame, value, 48, bold=True,
                  color=NAVY if i != 1 else WHITE)

        if unit:
            unit_box = slide.shapes.add_textbox(x + Inches(0.3), Inches(3.35), Inches(3.2), Inches(0.35))
            _set_text(unit_box.text_frame, unit, 14, color=MUTED if i != 1 else TEAL)

        dsc = slide.shapes.add_textbox(x + Inches(0.3), Inches(3.85), Inches(3.2), Inches(0.8))
        _set_text(dsc.text_frame, desc, 13, color=MUTED if i != 1 else RGBColor(200, 210, 220))

    note = slide.shapes.add_textbox(Inches(0.55), Inches(5.2), Inches(12), Inches(0.8))
    _set_text(note.text_frame,
              "RandomForestRegressor · 297.324 amostras de treino · random_state=42",
              14, color=MUTED)


def add_image_slide(prs: Presentation, title: str, image_path: Path, caption: str) -> None:
    slide = _blank_slide(prs)
    _add_section_header(slide, title)
    _add_footer_bar(slide)

    if image_path.is_file():
        slide.shapes.add_picture(str(image_path), Inches(0.7), Inches(1.45), width=Inches(11.5))

    cap = slide.shapes.add_textbox(Inches(0.7), Inches(6.85), Inches(11.5), Inches(0.4))
    _set_text(cap.text_frame, caption, 12, color=MUTED, align=PP_ALIGN.CENTER)


def add_pipeline_slide(prs: Presentation) -> None:
    slide = _blank_slide(prs)
    _add_section_header(slide, "Arquitetura do Pipeline", "4 fases modulares — src/")
    _add_footer_bar(slide)

    phases = [
        ("1", "Ingestão", "Download Kaggle\nNormalização CSV\nFallback simulado", TEAL),
        ("2", "Pré-process.", "Imputação nulos\nOne-Hot Encoding\nSplit + Scaler", ORANGE),
        ("3", "Modelagem", "Random Forest\n100 árvores\njoblib .pkl", TEAL),
        ("4", "Avaliação", "MAE · MSE · RMSE · R²\nJSON + pytest\nSumário terminal", ORANGE),
    ]

    for i, (num, name, desc, color) in enumerate(phases):
        x = Inches(0.45 + i * 3.15)
        _add_rect(slide, x, Inches(2.0), Inches(2.85), Inches(3.8), LIGHT_GRAY)
        _add_rect(slide, x, Inches(2.0), Inches(2.85), Inches(0.55), color)

        n_box = slide.shapes.add_textbox(x, Inches(2.08), Inches(2.85), Inches(0.4))
        _set_text(n_box.text_frame, f"Fase {num}", 14, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

        t_box = slide.shapes.add_textbox(x + Inches(0.15), Inches(2.75), Inches(2.55), Inches(0.5))
        _set_text(t_box.text_frame, name, 18, bold=True, color=NAVY, align=PP_ALIGN.CENTER)

        d_box = slide.shapes.add_textbox(x + Inches(0.15), Inches(3.35), Inches(2.55), Inches(2.2))
        tf = d_box.text_frame
        tf.word_wrap = True
        _set_text(tf, desc, 14, color=DARK_TEXT, align=PP_ALIGN.CENTER)

        if i < 3:
            arrow = slide.shapes.add_textbox(x + Inches(2.85), Inches(3.6), Inches(0.35), Inches(0.4))
            _set_text(arrow.text_frame, "→", 24, bold=True, color=TEAL)


def add_closing_slide(prs: Presentation) -> None:
    slide = _blank_slide(prs)
    _add_rect(slide, Inches(0), Inches(0), SLIDE_W, SLIDE_H, NAVY)
    _add_rect(slide, Inches(0), Inches(3.5), SLIDE_W, Inches(0.06), TEAL)

    title = slide.shapes.add_textbox(Inches(0.7), Inches(2.0), Inches(11.5), Inches(1.0))
    _set_text(title.text_frame, "Obrigado!", 44, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

    sub = slide.shapes.add_textbox(Inches(0.7), Inches(3.8), Inches(11.5), Inches(1.5))
    tf = sub.text_frame
    tf.clear()
    for line in ["Perguntas?", "", "Repositório · README · Notebook EDA · Pipeline reprodutível"]:
        p = tf.paragraphs[0] if not tf.paragraphs[0].text else tf.add_paragraph()
        p.text = line
        p.font.size = Pt(18)
        p.font.color.rgb = TEAL if line == "Perguntas?" else RGBColor(200, 210, 220)
        p.alignment = PP_ALIGN.CENTER


def main() -> None:
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H

    add_title_slide(prs)
    add_agenda_slide(prs)

    add_context_motivation_slide(prs)

    add_two_column_slide(
        prs, "Base de Dados",
        "Fonte & Volume", [
            "Kaggle: Craigslist Cars & Trucks",
            "371.655 registros após filtragem",
            "Download automatizado (kagglehub)",
            "Preços: US$ 500 – 200.000",
            "Anos: 1990 – 2024",
        ],
        "Variáveis", [
            "brand — marca do fabricante",
            "year — ano de fabricação",
            "mileage — quilometragem",
            "fuel, transmission, condition, type",
            "price — variável alvo (USD)",
        ],
    )

    add_image_slide(
        prs, "Análise Exploratória",
        FIGURES / "correlation_heatmap.png",
        "Correlação: ano ↑ preço ↑ · quilometragem ↑ preço ↓ — coerente com depreciação",
    )

    add_image_slide(
        prs, "Distribuição de Preços",
        FIGURES / "numeric_distributions.png",
        "Distribuição assimétrica à direita — mediana ~US$ 15.900",
    )

    add_pipeline_slide(prs)

    add_bullet_content_slide(
        prs, "Pré-processamento & Metodologia",
        [
            "Remoção de linhas com preço nulo; imputação: mediana (numéricas) / moda (categóricas)",
            "Feature derivada car_age = 2024 − year — captura depreciação temporal",
            "One-Hot Encoding com drop_first=True — evita multicolinearidade",
            "Hold-out 80/20 — 297.324 treino / 74.331 teste (random_state=42)",
            "StandardScaler ajustado só no treino — previne data leakage",
            "Justificativa: dataset grande torna split simples eficiente e reprodutível",
        ],
    )

    add_metrics_slide(prs)

    add_image_slide(
        prs, "Predito vs. Real",
        METRICS_FIGURES / "predicted_vs_actual.png",
        "Pontos próximos à diagonal indicam boas predições — R² = 0,83",
    )

    add_image_slide(
        prs, "Importância das Features",
        METRICS_FIGURES / "feature_importance.png",
        "Random Forest — variáveis mais influentes na estimativa de preço",
    )

    add_image_slide(
        prs, "Preço por Marca",
        FIGURES / "price_by_brand.png",
        "Marcas premium tendem a preços mais altos — feature relevante para o modelo",
    )

    add_two_column_slide(
        prs, "Qualidade & Ética",
        "Engenharia de Software", [
            "Código modular (src/ingestion → evaluation)",
            "Docstrings, type hints, pytest",
            "Modelo e métricas persistidos (joblib/JSON)",
            "Pipeline reprodutível (random_state=42)",
        ],
        "Considerações Éticas", [
            "Dados públicos — sem identificação pessoal",
            "Viés: listings incompletos ou preços atípicos",
            "Ferramenta auxiliar — não substitui avaliador humano",
            "Transparência sobre margem de erro (~US$ 2.584)",
        ],
    )

    add_bullet_content_slide(
        prs, "Conclusões & Próximos Passos",
        [
            "Pipeline funcional de ponta a ponta com R² = 0,83 — resultado sólido",
            "Random Forest captura relações não-lineares entre features e preço",
            "Próximos passos: XGBoost, cross-validation, API REST, dashboard",
            "Entregáveis: código, README, notebook EDA, testes e apresentação",
        ],
    )

    add_closing_slide(prs)

    OUTPUT.parent.mkdir(exist_ok=True)
    prs.save(OUTPUT)
    print(f"Apresentação salva em: {OUTPUT}")


if __name__ == "__main__":
    main()
