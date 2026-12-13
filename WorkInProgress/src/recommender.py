"""CLI Neo4j: recomendação híbrida parametrizada."""
import argparse, os, json
from pathlib import Path

def main():
    from neo4j import GraphDatabase
    parser = argparse.ArgumentParser()
    parser.add_argument('--user', default='u1')
    parser.add_argument('--limit', type=int, default=5)
    args = parser.parse_args()
    if not 1 <= args.limit <= 100:
        parser.error('limit deve estar entre 1 e 100')
    query = (Path(__file__).resolve().parents[1] / 'cypher/03_recommend.cypher').read_text().strip().rstrip(';')
    with GraphDatabase.driver(os.getenv('NEO4J_URI','bolt://localhost:7687'), auth=('neo4j',os.getenv('NEO4J_PASSWORD','musicgraph-demo'))) as driver:
        records, _, _ = driver.execute_query(query, user_id=args.user, limit=args.limit, database_='neo4j')
        print(json.dumps([r.data() for r in records], ensure_ascii=False, indent=2))
if __name__ == '__main__':
    main()
