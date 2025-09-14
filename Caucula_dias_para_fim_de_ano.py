#Caucula_dias_para_fim_de_ano.py#
from datetime import datetime

# Data atual
data_atual = datetime.now()

# Último dia do ano
ultimo_dia_ano = datetime(data_atual.year, 12, 31)

# Diferença entre as datas
diferenca = ultimo_dia_ano - data_atual

# Calculando meses e dias restantes
meses_restantes = (ultimo_dia_ano.year - data_atual.year) * 12 + ultimo_dia_ano.month - data_atual.month
dias_restantes = diferenca.days % 30

print(f"Faltam {meses_restantes} meses e {dias_restantes} dias para o fim do ano.")