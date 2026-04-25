
import re

descricao = input("Digite a descrição da receita: ")
match = re.search(r'\d+', descricao)
if match:
	print(f"O número da receita é: {match.group()}")
else:
	print("Nenhum número encontrado na descrição.")
