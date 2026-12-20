import sqlite3

# 1. Conexión a la base de datos SQLite (si no existe, se crea automáticamente)
conn = sqlite3.connect('trackdb.sqlite')
cur = conn.cursor() # creamos un cursor para ejecutar comandos SQL

# 2. Limpieza y creación de las 4 tablas normalizadas (en inglés)
# Borramos las tablas previas si existen para evitar duplicados al probar varias veces
cur.executescript('''
DROP TABLE IF EXISTS Artist;
DROP TABLE IF EXISTS Genre;
DROP TABLE IF EXISTS Album;
DROP TABLE IF EXISTS Track;

CREATE TABLE Artist (
    id  INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
    name    TEXT UNIQUE
);

CREATE TABLE Genre (
    id  INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
    name    TEXT UNIQUE
);

CREATE TABLE Album (
    id  INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
    artist_id  INTEGER,
    title   TEXT UNIQUE
);

CREATE TABLE Track (
    id  INTEGER NOT NULL PRIMARY KEY 
        AUTOINCREMENT UNIQUE,
    title TEXT  UNIQUE,
    album_id  INTEGER,
    genre_id  INTEGER,
    len INTEGER, rating INTEGER, count INTEGER
);
''')

# 3. Abrimos el archivo CSV proporcionado por Coursera
handle = open('tracks.csv')

# Estructura de cada línea en tracks.csv (7 columnas separadas por coma):
# [0]Name, [1]Artist, [2]Album, [3]Count, [4]Rating, [5]Length, [6]Genre

for line in handle:
    line = line.strip()
    pieces = line.split(',')
    
    # Validamos que la fila tenga las 7 columnas completas; si no, la saltamos
    if len(pieces) < 7 : continue

    name = pieces[0]
    artist = pieces[1]
    album = pieces[2]
    count = pieces[3]
    rating = pieces[4]
    length = pieces[5]
    genre = pieces[6]

    print(name, artist, album, count, rating, length, genre)

    # 4. Insertamos el Artista (si ya existe, OR IGNORE evita error por UNIQUE)
    cur.execute('''INSERT OR IGNORE INTO Artist (name) 
        VALUES ( ? )''', ( artist, ) )
    cur.execute('SELECT id FROM Artist WHERE name = ? ', (artist, ))
    artist_id = cur.fetchone()[0]

    # 5. Insertamos el Género (esta es la parte nueva agregada al código base)
    cur.execute('''INSERT OR IGNORE INTO Genre (name) 
        VALUES ( ? )''', ( genre, ) )
    cur.execute('SELECT id FROM Genre WHERE name = ? ', (genre, ))
    genre_id = cur.fetchone()[0]

    # 6. Insertamos el Álbum enlazando su llave foránea (artist_id)
    cur.execute('''INSERT OR IGNORE INTO Album (title, artist_id) 
        VALUES ( ?, ? )''', ( album, artist_id ) )
    cur.execute('SELECT id FROM Album WHERE title = ? ', (album, ))
    album_id = cur.fetchone()[0]

    # 7. Insertamos la Pista (Track) enlazando album_id y genre_id
    cur.execute('''INSERT OR REPLACE INTO Track
        (title, album_id, genre_id, len, rating, count) 
        VALUES ( ?, ?, ?, ?, ?, ? )''', 
        ( name, album_id, genre_id, length, rating, count ) )

    # Guardamos los cambios en el archivo .sqlite
    conn.commit()

# # why does use this code on AI Agents?
# This code can be useful for AI agents in several ways:
# 1. **Data Storage and Retrieval**: AI agents can use this code to store   and retrieve structured data in a relational database format, allowing for efficient querying and analysis of large datasets.
# 2. **Data Normalization**: The code demonstrates how to normalize data into separate      tables (Artist, Genre, Album, Track), which can help AI agents manage and analyze data more effectively by reducing redundancy and improving data integrity.        
# 3. **Data Integration**: AI agents can use this code to integrate data from various sources (e.g., CSV files) into a centralized database, enabling them to combine and analyze data from multiple datasets.      
# 4. **Data Analysis and Reporting**: By storing data in a structured database, AI agents can perform complex queries and generate reports based on the stored data, facilitating insights and decision-making processes.   
# 5. **Machine Learning and AI Model Training**: The structured data stored in the database can be used to train machine learning models, allowing AI agents to learn from historical data and make predictions or recommendations based on patterns and trends.    
# 6. **Data Validation and Quality Control**: AI agents can use this code to validate the integrity and quality of the data being stored in the database, ensuring that the information they work with is accurate and reliable.        
# 7. **Scalability and Performance Optimization**: By using a relational database, AI agents can efficiently manage and scale their data storage and retrieval processes, optimizing performance for large datasets and complex queries.    
# 8. **Data Security and Access Control**: AI agents can implement security measures and access controls on the database, ensuring that sensitive data is protected and only accessible to authorized users or processes.