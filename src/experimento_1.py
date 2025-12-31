import calcula_grafo
import numpy as np
import pandas as pd

col_names = ["x", "y", "desvio_y"]
amostras = pd.read_csv(
    "dados.dat",
    sep = "\t",
    header = None,
    skiprows = [0],
    names = col_names,
    # skipfooter = 3, 
    # engine= "python"
)
print(amostras)

definicoes = {
    "a": -1.14778,
    "b": -0.0112459,
    "x_label": "t (s)",
    "y_label": "s (m)",
    "a_legend": "$v_T = (-1,14 \\pm 0,01) \, m/s$",
    "b_legend": "$s_0 = (-0,011 \\pm 0,006) \, m$",
    "text_size" : 12,
    "text_offset_x" : .025,
    "text_offset_y" : .04,
}

calcula_grafo.gera_imagem(amostras, "exercicio 1", definicoes)
