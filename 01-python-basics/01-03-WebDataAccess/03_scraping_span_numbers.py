from urllib.request import urlopen
from bs4 import BeautifulSoup
import ssl

# Ignorar errores de certificados SSL
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

url = input('Enter - ')
html = urlopen(url, context=ctx).read()
soup = BeautifulSoup(html, "html.parser")

# Recuperar todas las etiquetas <span>
tags = soup('span')

count = 0
total = 0

for tag in tags:
    # tag.contents[0] extrae el texto numérico dentro de <span>90</span>
    total = total + int(tag.contents[0])
    count = count + 1

print('Count', count)
print('Sum', total)

#https://py4e-data.dr-chuck.net/comments_42.html
#https://py4e-data.dr-chuck.net/comments_2500335.html