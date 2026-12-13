// Carga idempotente de nós e relacionamentos.
LOAD CSV WITH HEADERS FROM 'file:///users.csv' AS r MERGE (n:User {id:r.id}) SET n.name=r.name;
LOAD CSV WITH HEADERS FROM 'file:///artists.csv' AS r MERGE (n:Artist {id:r.id}) SET n.name=r.name;
LOAD CSV WITH HEADERS FROM 'file:///genres.csv' AS r MERGE (n:Genre {id:r.id}) SET n.name=r.name;
LOAD CSV WITH HEADERS FROM 'file:///tracks.csv' AS r
MATCH (a:Artist {id:r.artist_id}), (g:Genre {id:r.genre_id})
MERGE (t:Track {id:r.id}) SET t.title=r.title
MERGE (t)-[:PERFORMED_BY]->(a) MERGE (t)-[:IN_GENRE]->(g);
LOAD CSV WITH HEADERS FROM 'file:///likes.csv' AS r
MATCH (u:User {id:r.user_id}), (t:Track {id:r.track_id}) MERGE (u)-[:LIKES]->(t);
