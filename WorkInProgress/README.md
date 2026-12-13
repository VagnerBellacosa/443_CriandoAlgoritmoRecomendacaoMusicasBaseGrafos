# Music Graph Recommender | Bellacosa Mainframe

Projeto educacional para o desafio DIO: recomendação musical usando Neo4j e Cypher.

## Problema e arquitetura
Recomendar músicas ainda não curtidas, usando gostos de usuários semelhantes e afinidade por gênero e artista. Grafos tornam explícitos os caminhos que explicam a recomendação. O dataset é totalmente fictício: 5 usuários, 8 músicas, 4 artistas, 3 gêneros e 11 curtidas.

![Modelo](docs/schema.png)

## Algoritmo híbrido
`score = 3 × usuários semelhantes + 2 × gêneros em comum + artistas em comum`.
Um usuário semelhante compartilha pelo menos uma curtida com o alvo. Cada pessoa conta uma vez, mesmo que compartilhe várias músicas. Excluímos músicas já curtidas. Empates são resolvidos por popularidade e ID. Para usuários sem curtidas, popularidade oferece fallback. Usuários inexistentes retornam lista vazia. Pesos são heurísticos, não treinados.

## Execução local (Docker Compose e Python 3.10+)
Na raiz do projeto:
```sh
docker compose up -d
docker compose exec neo4j cypher-shell -u neo4j -p musicgraph-demo -f /scripts/01_schema.cypher
docker compose exec neo4j cypher-shell -u neo4j -p musicgraph-demo -f /scripts/02_load.cypher
python -m pip install -r requirements.txt
python src/recommender.py --user u1 --limit 5
```
Aguarde o banco iniciar antes da carga. Abra http://localhost:7474 e autentique com neo4j / musicgraph-demo. Senha exclusivamente de laboratório; se alterá-la, ajuste também os comandos e a variável NEO4J_PASSWORD. O volume mantém a senha inicial. A carga é repetível para o dataset fixo, mas não remove relações antigas se o CSV mudar.

No Browser, execute `:param user_id => 'u1'` e `:param limit => 5`, depois cole a consulta de `03_recommend.cypher`. Execute as instruções de `04_business.cypher` individualmente.

## Evidências e perguntas de negócio
- Quais músicas recomendar a Ana? Midnight Loop é a primeira, score 9.
- Quem compartilha gostos com Ana? Bruno e Carla.
- Qual gênero Ana prefere? Rock.
- Como explicar o resultado? Caminhos por curtidas em comum.

![Caminhos ilustrativos](evidence/paths.png)

O JSON em evidence é produzido pela implementação offline. O PNG é um diagrama gerado a partir do dataset, não captura do Neo4j Browser. Veja docs/evidencias.md para gerar capturas reais.

## Testes sem Neo4j
```sh
python -m unittest discover -s tests -v
python src/reference.py u1
```
A versão offline permite verificar a regra de ranking sem instalar o banco; não substitui testes de integração.

## Troubleshooting
- Connection refused: confira `docker compose ps` e `docker compose logs neo4j`.
- Erro de autenticação: confira senha e volume existente.
- Arquivo CSV ausente: confira montagem de data no diretório import.
- Consulta sem resultados: confira IDs, carga e parâmetros no Browser.
- Porta ocupada: libere 7474/7687 ou ajuste mapeamento e URI.
- Nunca apague volumes com dados reais. `docker compose down` preserva o volume.

## Limitações e evolução
Sem histórico temporal, avaliação de precisão real, personalização por contexto ou diversidade explícita. Próximos passos: avaliação com holdout, Jaccard, Graph Data Science e penalização por popularidade. O algoritmo atual usa Cypher puro e não exige GDS.

## Referências
- https://neo4j.com/docs/cypher-manual/5/clauses/load-csv/
- https://github.com/neo4j-graph-examples

Autor: Vagner Renato Bellacosa — projeto educacional DIO.
