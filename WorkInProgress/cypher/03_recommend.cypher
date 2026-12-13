MATCH (u:User {id:$user_id})
MATCH (t:Track)
WHERE NOT (u)-[:LIKES]->(t)
OPTIONAL MATCH (u)-[:LIKES]->(shared:Track)<-[:LIKES]-(peer:User)-[:LIKES]->(t)
WHERE peer <> u
WITH u,t,count(DISTINCT peer) AS peers
OPTIONAL MATCH (u)-[:LIKES]->(:Track)-[:IN_GENRE]->(g:Genre)<-[:IN_GENRE]-(t)
WITH u,t,peers,count(DISTINCT g) AS genres
OPTIONAL MATCH (u)-[:LIKES]->(:Track)-[:PERFORMED_BY]->(a:Artist)<-[:PERFORMED_BY]-(t)
WITH u,t,peers,genres,count(DISTINCT a) AS artists
OPTIONAL MATCH (fan:User)-[:LIKES]->(t)
WITH t,peers,genres,artists,count(DISTINCT fan) AS popularity
WITH t,peers,genres,artists,popularity,3*peers+2*genres+artists AS score
RETURN t.id AS id,t.title AS title,peers,genres,artists,popularity,score
ORDER BY score DESC,popularity DESC,id ASC LIMIT $limit;
