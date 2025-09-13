import csv
from collections import defaultdict, Counter

# filepath: c:\Users\jorge\Workspace\JL01\analise_megasena.py

# Dicionário para armazenar contagem de números por ano
repeticoes_por_ano = defaultdict(list)

with open('megasena.csv', newline='', encoding='utf-8') as csvfile:
    leitor = csv.DictReader(csvfile)
    for linha in leitor:
        ano = linha['ano']
        numeros = [int(linha[f'n{i}']) for i in range(1, 7)]
        repeticoes_por_ano[ano].extend(numeros)

# Exibe a contagem de cada número por ano
for ano, numeros in repeticoes_por_ano.items():
    contagem = Counter(numeros)
    print(f"\nAno: {ano}")
    for numero, vezes in contagem.most_common():
        print(f"Número {numero}: {vezes} vezes")