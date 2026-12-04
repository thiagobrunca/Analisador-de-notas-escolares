import numpy as np
from matplotlib import pyplot as plt
from tabela import notas1, notas2, notas3, notas4


def grafico():
  plt.style.use('seaborn-v0_8-paper')

  eixo_x = [
      '1º Bimestre',
      '2º Bimestre',
      '3º Bimestre',
      '4º Bimestre',
  ]

  medias = [
      np.mean(notas1),
      np.mean(notas2),
      np.mean(notas3),
      np.mean(notas4),
  ]

  maximas = [
      np.max(notas1),
      np.max(notas2),
      np.max(notas3),
      np.max(notas4),
  ]

  plt.plot(
      eixo_x,
      medias,
      marker='o',
      linestyle='-',
      color='b',
      label='Média das notas',
  )
  plt.plot(
      eixo_x,
      maximas,
      marker='s',
      linestyle='--',
      color='g',
      label='Nota máxima',
  )

  plt.xlabel('Avaliações (por bimestre)')
  plt.ylabel('Valor da nota')
  plt.title('Evolução das notas durante os bimestres')
  plt.legend()
  plt.grid(True)
  plt.show()


if __name__ == '__main__':
  grafico()