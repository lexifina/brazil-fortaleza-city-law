# brazil-fortaleza-city-law (gitlaw-scraper-dell, 2026-10-31)

Private. Municipal tier. Source: Câmara Municipal de Fortaleza SAPL (sapl.fortaleza.ce.leg.br): robots `*`
Crawl-delay 60 (kept 61 s), no AI rule; no terms; no challenge. legislacao.fortaleza.ce.gov.br: connection reset.
- LOM = norma 5257, Texto Articulado 44: 26 /ta/44/text/vigencia/ views + the norma page (text in force from
  2025-06-30, Emenda 25). parse.py -> 27 versions (changes + credits per Emenda; 2021-08-27 period names no act ->
  uncredited). check_letters.py (regex over div.dptt blocks) 0 mismatches.
- Fetched by fetch.py (PID 12952, stopped by me after 4 views) then world-law/br_sapl_multi.py (PID 50604).
- 2026-10-31T18:52:36Z: repo created (scaffold 6767e49), 10-lei-organica PUBLISHed.
- Next: Leis (tipo 1 LEI, 2 LCP) via the API; at 61 s a request only a few per hour.
- 2026-10-31T20:10:44Z: FIX: earlier published versions carried SAPL's 'Inclusão feita pelo ...' notes and bloco_alteracao text; parser + check fixed, rebuilt, PUBLISH rewritten (autopush replaces main).
