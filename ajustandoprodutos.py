
import re

nome = input("Digite o nome do produto: ")
# Remove espaços extras no início e fim, e substitui múltiplos espaços internos por um só
nome_ajustado = re.sub(r'\s+', ' ', nome.strip()).lower()
print(nome_ajustado)
