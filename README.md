# skills-core

Elementi condivisi tra i repo di skill AIGConsulting.

## Contenuto
- [status-vocabulary.md](status-vocabulary.md) · [status-vocabulary.json](status-vocabulary.json): vocabolario comune di **stati** (10) ed **esiti** (4), con la mappa di migrazione delle sigle esistenti. **Bozza 0.2.0, non approvata.**
- [overlap-matrix.md](overlap-matrix.md): matrice delle sovrapposizioni tra i 15 repo di skill, con la skill di riferimento proposta per ogni caso. **Bozza, non approvata.**
- `scripts/check_status_vocabulary.py`: report delle sigle obsolete in un repo. Non modifica file; con `--strict` esce con errore se ne trova.

## Uso
```bash
python3 scripts/check_status_vocabulary.py /percorso/del/repo
```

## Test
`python3 -m unittest discover -s tests -v` (CI su push e pull request).

## Eccezioni dichiarate
Un repo può dichiarare le occorrenze volutamente mantenute in `.status-vocabulary-ignore.json` nella propria radice:
```json
{"exceptions": [
  {"token": "NON_VERIFICATO", "path": "core/*.json", "reason": "Valore dati condiviso con un altro repo"}
]}
```
`path` è un glob relativo alla radice del repo; `token` è facoltativo; `reason` è obbligatorio. Un'eccezione che non corrisponde più a nulla è segnalata come inutilizzata e fa fallire `--strict`, così l'elenco non invecchia.

## Adozione
Ogni repo può copiare una versione fissata del JSON (commit o tag) senza dipendenze a runtime. Le sostituzioni segnalate come "revisione semantica" vanno decise caso per caso, non con find-and-replace.

## Limiti
Il controllo riconosce solo le sigle obsolete elencate nella mappa: non verifica che uno stato sia usato correttamente.
