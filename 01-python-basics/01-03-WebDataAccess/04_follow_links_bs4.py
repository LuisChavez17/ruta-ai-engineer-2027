import urllib.request
from bs4 import BeautifulSoup
import ssl

# 1. Ignorar errores de certificados SSL
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

# 2. Pedir datos de entrada al usuario
url = input('Enter URL: ')
count = int(input('Enter count: '))
position = int(input('Enter position: '))

print("Retrieving:", url) # Imprimir la URL inicial

# 3. Repetir el salto 'count' veces
for i in range(count):
    html = urllib.request.urlopen(url, context=ctx).read() # Leer el contenido HTML de la URL actual
    soup = BeautifulSoup(html, 'html.parser') # Crear un objeto BeautifulSoup para analizar el HTML
    
    # Obtener todas las etiquetas de enlace <a>
    tags = soup('a')
    
    # Tomar el enlace en la posición indicada (restando 1 porque Python empieza en 0)
    target_tag = tags[position - 1]
    
    # Actualizar 'url' con el nuevo enlace para la siguiente vuelta del ciclo
    url = target_tag.get('href', None)
    print("Retrieving:", url)