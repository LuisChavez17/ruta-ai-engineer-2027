-- ==========================================================
-- MÓDULO 3: Consultas de verificación (trackdb.sqlite)
-- ==========================================================

-- Unir 4 tablas (Track, Genre, Album, Artist) usando JOIN y llaves foráneas
SELECT Track.title, Artist.name, Album.title, Genre.name 
FROM Track JOIN Genre JOIN Album JOIN Artist 
ON Track.genre_id = Genre.id 
   AND Track.album_id = Album.id 
   AND Album.artist_id = Artist.id
ORDER BY Artist.name LIMIT 3;


-- ==========================================================
-- MÓDULO 4: Consultas Muchos a Muchos (rosterdb.sqlite)
-- ==========================================================

-- Cruzar User y Course a través de la tabla puente Member
SELECT User.name, Course.title, Member.role 
FROM User JOIN Member JOIN Course 
ON User.id = Member.user_id 
   AND Member.course_id = Course.id
ORDER BY User.name DESC, Course.title DESC, Member.role DESC LIMIT 2;

-- Generate a unique identifier for each user-course combination
SELECT 'XYZZY' || hex(User.name || Course.title || Member.role ) AS X FROM 
    User JOIN Member JOIN Course 
    ON User.id = Member.user_id AND Member.course_id = Course.id
    ORDER BY X LIMIT 1;