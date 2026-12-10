# Vocabolario comune di stati ed esiti (bozza 0.4.0)

**Stato del documento: bozza proposta, non approvata.** Ricavata dall'uso reale nei repo di skill AIGConsulting: il nucleo coincide già con quello di eu-funding-skills. Fonte machine-readable: [status-vocabulary.json](status-vocabulary.json).

## Due assi distinti
1. **Stato** di ogni dato, fonte o affermazione.
2. **Esito** dell'intera esecuzione di una skill.

Non vanno mescolati: un output può essere PARZIALE perché alcuni dati sono MANCANTI.

## Stati
| Stato | Significato |
|---|---|
| VERIFICATO | Confermato su fonte primaria o evidenza datata consultata |
| DICHIARATO | Fornito dal richiedente o dal committente, non riscontrato |
| DA_CONFERMARE | Non ancora controllato: serve verifica prima dell'uso |
| NON_VERIFICABILE | Verifica tentata ma impossibile; **non** equivale a "nessuna modifica" |
| CONFLITTO_FONTI | Fonti in contrasto non risolto |
| IPOTESI | Assunzione di lavoro dichiarata |
| PROPOSTA | Suggerimento dell'agente, non approvato |
| DECISIONE_APPROVATA | Scelta approvata esplicitamente dal titolare |
| MANCANTE | Dato richiesto e assente |
| NON_APPLICABILE | Non pertinente, con motivazione |

Regole: uno stato non si eleva per inferenza (una PROPOSTA non diventa DECISIONE_APPROVATA perché l'utente non ha obiettato); un dato MANCANTE non vale zero; ogni stato diverso da VERIFICATO e NON_APPLICABILE va accompagnato dal dato o dalla fonte che lo risolverebbe.

## Esiti
COMPLETO · PARZIALE · BLOCCATO_DA_DATI · BLOCCATO_DA_FONTI.

Gli esiti di dominio (ad esempio PRECHECK_PARZIALE) restano ammessi se la skill li documenta e li mappa su uno canonico.

## Migrazione delle sigle esistenti
| Sigla attuale | Canonica | Tipo |
|---|---|---|
| DICHIARATA_DAL_RICHIEDENTE | DICHIARATO | automatica |
| BLOCCATA_DA_FONTI | BLOCCATO_DA_FONTI | automatica |
| NON_VERIFICATO / NON_VERIFICATA | NON_VERIFICABILE (prevalente) o DA_CONFERMARE | **revisione semantica**: nei repo migrati finora (design-italia, business-funding, eu-funding) significa quasi sempre "fonte o evidenza non reperibile" → NON_VERIFICABILE; usare DA_CONFERMARE solo per "non ancora controllato" |
| NON VERIFICATA / NON VERIFICATO (con spazio) | NON_VERIFICABILE o DA_CONFERMARE | revisione semantica (stesso criterio di NON_VERIFICATO) |
| DA_VERIFICARE | DA_CONFERMARE | **revisione semantica**: in alcuni validatori (tracker, pre-check) è un valore imposto dal codice, da migrare insieme al validatore |
| LACUNA_EVIDENZA | MANCANTE | revisione semantica |
| DATI_INSUFFICIENTI | BLOCCATO_DA_DATI o PARZIALE | revisione semantica |

Le sostituzioni "revisione semantica" non vanno fatte con un find-and-replace: vanno decise caso per caso, perché cambiano il significato.

## Controllo
`python3 scripts/check_status_vocabulary.py <cartella-repo>` elenca le sigle obsolete trovate (report). Con `--strict` esce con errore se ne trova: da attivare in CI di un repo solo dopo la sua migrazione.
