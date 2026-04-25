
import re

cpf = input("Digite o CPF no formato XXX.XXX.XXX-XX: ")
cpf = cpf.strip()


if re.fullmatch(r'\d{3}\.\d{3}\.\d{3}-\d{2}', cpf):
	print("O CPF está no formato correto.")
else:
	print("O CPF não está no formato correto.")
