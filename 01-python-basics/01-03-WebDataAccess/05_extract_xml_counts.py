import urllib.request
import xml.etree.ElementTree as ET
import ssl

# 1. Ignorar errores de certificados SSL
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

# 2. Pedir la URL y asignar la de muestra por defecto si presionas Enter vacío
url = input('Enter location: ')
if len(url) < 1:
    url = 'https://py4e-data.dr-chuck.net/comments_42.xml'

print('Retrieving', url)
uh = urllib.request.urlopen(url, context=ctx)
data = uh.read()
print('Retrieved', len(data), 'characters')

# 3. Convertir los datos descargados en un árbol XML navegable
tree = ET.fromstring(data)

# 4. Usar XPath './/count' para encontrar TODAS las etiquetas <count> en el árbol
counts = tree.findall('.//count')

total = 0
for item in counts:
    # item.text extrae el número dentro de <count>97</count>
    total = total + int(item.text)

print('Count:', len(counts))
print('Sum:', total)

#https://py4e-data.dr-chuck.net/comments_2500337.xml