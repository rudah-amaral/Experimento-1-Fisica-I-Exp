import math
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib as mpl
import matplotlib.pyplot as plt

sns.set_theme(
  font_scale = 2,
  rc = {
    "figure.figsize": (5, 6),
    "pgf.texsystem": "pdflatex",
    "font.family": "serif",
    "text.usetex": True,
    "pgf.rcfonts": False,
    "legend.fontsize": 50
  },
)
sns.set(style = "ticks")
mpl.use("pgf")

def gera_imagem(amostras, titulo, definicoes):
    x = amostras.x
    y = amostras.y

    if("desvio_y" in amostras.columns):
        desvio_y = amostras.desvio_y
    desvio_x = None
    if("desvio_x" in amostras.columns):
        desvio_x = amostras.desvio_x

    a = definicoes["a"]
    b = definicoes["b"]
    x_label = definicoes["x_label"]
    y_label = definicoes["y_label"]
    a_legend = definicoes["a_legend"]
    b_legend = definicoes["b_legend"]
    text_size = definicoes["text_size"]
    text_offset_x = definicoes["text_offset_x"]
    text_offset_y = definicoes["text_offset_y"]

    if(a or b):
        ssr = ((a*x + b - y.mean()) ** 2).sum()
        sst = ((y - y.mean()) ** 2).sum()

        r2 = ssr / sst

    if(
        "desvio_y" in locals() and
        a != None
    ):
        chi2 = (((y - b - a*x) / desvio_y) ** 2).sum()

    amostras.sort_values(by = "x")
    fig, ax = plt.subplots()

    if(a or b):
        regressao_x = amostras["x"].iloc[[0, -1]]
        regressao_x.iloc[0] -= .01
        regressao_x.iloc[1] += .01
        regressao_y = regressao_x * a + b
        regressao = sns.lineplot(
            x = regressao_x,
            y = regressao_y,
            ax = ax,
            label = "Ajuste",
            color = "orange",
            zorder = 40
        )
    
    if("desvio_y" in locals()):
        ax.errorbar(
            x = amostras.x,
            y = amostras.y,
            yerr = desvio_y,
            fmt = "none",
            ecolor = "black",
            elinewidth = 1,
            capsize = 3,
        )

    experimental = sns.scatterplot(
        data = amostras,
        x = x,
        y = y,
        label = "Dados Experimentais",
        zorder = 20
    )

    # Hack sujo pra adicionar legenda
    if(a_legend):
        plt.plot([], [], ' ', label = a_legend)
    if(b_legend):
        plt.plot([], [], ' ', label = b_legend)
    if("r2" in locals()):
        plt.plot([], [], ' ', label=f"$R^2 = {round(r2, 3)}$")
    if("chi2" in locals()):
        plt.plot([], [], ' ', label=f"$\chi^2 = {round(chi2, 3)}$")
    ax.legend(fontsize = "small")

    ax.set_xlabel(x_label)
    ax.set_ylabel(y_label)
    fig.tight_layout()
    sns.despine()

    # Adiciona a grade.
    ax.grid(True, which = "both")

    # Adiciona a sub-grade
    ax.get_xaxis().set_minor_locator(mpl.ticker.AutoMinorLocator())
    ax.get_yaxis().set_minor_locator(mpl.ticker.AutoMinorLocator())
    ax.grid(which='minor', color='lightgray', linewidth = 0.5)

    plt.savefig(f'../imagens/{titulo}.pdf')
