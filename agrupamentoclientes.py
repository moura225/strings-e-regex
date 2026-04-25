
import re

entrada = input("Digite o nome completo e o ano de nascimento do paciente: ")
# Regex para capturar nome, sobrenome e ano
match = re.match(r'\s*(\w+)\s+(\w+)\s*-\s*(\d{4})\s*', entrada)
if match:
	nome = match.group(1)
	sobrenome = match.group(2)
	ano = match.group(3)
	print(f"Primeiro Nome: {nome}")
	print(f"Sobrenome: {sobrenome}")
	print(f"Ano de Nascimento: {ano}")
else:
	print("Formato inválido. Use: Nome Sobrenome - Ano")
