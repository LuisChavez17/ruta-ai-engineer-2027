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

#why does use this code on AI Agents?
# This code can be useful for AI agents in several ways:
# 1. **Web Navigation**: AI agents can use this code to navigate through web    pages by following links, allowing them to explore and gather information from multiple sources automatically.  
# 2. **Data Collection**: By following links, AI agents can collect data from a series of related web pages, which can be useful for building datasets or conducting research.
# 3. **Automated Browsing**: AI agents can automate the process of browsing web pages, reducing the need for manual interaction and enabling them to access information more efficiently.   
# 4. **Pattern Recognition**: By analyzing the links and the content of the pages they lead to, AI agents can identify patterns or relationships between different web pages, which can inform their decision-making or learning processes.
# 5. **Dynamic Content Handling**: AI agents can adapt to changes in web page structures by following links, allowing them to access updated information even if the layout of the pages changes over time. 
# 6. **Exploration of Web Graphs**: This code allows AI agents to explore the web as a graph, where pages are nodes and links are edges, enabling them to understand the connectivity and relationships between different web resources.    
# 7. **Real-time Data Retrieval**: AI agents can use this code to retrieve data in real-time as they navigate through web pages, which can be useful for monitoring trends or gathering timely information.     
# 8. **Learning and Adaptation**: By following links and analyzing the content of the pages they lead to, AI agents can learn from the information they encounter and adapt their strategies for data collection or decision-making based on the insights gained.       
# 9. **Content Summarization**: AI agents can summarize the content of the pages they visit, providing concise information that can be used for reporting or further analysis.              
# 10. **Integration with Other Systems**: The data collected by AI agents using this code can be integrated with other systems or applications, enabling them to provide insights or support decision-making processes in various domains.          
