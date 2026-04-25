
import re

palavra = input("Digite a palavra-chave: ")
# Remove espaços extras no início/fim e múltiplos espaços internos
palavra = re.sub(r'\s+', '', palavra.strip())

primeiras = palavra[:3]
ultimas = palavra[-3:]

print(f"Primeiras: {primeiras}")
print(f"Últimas: {ultimas}")
