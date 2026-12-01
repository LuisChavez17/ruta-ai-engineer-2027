fname = input("Enter file name: ")
if len(fname) < 1:
    fname = "mbox-short.txt"

fh = open(fname)
count = 0

for line in fh:
    line = line.rstrip()
    if not line.startswith("From "):
        continue
    words = line.split()
    print(words[1])
    count = count + 1

print("There were", count, "lines in the file with From as the first word")

# if len(fname) < 1: makes sure that if the user does not enter a file name, it defaults to "mbox-short.txt".
#  The program then opens the specified file and initializes a count variable to zero. 
# It iterates through each line in the file, 
# removes any trailing whitespace, and 
# checks if the line starts with "From ". 
# If it does, it splits the line into words and prints the second word (which is typically an email address).
#  The count is incremented for each matching line.
#  Finally, it prints the total count of lines that started with "From ".

# why does use this code on AI Agents?This code can be useful for AI agents in several ways:
#1. **Data Extraction**: AI agents can use this code to extract specific information (like email addresses) from text files, which can be useful for tasks such as data analysis, email filtering, or building datasets for machine learning models.
#2. **Text Processing**: The code demonstrates basic text processing techniques, such as reading files, stripping whitespace, and splitting strings. AI agents can leverage these techniques to preprocess text data before feeding it into natural language processing (NLP) models.
#3. **Pattern Recognition**: By identifying lines that start with a specific keyword ("From "), AI agents can learn to recognize patterns in text data, which is a fundamental aspect of many AI applications, including sentiment analysis, topic modeling, and information retrieval.          
#¿Por qué es tan útil en la vida real (y en IA)?
# Ahorro de tiempo al depurar: Mientras programas, vas a correr tu código 15 o 20 veces para probar cambios. Tener que escribir mbox-short.txt letra por letra cada vez es tedioso; con esas dos líneas solo das Enter y listo.
# Parámetros por defecto en aplicaciones de IA: Más adelante, cuando construyas agentes de IA o APIs, usarás esta misma lógica todo el tiempo: "Si el usuario no especifica qué modelo o archivo usar, usa este por defecto para que el sistema no falle".
