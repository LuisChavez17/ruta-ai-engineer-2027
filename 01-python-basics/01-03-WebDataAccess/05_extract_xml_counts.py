import urllib.request # this module allows you to open URLs urllib.request.urlopen() function is used to open the URL and read the data from it.
import xml.etree.ElementTree as ET  # this module allows you to parse and navigate XML data. The ET.fromstring() function is used to convert the downloaded data into an XML tree structure that can be easily navigated and queried.
import ssl # this module provides access to Transport Layer Security (TLS) and Secure Sockets Layer (SSL) protocols. It is used to create a secure context for making HTTPS requests, allowing the program to ignore SSL certificate errors when accessing certain URLs.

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
data = uh.read() # read() function reads the entire content of the URL and returns it as a bytes object. This data is then stored in the variable 'data'.
print('Retrieved', len(data), 'characters')

# 3. Convertir los datos descargados en un árbol XML navegable
tree = ET.fromstring(data) # The ET.fromstring() function takes the downloaded data (which is in bytes format) and converts it into an XML tree structure. This allows for easy navigation and querying of the XML data using various methods provided by the ElementTree module.

# 4. Usar XPath './/count' para encontrar TODAS las etiquetas <count> en el árbol
counts = tree.findall('.//count')

total = 0
for item in counts:
    # item.text extrae el número dentro de <count>97</count>
    total = total + int(item.text)

print('Count:', len(counts))
print('Sum:', total)

#https://py4e-data.dr-chuck.net/comments_2500337.xml

# why does use this code on AI Agents?
# This code can be useful for AI agents in several ways:
# 1. **Data Extraction**: AI agents can use this code to extract numerical data from XML files, which can be useful for analyzing structured data from various sources.
# 2. **Automated Data Processing**: By automating the process of retrieving and processing XML data, AI agents can save time and reduce the potential for human error in data handling.
# 3. **Integration with APIs**: Many web services provide data in XML format. AI agents can use this code to interact with such APIs, retrieve data, and process it for further analysis or decision-making.
# 4. **Data Aggregation**: AI agents can aggregate data from multiple XML sources               
# 5. **Real-time Data Analysis**: AI agents can use this code to retrieve and analyze XML data in real-time, enabling them to respond to changing conditions or trends quickly.     
# 6. **Learning and Adaptation**: By analyzing the extracted data, AI agents can learn from patterns and trends, adapting their strategies or models based on the insights gained.      
# 7. **Content Summarization**: AI agents can summarize the extracted data, providing concise information that can be used for reporting or further analysis.       
# 8. **Integration with Other Systems**: The data extracted by AI agents using this code can be integrated with other systems or applications, enabling them to provide insights or support decision-making processes in various domains.       
# 9. **Data Validation**: AI agents can use this code to validate the integrity and accuracy of XML data, ensuring that the information they work with is reliable and consistent.  
