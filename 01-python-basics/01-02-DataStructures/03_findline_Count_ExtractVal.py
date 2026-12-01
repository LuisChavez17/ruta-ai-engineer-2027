fname = input("Enter file name: ")
fh =   open(fname )

count = 0
total = 0.0

for line in fh:
    if not line.startswith("X-DSPAM-Confidence:"):
        continue
    
    count = count + 1
    pos = line.find(":")
    val = float(line[pos + 1:].strip())
    total = total + val

average = total / count
print("Average spam confidence:", average)

#why does use this code on AI Agents?
# This code can be useful for AI agents in several ways:
#1. **Data Extraction**: AI agents can use this code to extract numerical values from text data, which can be useful for tasks such as analyzing confidence scores, probabilities, or other metrics in datasets.
#2. **Text Processing**: The code demonstrates basic text processing techniques, such as finding specific characters, slicing strings, and converting text to numerical values. AI agents can leverage these techniques to preprocess text data before feeding it into machine learning models.
#3. **Data Cleaning**: By using `.strip()` to remove extra whitespace, AI   agents can ensure that the extracted numerical values are clean and ready for analysis, which is crucial for maintaining data quality in AI applications.   

# 1. Solicita el nombre de un archivo de texto y lo abre en modo lectura.
# 2. Recorre el archivo línea por línea ignorando las que no empiezan con
#    "X-DSPAM-Confidence:" mediante 'startswith()' y 'continue' dentro de un bucle 'for' condicionado.
# 3. En las líneas válidas, ubica los dos puntos con 'find(":")', extrae el texto
#    restante mediante slicing '[pos + 1:]', limpia espacios y saltos de línea
#    con '.strip()' y lo convierte a decimal con 'float()'.
# 4. Cuenta cuántas coincidencias hubo y suma sus valores para calcular e
#    imprimir el promedio final sin utilizar la función 'sum()'.