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

# 1. Solicita el nombre de un archivo de texto y lo abre en modo lectura.
# 2. Recorre el archivo línea por línea ignorando las que no empiezan con
#    "X-DSPAM-Confidence:" mediante 'startswith()' y 'continue' dentro de un bucle 'for' condicionado.
# 3. En las líneas válidas, ubica los dos puntos con 'find(":")', extrae el texto
#    restante mediante slicing '[pos + 1:]', limpia espacios y saltos de línea
#    con '.strip()' y lo convierte a decimal con 'float()'.
# 4. Cuenta cuántas coincidencias hubo y suma sus valores para calcular e
#    imprimir el promedio final sin utilizar la función 'sum()'.