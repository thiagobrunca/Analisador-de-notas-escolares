import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from grafico import grafico
from tabela import media, tabela_alunos

print("\nDesempenho dos alunos:\n")
print("----------------------------------")
print(tabela_alunos)
print("----------------------------------")
print("Grafico de desempenho dos alunos:\n")
grafico()
print("----------------------------------")