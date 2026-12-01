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

# line.split(): Corta cada renglón por los espacios en blanco y lo convierte automáticamente en una lista de palabras limpias (sin el salto de línea \n al final).
# if word not in lst:: Revisa si la palabra ya existe en tu lista acumulada; si es nueva, la agrega con .append(word) para evitar duplicados.
# lst.append(word): Agrega la palabra a la lista si no estaba previamente.
# lst.sort(): Ordena la lista directamente en su lugar
# print(lst): Imprime la lista final de palabras únicas ordenadas alfabéticamente.