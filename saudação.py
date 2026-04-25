
import re

nome = input("Digite o nome do cliente: ")
cidade = input("Digite a cidade do cliente: ")

# Remove espaços extras no início/fim e múltiplos espaços internos
nome = re.sub(r'\s+', ' ', nome.strip())
cidade = re.sub(r'\s+', ' ', cidade.strip())

print(f"Olá, {nome}! Bem-vinda ao sistema da cidade de {cidade}.")
