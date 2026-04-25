
import re

url = input("Digite a URL para validação: ")

url = url.strip()


if re.match(r'^https://.*\.com$', url):
	print("URL válida!")
else:
	print("URL inválida!")
