
import re

texto = input("Digite o título do livro: ")
letra = input("Digite a letra inicial para pesquisa: ")

# Regex para encontrar palavras que começam com a letra (case sensitive)
palavras = re.findall(rf'\b{re.escape(letra)}\w*', texto)

print(palavras)
