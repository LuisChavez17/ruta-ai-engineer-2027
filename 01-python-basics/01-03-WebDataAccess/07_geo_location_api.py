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
    address = 'Irkutsk State University'  # Valor de prueba si presionas Enter vacío Universidad de la Sabana


# 4. Codificar el parámetro 'q' para que viaje seguro en la URL
parms = dict()  # Diccionario vacío para almacenar los parámetros de la URL
parms['q'] = address # Asignar la ubicación al parámetro 'q' parms['q'] almacena la ubicación que el usuario ingresa en la variable address de forma segura para que viaje en la URL
url = serviceurl + urllib.parse.urlencode(parms) # Concatenar la URL base con los parámetros codificados queda así: https://py4e-data.dr-chuck.net/opengeo?q=Irkutsk+State+University

print('Retrieving', url)
uh = urllib.request.urlopen(url, context=ctx) # Abrir la conexión con la URL y el contexto SSL
data = uh.read().decode() # Decodificar los bytes recibidos a texto
print('Retrieved', len(data), 'characters') 

# 5. Convertir la respuesta JSON a un Diccionario de Python
try:
    js = json.loads(data)
except:
    js = None

# Validar que la API sí encontró resultados
if not js or 'features' not in js or len(js['features']) == 0: # Si no hay resultados, mostrar un mensaje de error
    print('==== Failure To Retrieve ====')
else:
    # 6. Navegar las capas del JSON (GeoJSON):
    #    Diccionario 'js' -> Lista 'features' [0] -> Diccionario 'properties' -> Clave 'plus_code'
    plus_code = js['features'][0]['properties']['plus_code']
    print('Plus code', plus_code)


#https://www.py4e.com/code3/opengeo.py?_LTI_TSUGI=d5b90aa5a0e942cc8cf5cd87484e8354
#https://en.wikipedia.org/wiki/Open_Location_Code
#https://py4e-data.dr-chuck.net/opengeo?
#https://www.py4e.com/code3/opengeo.py?_LTI_TSUGI=d5b90aa5a0e942cc8cf5cd87484e8354
#Universidad de la Sabana