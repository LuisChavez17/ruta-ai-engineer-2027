import urllib.request
import urllib.parse
import json
import ssl

# 1. URL base de la API educativa de Py4E (OpenStreetMap estático) # Heavily rate limited proxy of https://www.geoapify.com/ api
serviceurl = 'https://py4e-data.dr-chuck.net/opengeo?'

# 2. Ignorar errores de certificados SSL
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
    
# 3. Pedir la ubicación al usuario
address = input('Enter location: ')
if len(address) < 1:
    address = 'Irkutsk State University'  # Valor de prueba si presionas Enter vacío

# 4. Codificar el parámetro 'q' para que viaje seguro en la URL
parms = dict()
parms['q'] = address
url = serviceurl + urllib.parse.urlencode(parms)

print('Retrieving', url)
uh = urllib.request.urlopen(url, context=ctx)
data = uh.read().decode()
print('Retrieved', len(data), 'characters')

# 5. Convertir la respuesta JSON a un Diccionario de Python
try:
    js = json.loads(data)
except:
    js = None

# Validar que la API sí encontró resultados
if not js or 'features' not in js or len(js['features']) == 0:
    print('==== Failure To Retrieve ====')
else:
    # 6. Navegar las capas del JSON (GeoJSON):
    #    Diccionario 'js' -> Lista 'features' [0] -> Diccionario 'properties' -> Clave 'plus_code'
    plus_code = js['features'][0]['properties']['plus_code']
    print('Plus code', plus_code)
