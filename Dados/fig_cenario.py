"""Figuras do cenario motivacional (Capitulo 1).

Gera Imagens/fig_cenario_atual.png e Imagens/fig_cenario_proposto.png.
As duas figuras usam o mesmo desenho, para que a diferenca fique so no
centro (quem processa o alerta) e no que cada pessoa recebe.
Uso: python Dados/fig_cenario.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

CINZA = "#6B6B6B"
CINZA_CLARO = "#F2F2F2"
AZUL = "#1F5A99"
AZUL_CLARO = "#E3ECF6"

PESSOAS = ["Dona Maria (cadeirante)", "Seu João (brigadista)",
           "Pedro (brigadista)", "Ana (gestora)"]
Y_PESSOAS = [0.80, 0.59, 0.38, 0.17]


def _caixa(ax, x, yc, w, h, linha1, linha2, borda, fundo, cor2, lw=1.0, ls="-", negrito=False,
          dy=None):
    ax.add_patch(FancyBboxPatch((x, yc - h / 2), w, h,
                                boxstyle="round,pad=0.005,rounding_size=0.015",
                                linewidth=lw, linestyle=ls, edgecolor=borda, facecolor=fundo))
    dy = h * 0.19 if dy is None else dy
    ax.text(x + w / 2, yc + dy, linha1, ha="center", va="center", fontsize=9,
            weight="bold" if negrito else "normal", color=AZUL if negrito else "black")
    ax.text(x + w / 2, yc - dy, linha2, ha="center", va="center", fontsize=8, color=cor2)


def _seta(ax, x0, y0, x1, y1, cor):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=10,
                                 color=cor, linewidth=1.1, shrinkA=0, shrinkB=1))


def _figura(centro1, centro2, cadastro2, ligado, mensagens, cor_msg, destaque):
    fig, ax = plt.subplots(figsize=(7.4, 3.2))
    ax.set_xlim(-0.01, 1.02)
    ax.set_ylim(0.03, 0.97)
    ax.axis("off")

    # entradas
    _caixa(ax, 0.0, 0.70, 0.30, 0.16, "Sensor de fumaça", "detecta o incêndio",
           CINZA, CINZA_CLARO, CINZA)
    _caixa(ax, 0.0, 0.28, 0.30, 0.16, "Cadastro do condomínio", cadastro2,
           CINZA, CINZA_CLARO if ligado else "white", CINZA, ls="-" if ligado else (0, (3, 2)))

    # centro
    cx, cw = 0.37, 0.23
    borda, fundo = (AZUL, AZUL_CLARO) if destaque else (CINZA, CINZA_CLARO)
    _caixa(ax, cx, 0.485, cw, 0.80, centro1, centro2, borda, fundo, CINZA,
           lw=1.6 if destaque else 1.0, negrito=destaque, dy=0.09)

    _seta(ax, 0.30, 0.70, cx, 0.70, CINZA)
    if ligado:
        _seta(ax, 0.30, 0.28, cx, 0.28, CINZA)

    # saidas: uma seta horizontal por pessoa
    px, pw = 0.67, 0.34
    for nome, msg, y in zip(PESSOAS, mensagens, Y_PESSOAS):
        _seta(ax, cx + cw, y, px, y, cor_msg)
        _caixa(ax, px, y, pw, 0.16, nome, msg, "black", "white", cor_msg)
    return fig


def figura_atual():
    return _figura("Central de\noperações", "conhece prédios\ne sensores",
                   "não chega à central", False,
                   ["ordem de evacuação", "ordem de evacuação",
                    "ordem de evacuação", "alerta, sem nomes"], CINZA, False)


def figura_proposta():
    return _figura("Gêmeo digital\nurbano", "cruza o evento com\nperfis e papéis",
                   "perfis, com consentimento", True,
                   ["orientação de saída", "instrução de atuação",
                    "instrução de atuação", "visão consolidada"], AZUL, True)


def main():
    destino = Path(__file__).resolve().parent.parent / "Imagens"
    for nome, fab in (("fig_cenario_atual.png", figura_atual),
                      ("fig_cenario_proposto.png", figura_proposta)):
        fig = fab()
        fig.savefig(destino / nome, dpi=400, bbox_inches="tight")
        plt.close(fig)


if __name__ == "__main__":
    main()
