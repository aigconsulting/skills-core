# skills-core

Elementi condivisi tra i repo di skill AIGConsulting.

## Contenuto
- [status-vocabulary.md](status-vocabulary.md) · [status-vocabulary.json](status-vocabulary.json): vocabolario comune di **stati** (10) ed **esiti** (4), con la mappa di migrazione delle sigle esistenti. **Bozza 0.1.0, non approvata.**
- `scripts/check_status_vocabulary.py`: report delle sigle obsolete in un repo. Non modifica file; con `--strict` esce con errore se ne trova.

## Uso
```bash
python3 scripts/check_status_vocabulary.py /percorso/del/repo
```

## Test
`python3 -m unittest discover -s tests -v` (CI su push e pull request).

## Adozione
Ogni repo può copiare una versione fissata del JSON (commit o tag) senza dipendenze a runtime. Le sostituzioni segnalate come "revisione semantica" vanno decise caso per caso, non con find-and-replace.

## Limiti
Il controllo riconosce solo le sigle obsolete elencate nella mappa: non verifica che uno stato sia usato correttamente.
