"""Gera a figura da estrutura de saida do pipeline AlvoCas9.

A figura e produzida por script, e nao desenhada a mao, porque a estrutura e
lida do diretorio de resultados de referencia versionado no projeto. Assim o
desenho nao pode divergir do que o pipeline realmente grava: se um arquivo de
saida for acrescentado ou removido, basta regerar a figura.

Uso:

    python scripts/gerar_figura_saidas.py

Saida:

    docs/figuras/estrutura_saidas.png
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

ROOT = Path(__file__).resolve().parents[1]
REFERENCE_DIR = ROOT / "docs" / "resultados_referencia" / "ade2"
OUTPUT_PATH = ROOT / "docs" / "figuras" / "estrutura_saidas.png"

FONT_FAMILY = "Arial"
EDGE_COLOR = "#1a1a1a"
DETAIL_COLOR = "#4d4d4d"
FILE_FILL = "#ffffff"
DIR_FILL = "#e6e6e6"

# Ordem em que os diretorios aparecem na figura. A ordem e a da leitura do
# relatorio, e nao a alfabetica: primeiro as tabelas, depois os dados
# estruturados, os graficos, os relatorios e por fim o log.
DIR_ORDER = ("tables", "json", "figures", "reports", "logs")

# A figura e montada em unidades de linha: cada arquivo e cada cabecalho de
# diretorio ocupam uma linha. A altura em polegadas sai do numero de linhas da
# coluna mais alta, de modo que o desenho nunca transborda.
ROW_INCHES = 0.248
COL_GAP = 0.030
CARD_GAP = 0.34
HEADER_GAP = 0.45
FILE_INDENT = 0.030


def read_structure(reference_dir: Path) -> dict[str, list[str]]:
    """Le os nomes dos arquivos gravados pela execucao de referencia."""

    if not reference_dir.is_dir():
        raise SystemExit(
            f"Diretorio de referencia nao encontrado: {reference_dir}. "
            "Rode a analise de referencia antes de gerar a figura."
        )

    estrutura: dict[str, list[str]] = {}
    for nome in DIR_ORDER:
        subdir = reference_dir / nome
        if not subdir.is_dir():
            raise SystemExit(f"Subdiretorio ausente na referencia: {subdir}")
        estrutura[nome] = sorted(p.name for p in subdir.iterdir() if p.is_file())

    extras = sorted(
        p.name for p in reference_dir.iterdir() if p.is_dir() and p.name not in DIR_ORDER
    )
    if extras:
        raise SystemExit(
            f"Diretorios nao previstos em DIR_ORDER: {', '.join(extras)}. "
            "Atualize o script antes de regerar a figura."
        )
    return estrutura


def split_columns(estrutura: dict[str, list[str]]) -> tuple[list[str], list[str]]:
    """Reparte os diretorios em duas colunas de altura parecida.

    Mantem a ordem de DIR_ORDER dentro de cada coluna e escolhe o ponto de corte
    que deixa as duas colunas mais equilibradas, para a figura ficar larga em vez
    de alta.
    """

    custos = [1 + len(estrutura[nome]) for nome in DIR_ORDER]
    total = sum(custos)
    melhor_corte, melhor_desequilibrio = 1, None
    for corte in range(1, len(DIR_ORDER)):
        esquerda = sum(custos[:corte])
        desequilibrio = abs(esquerda - (total - esquerda))
        if melhor_desequilibrio is None or desequilibrio < melhor_desequilibrio:
            melhor_corte, melhor_desequilibrio = corte, desequilibrio
    return list(DIR_ORDER[:melhor_corte]), list(DIR_ORDER[melhor_corte:])


def _box(ax: plt.Axes, left: float, right: float, top: float, height: float, fill: str) -> None:
    ax.add_patch(
        FancyBboxPatch(
            (left, top - height),
            right - left,
            height,
            boxstyle="round,pad=0,rounding_size=0.12",
            linewidth=1.0,
            edgecolor=EDGE_COLOR,
            facecolor=fill,
            mutation_aspect=0.08,
        )
    )


def _draw_column(
    ax: plt.Axes,
    estrutura: dict[str, list[str]],
    nomes: list[str],
    left: float,
    right: float,
    topo: float,
) -> None:
    y = topo
    for nome in nomes:
        arquivos = estrutura[nome]
        _box(ax, left, right, y, 1.0, DIR_FILL)
        ax.text(
            left + 0.012,
            y - 0.5,
            f"{nome}/",
            ha="left",
            va="center",
            fontsize=9.5,
            fontfamily=FONT_FAMILY,
            color=EDGE_COLOR,
            fontweight="bold",
        )
        ax.text(
            right - 0.012,
            y - 0.5,
            f"{len(arquivos)} arquivo{'s' if len(arquivos) > 1 else ''}",
            ha="right",
            va="center",
            fontsize=7.5,
            fontfamily=FONT_FAMILY,
            color=DETAIL_COLOR,
        )
        y -= 1.0
        _box(ax, left, right, y, len(arquivos), FILE_FILL)
        for indice, arquivo in enumerate(arquivos):
            ax.text(
                left + FILE_INDENT,
                y - indice - 0.5,
                arquivo,
                ha="left",
                va="center",
                fontsize=8.5,
                fontfamily="DejaVu Sans Mono",
                color=EDGE_COLOR,
            )
        y -= len(arquivos) + CARD_GAP


def build_figure(estrutura: dict[str, list[str]]) -> plt.Figure:
    esquerda, direita = split_columns(estrutura)
    linhas_col = [
        sum(1 + len(estrutura[nome]) for nome in coluna) + CARD_GAP * (len(coluna) - 1)
        for coluna in (esquerda, direita)
    ]
    altura_linhas = 1.0 + HEADER_GAP + max(linhas_col)
    figura, ax = plt.subplots(figsize=(6.5, altura_linhas * ROW_INCHES))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, altura_linhas)
    ax.axis("off")

    topo = altura_linhas
    _box(ax, 0.0, 1.0, topo, 1.0, DIR_FILL)
    ax.text(
        0.012,
        topo - 0.5,
        "results/",
        ha="left",
        va="center",
        fontsize=10.0,
        fontfamily=FONT_FAMILY,
        color=EDGE_COLOR,
        fontweight="bold",
    )
    ax.text(
        0.988,
        topo - 0.5,
        f"{len(estrutura)} subdiretórios, "
        f"{sum(len(v) for v in estrutura.values())} arquivos",
        ha="right",
        va="center",
        fontsize=8.0,
        fontfamily=FONT_FAMILY,
        color=DETAIL_COLOR,
    )

    y_cartoes = topo - 1.0 - HEADER_GAP
    meio = 0.5
    _draw_column(ax, estrutura, esquerda, 0.0, meio - COL_GAP / 2, y_cartoes)
    _draw_column(ax, estrutura, direita, meio + COL_GAP / 2, 1.0, y_cartoes)
    return figura


def main() -> None:
    estrutura = read_structure(REFERENCE_DIR)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    figura = build_figure(estrutura)
    figura.savefig(OUTPUT_PATH, dpi=300, facecolor="white", bbox_inches="tight", pad_inches=0.06)
    plt.close(figura)
    total = sum(len(v) for v in estrutura.values())
    print(f"Figura gravada em: {OUTPUT_PATH}")
    print(f"Estrutura lida de: {REFERENCE_DIR} ({len(estrutura)} diretorios, {total} arquivos)")


if __name__ == "__main__":
    main()
