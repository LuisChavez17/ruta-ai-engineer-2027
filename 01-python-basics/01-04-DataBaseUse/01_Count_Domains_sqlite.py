import sqlite3

# 1. Conectar a la base de datos (se creará este archivo .sqlite en tu carpeta)
conn = sqlite3.connect('orgdb.sqlite')
cur = conn.cursor()

# 2. Limpiar tabla anterior si existe y crear la tabla Counts con dos columnas: org y count
cur.execute('DROP TABLE IF EXISTS Counts')
cur.execute('''
CREATE TABLE Counts (org TEXT, count INTEGER)''')

# 3. Pedir el archivo (usa mbox.txt por defecto si presionas Enter vacío)
fname = input('Enter file name: ')
if len(fname) < 1:
    fname = 'mbox.txt'

fh = open(fname)

for line in fh:
    if not line.startswith('From: '):
        continue
    pieces = line.split()
    email = pieces[1]
    # Extraemos el dominio después de la arroba '@'
    org = email.split('@')[1]
    
    # Buscamos si esa organización ya está registrada en la tabla
    cur.execute('SELECT count FROM Counts WHERE org = ? ', (org,))
    row = cur.fetchone() # Obtenemos la primera fila del resultado de la consulta
    
    if row is None:
        cur.execute('''INSERT INTO Counts (org, count)
                VALUES (?, 1)''', (org,))
    else:
        cur.execute('UPDATE Counts SET count = count + 1 WHERE org = ?',
                    (org,))

# 4. Guardamos todos los cambios de un solo golpe al terminar el ciclo (¡mucho más rápido!)
conn.commit()

# 5. Mostramos el Top 10 en consola para verificar
sqlstr = 'SELECT org, count FROM Counts ORDER BY count DESC LIMIT 10'

for row in cur.execute(sqlstr):
    print(str(row[0]), row[1])

cur.close()
