from urllib.request import urlopen
from bs4 import BeautifulSoup
import ssl

# Ignorar errores de certificados SSL
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

url = input('Enter - ')
html = urlopen(url, context=ctx).read() # Lee el contenido HTML de la página web especificada por la URL ingresada por el usuario. La función urlopen() realiza una solicitud HTTP a la URL y devuelve un objeto de respuesta que contiene los datos de la página web. El método read() se utiliza para leer todo el contenido de la respuesta y almacenarlo en la variable html. El argumento context=ctx se pasa para ignorar los errores de certificados SSL, lo que permite acceder a sitios web con certificados no válidos o autofirmados sin generar errores.    
soup = BeautifulSoup(html, "html.parser") # Crea un objeto BeautifulSoup a partir del contenido HTML leído. BeautifulSoup es una biblioteca de Python que facilita la extracción de datos de archivos HTML y XML. El primer argumento es el contenido HTML (almacenado en la variable html) y el segundo argumento especifica el analizador que se utilizará para procesar el HTML, en este caso "html.parser", que es un analizador incorporado en Python. El objeto soup resultante permite navegar y buscar elementos dentro del árbol de documentos HTML de manera sencilla.

# Recuperar todas las etiquetas <span>
tags = soup('span')

count = 0
total = 0

for tag in tags:
    # tag.contents[0] extrae el texto numérico dentro de <span>90</span>
    total = total + int(tag.contents[0]) # Suma el valor numérico extraído de la etiqueta <span> al total acumulado. La función int() convierte el texto extraído (que es una cadena) en un número entero antes de sumarlo a la variable total. Esto permite calcular la suma de todos los números contenidos en las etiquetas <span> de la página web.
    count = count + 1 # Incrementa el contador count en 1 por cada etiqueta <span> procesada. Esto permite llevar un registro del número total de etiquetas <span> encontradas y procesadas en la página web.

print('Count', count) 
print('Sum', total)

#https://py4e-data.dr-chuck.net/comments_42.html
#https://py4e-data.dr-chuck.net/comments_2500335.html

#why does use this code on AI Agents?
# This code can be useful for AI agents in several ways:
# 1. **Web Scraping**: AI agents can use this code to scrape data from web pages, allowing them to gather information for analysis, research, or decision-making.
# 2. **Data Extraction**: The code extracts numerical data from specific HTML tags (<span>), which can be useful for AI agents to collect structured data from unstructured web content.
# 3. **Automation**: AI agents can automate the process of data collection from multiple    web pages, reducing the need for manual data entry and processing, which can save time and resources.   
# 4. **Data Analysis**: The extracted data can be analyzed by AI agents to identify patterns, trends, or insights that can inform decision-making or predictions.
# 5. **Feature Engineering**: The numerical data extracted from web pages can be used as features in machine learning models, allowing AI agents to improve their predictive capabilities based on the data present on web pages.   
# 6. **Real-time Processing**: AI agents can use this code to process data in real-time, retrieving and analyzing data as it is received, which can be useful for monitoring and alerting systems.      
# 7. **Error Handling**: By analyzing the extracted data, AI agents can identify anomalies or errors in the data, which can help in maintaining data quality and integrity. 
