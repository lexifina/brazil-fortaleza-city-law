"""Private (not published). Fetches the Lei Orgânica de Fortaleza from the Câmara Municipal's SAPL
(sapl.fortaleza.ce.leg.br): the norma page and every "vigência" view of its Texto Articulado (TA 44).

    python -X utf8 fetch.py

One process, one request at a time, >= 61 s apart (robots.txt: Crawl-delay: 60); cache .cache/sapl/raw.
"""
import re, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'world-law'))
from br_city_get import Host  # noqa: E402

BASE = 'https://sapl.fortaleza.ce.leg.br'
H = Host(HERE / '.cache' / 'sapl', 'sapl.fortaleza.ce.leg.br', delay=61)
H.last = time.time()

page = H.get(BASE + '/norma/5257').decode('utf-8', 'replace')
links = sorted(set(re.findall(r'href="(/ta/44/text/vigencia/[^"]+)"', page)))
print(len(links), 'vigencia views', flush=True)
for i, l in enumerate(links):
    H.get(BASE + l)
    print(i + 1, l, flush=True)
print('done', flush=True)
