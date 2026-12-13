# Roteiro de evidências reais
1. Inicie o banco e faça a carga pelo README.
2. Execute CALL db.schema.visualization() e capture o grafo.
3. Execute MATCH (u:User)-[r:LIKES]->(t:Track) RETURN u,r,t e capture a rede.
4. Configure os parâmetros e execute 03_recommend.cypher; capture a tabela.
5. Execute a consulta de caminhos em 04_business.cypher e capture a visualização.
6. Salve as capturas em evidence/ e acrescente os links no README.

Contagens esperadas: 20 nós e 27 relacionamentos. Valide com MATCH (n) RETURN count(n) e MATCH ()-[r]->() RETURN count(r).
Compare o JSON do CLI com evidence/recommendations-u1.json. Nenhuma captura do Browser é fornecida como se tivesse sido executada.
