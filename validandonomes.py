
import re

nome = input("Digite o nome do cliente para validação: ")
# Regex: começa com maiúscula, seguido só de letras minúsculas ou maiúsculas
if re.fullmatch(r'[A-Z][a-zA-Z]*', nome):
	print("Nome válido!")
else:
	print("Nome inválido!")
