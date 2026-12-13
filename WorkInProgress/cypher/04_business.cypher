// Quais são as músicas mais curtidas?
MATCH (t:Track) OPTIONAL MATCH (u:User)-[:LIKES]->(t) RETURN t.title AS title,count(u) AS likes ORDER BY likes DESC,title;
// Quais gêneros Ana prefere?
MATCH (:User {id:'u1'})-[:LIKES]->(t:Track)-[:IN_GENRE]->(g:Genre) RETURN g.name,count(t) AS likes ORDER BY likes DESC;
// Quais usuários compartilham gostos com Ana?
MATCH (:User {id:'u1'})-[:LIKES]->(t:Track)<-[:LIKES]-(v:User) WHERE v.id <> 'u1' RETURN v.name,count(DISTINCT t) AS common ORDER BY common DESC,v.name;
// Caminhos que justificam uma recomendação
MATCH p=(:User {id:'u1'})-[:LIKES]->(:Track)<-[:LIKES]-(:User)-[:LIKES]->(:Track {id:'t2'}) RETURN p;
// Modelo
CALL db.schema.visualization();
