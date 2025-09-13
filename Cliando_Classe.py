# Criando uma classe chamada Pessoa com atributos nome e idade
Pessoa = type('Pessoa', (object,), {'nome': 'João', 'idade': 30})

p = Pessoa()
print(p.nome)   # João
print(p.idade)  # 30
