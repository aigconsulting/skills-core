# Matrice delle sovrapposizioni tra repo di skill (bozza)

**Stato: bozza proposta, non approvata.** Ricavata dalla lettura dei nomi e delle descrizioni (frontmatter) delle skill dei 15 repo, non dall'esecuzione né dalla lettura integrale di ogni SKILL.md: dove la sovrapposizione dipende dal corpo della skill è segnalato come «da verificare». Serve a decidere, caso per caso, chi è la skill di riferimento e chi deve rinviare, non a fondere o rimuovere skill.

## Come leggerla
- **Distinta**: stesso tema, perimetro diverso: basta un rinvio esplicito fra le due.
- **Parziale**: parte del perimetro coincide: va deciso quale skill è di riferimento.
- **Da verificare**: le descrizioni non bastano a decidere.
- Una skill di riferimento non cambia il suo comportamento: le altre indicano nel testo quando rinviare ad essa (e non duplicano le regole).

## 1. Finanziamenti d'impresa vs finanziamenti UE
| Tema | business-funding-skills | eu-funding-skills | Relazione |
|---|---|---|---|
| Ricerca opportunità | business-funding-opportunity-finder | eu-funding-call-finder, eu-funding-programme-finder | Distinta: nazionale/regionale/privato vs programmi e call UE |
| Classificazione strumenti | business-funding-classifier | eu-funding-hierarchy | Distinta (strumenti d'impresa vs gerarchia dei fondi UE) |
| Ammissibilità | business-funding-eligibility-checker | eu-funding-eligibility-checker | Parziale: stessa logica, fonti diverse. Riferimento per le fonti UE: eu-funding |
| Aiuti di Stato / cumulo | business-grants (cumulo, regime di aiuto) | eu-funding-state-aid-checker | **Parziale**: proporre eu-funding-state-aid-checker come riferimento |
| Progetto e domanda | business-project-designer, business-application-planner, business-application-drafter | eu-funding-project-designer, eu-funding-application-planner, eu-funding-proposal-drafter | Parziale: struttura analoga, requisiti diversi |
| Revisione e invio | business-application-reviewer, business-submission-checker | eu-funding-proposal-reviewer, eu-funding-submission-checker | Parziale |
| Dopo l'invio | business-post-submission-tracker | eu-funding-post-submission-tracker | Parziale (entrambe sola lettura) |
| Contratto di concessione | business-award-contract-manager | eu-funding-grant-agreement-manager | Distinta |
| Esecuzione e chiusura | business-execution-reporting, business-closure-obligations | eu-funding-reporting-manager, eu-funding-project-manager, eu-funding-closure-manager | Parziale |
| Confronto economico | business-funding-financial-comparator | eu-funding-financial-checker | Parziale; vedi anche cluster 4 |

## 2. Internazionalizzazione
| business-funding-skills | internationalization-skills | Relazione |
|---|---|---|
| business-internationalization (incentivi e finanziamenti all'export) | export-plan-designer, export-readiness-assessor, market-entry-strategist, export-compliance-navigator | Distinta: incentivi vs piano e conformità. Rinvio reciproco |

## 3. Venture capital e investor readiness
| business-funding-skills | venture-capital-skills | Relazione |
|---|---|---|
| business-venture-capital | vc-investor-scout | **Parziale**: scouting e verifica di mandato. Riferimento proposto: vc-investor-scout (ha validatore) |
| business-investment-readiness | vc-investment-readiness | Parziale |
| business-investment-due-diligence | vc-due-diligence-planner | Parziale |
| business-venture-capital (cap table) | vc-cap-table-simulator | Da verificare |

## 4. Analisi economico-finanziaria
| Tema | Skill | Relazione |
|---|---|---|
| Flussi di cassa e fabbisogno | financial-cash-management (financial-analysis), cash-flow-simulator (investment-simulation) | Parziale: analisi di liquidità aziendale vs simulazione per scenario di investimento |
| Piano economico-finanziario | financial-business-plan-designer, business-application-drafter (business plan) | Parziale: il piano finanziario dovrebbe rinviare a financial-business-plan-designer |
| Confronto di fonti di finanziamento | financing-scenario-comparator, business-funding-financial-comparator | **Parziale**: due confronti dello stesso tipo. Riferimento proposto: financing-scenario-comparator (calcolo); l'altra mantiene il solo lato normativo/ammissibilità |
| Analisi costi-benefici | eu-funding-cost-benefit-analysis, investment-return-analyzer, sensitivity-analyzer | Parziale: l'analisi UE dovrebbe usare il motore di investment-simulation per VAN/TIR |
| Sostenibilità del debito | financial-debt-sustainability, business-soft-loans | Distinta |

## 5. Rischio
| Skill | Relazione |
|---|---|
| eu-funding-risk-manager vs risk-management-skills (risk-identification, risk-assessment, ...) | **Parziale**: il rischio di progetto UE potrebbe usare le scale e il registro di risk-management-skills; rischi specifici dei bandi restano in eu-funding |
| ai-act-* (rischio AI Act) | Distinta: classificazione normativa, non gestione del rischio |

## 6. Innovazione, proprietà intellettuale, mercato
| Tema | Skill | Relazione |
|---|---|---|
| Bisogni | eu-funding-needs-assessment, innovation-needs-assessor | Parziale |
| Maturità tecnologica | eu-funding-innovation-assessment, innovation-technology-readiness | **Parziale**: TRL ha già un validatore; riferimento proposto: innovation-technology-readiness |
| Proprietà intellettuale | eu-funding-ipr-manager, intellectual-property-skills | Parziale: diritti sui risultati di progetto UE vs inventario e strategia IP |
| Replica e trasferimento | eu-funding-replication-scaling, innovation-transfer-strategist | Da verificare |
| Mercato e modello economico | eu-funding-business-model-designer, marketing-market-analyzer, international-market-analyzer | Da verificare |
| Mercato estero | international-market-analyzer, marketing-market-analyzer, marketing-competitive-analyzer | Parziale: stessa analisi, perimetro geografico diverso |

## 7. AI Act e GDPR
| Tema | ai-act-skills | GDPR-skills | Relazione |
|---|---|---|---|
| Valutazione d'impatto | ai-act-fria | gdpr-dpia | Parziale: il FRIA può integrarsi con la DPIA; le due analisi non si sostituiscono |
| Incidenti e violazioni | ai-act-monitoring-incidents | gdpr-breach | Distinta: obblighi e destinatari diversi, eventi in parte comuni |
| Misure tecniche | ai-act-high-risk-controls | gdpr-security | Parziale |
| Informazione agli interessati | ai-act-transparency | gdpr-notices | Parziale |
| Ruoli | ai-act-operator-roles | gdpr-scope-roles | Distinta (ruoli diversi, possono coesistere) |
| Disciplina italiana | ai-act-italy | gdpr-italy | Distinta |
| Governance | ai-act-governance | gdpr-dpo | Distinta |
| PA | ai-act-agid-pa | gdpr-italy (PA) | Da verificare |

## 8. Altro
- design-italia-skills: nessuna sovrapposizione rilevata con gli altri repo. Possibile punto di contatto: italia-ai-assistant-designer con ai-act-transparency (informazione sull'interazione con l'IA): da verificare.
- training-skills: nessuna sovrapposizione rilevata dalle descrizioni.
- eu-funding-data-management e gdpr-ropa: temi vicini (dati), perimetro diverso; da verificare solo se emergono duplicati.

## Prossimi passi proposti
1. Decidere il riferimento per i casi **Parziale** (in particolare: aiuti di Stato, confronto fonti di finanziamento, VC, TRL).
2. Aggiungere nelle skill non di riferimento una riga di rinvio («per X usa Y»), senza copiare regole.
3. Rieseguire la matrice dopo ogni nuovo repo o pilota; spostare le righe «Da verificare» dopo la lettura integrale.

## Limiti
Matrice a mano, su descrizioni: può sovrastimare sovrapposizioni dove i corpi differiscono e ignorarne dove le descrizioni sono generiche (ad esempio nei repo con descrizioni uniformi).
