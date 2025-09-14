#Programa para calcular a média de idades#
def calcular_media_idade(idades):
  """
  Calcula a média de uma lista de idades.

  Args:
    idades: Uma lista de inteiros representando as idades.

  Returns:
    A média das idades.
  """
  if not idades:
    return 0
  return sum(idades) / len(idades)

# Exemplo de uso
idades = [32, 45, 38, 25]
media = calcular_media_idade(idades)
print("A média das idades é:", media)