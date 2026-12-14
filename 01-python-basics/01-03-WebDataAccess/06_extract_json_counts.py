import urllib.request
import json
import ssl

# 1. Ignorar errores de certificados SSL
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

# 2. Pedir la URL y asignar la de muestra por defecto si presionas Enter vacío
url = input('Enter location: ')
if len(url) < 1:
    url = 'https://py4e-data.dr-chuck.net/comments_42.json'

print('Retrieving', url)
uh = urllib.request.urlopen(url, context=ctx)
data = uh.read().decode()
print('Retrieved', len(data), 'characters')

# 3. Convertir el texto JSON en un Diccionario real de Python
info = json.loads(data)

# 4. Entrar a la lista "comments" (en inglés, aunque Coursera la traduzca como "comentarios")
comentarios = info['comments']

total = 0
for item in comentarios:
    # item['count'] extrae directamente el número entero de cada diccionario
    total = total + int(item['count'])

print('Count:', len(comentarios))
print('Sum:', total)

#https://py4e-data.dr-chuck.net/comments_2500338.json