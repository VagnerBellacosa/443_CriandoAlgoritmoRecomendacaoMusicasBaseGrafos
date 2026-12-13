"""Implementação de referência offline, sem dependências externas."""
import csv
from pathlib import Path
from collections import defaultdict
DATA = Path(__file__).resolve().parents[1] / 'data'
def read(name):
    with (DATA/name).open(encoding='utf-8') as f: return list(csv.DictReader(f))
def recommend(user, limit=5):
    users = {r['id'] for r in read('users.csv')}
    if user not in users: return []
    tracks = {r['id']:r for r in read('tracks.csv')}
    likes = defaultdict(set)
    for r in read('likes.csv'): likes[r['user_id']].add(r['track_id'])
    seen = likes[user]
    genres = {tracks[t]['genre_id'] for t in seen}
    artists = {tracks[t]['artist_id'] for t in seen}
    result = []
    for tid,t in tracks.items():
        if tid in seen: continue
        p = sum(bool(seen & liked) and tid in liked for uid,liked in likes.items() if uid != user)
        g = int(t['genre_id'] in genres)
        a = int(t['artist_id'] in artists)
        pop = sum(tid in liked for liked in likes.values())
        result.append(dict(id=tid,title=t['title'],peers=p,genres=g,artists=a,popularity=pop,score=3*p+2*g+a))
    return sorted(result,key=lambda r:(-r['score'],-r['popularity'],r['id']))[:limit]
if __name__ == '__main__':
    import json,sys
    print(json.dumps(recommend(sys.argv[1] if len(sys.argv)>1 else 'u1'),ensure_ascii=False,indent=2))
