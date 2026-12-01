fname = input("Enter file name: ")
fh = open(fname)
lst = list()

for line in fh:
    words = line.split()
    for word in words:
        if word not in lst:
            lst.append(word)

lst.sort()
print(lst)

#why does use this code on AI Agents?       
#This code can be useful for AI agents in several ways:
#1. **Data Extraction**: AI agents can use this code to extract unique words from text data, which can be useful for tasks such as building vocabularies, analyzing word frequencies, or creating datasets for natural language processing (NLP) models.      
#2. **Text Processing**: The code demonstrates basic text processing techniques, such as reading files, splitting strings into words, and managing lists. AI agents can leverage these techniques to preprocess text data before feeding it into machine learning models, ensuring that the data is clean and structured.   

# line.split(): Corta cada renglón por los espacios en blanco y lo convierte automáticamente en una lista de palabras limpias (sin el salto de línea \n al final).
# if word not in lst:: Revisa si la palabra ya existe en tu lista acumulada; si es nueva, la agrega con .append(word) para evitar duplicados.
# lst.append(word): Agrega la palabra a la lista si no estaba previamente.
# lst.sort(): Ordena la lista directamente en su lugar
# print(lst): Imprime la lista final de palabras únicas ordenadas alfabéticamente.