
import re

texto = input("Digite o texto a ser revisado: ")
palavra_antiga = input("Qual palavra deseja substituir? ")
palavra_nova = input("Qual a nova palavra? ")

texto_editado = re.sub(rf'\b{re.escape(palavra_antiga)}\b', palavra_nova, texto)

print(texto_editado)
