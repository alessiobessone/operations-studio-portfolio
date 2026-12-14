# Processes and requirements / Processi e requisiti

The following is a retrospective description of observable demo behavior, not an approved company specification. / Descrizione retrospettiva della demo, non specifica aziendale approvata.

```mermaid
flowchart LR
  A[Order / Ordine] --> B[Validation / Validazione]
  B --> C[Material readiness / Disponibilità]
  C --> D[Work queue / Coda di lavoro]
  D --> E[Assembly and packing / Montaggio e imballaggio]
  E --> F[Documents and review / Documenti e controllo]
  B --> G[Simulated communication / Comunicazione simulata]
```

| Area | Observable behavior / Comportamento | Demonstration / Dimostrazione |
| --- | --- | --- |
| Orders / Ordini | Search, filtering, detail editing / Ricerca, filtri, modifica scheda | Open and edit a fictional order / Aprire e modificare un ordine inventato |
| Materials / Materiali | Availability and readiness views / Disponibilità e preparazione | Inspect synthetic component needs / Consultare fabbisogni sintetici |
| Operations / Reparti | Work queues and assignment / Code di lavoro e assegnazioni | Navigate operational views / Consultare le viste operative |
| Communications / Comunicazioni | Drafts and simulated outcomes / Bozze ed esiti simulati | No real messages are sent / Nessun invio reale |
| Documents / Documenti | Local PDF generation / Generazione PDF locale | Assembly, kit, labels and frame sheet / Montaggio, kit, etichette e scheda telaio |
| Analysis / Analisi | Charts and filtered summaries / Grafici e riepiloghi filtrati | Results use invented records / Risultati basati su dati inventati |
| Isolation / Isolamento | No operational credentials or services / Nessun servizio o credenziale operativa | Fail-closed data layer and browser traffic checks / Blocco delle richieste operative e controllo del traffico |

Demo walkthrough: open the order list, search a fictional order, inspect its detail and material readiness, generate a PDF, inspect analytics, then reset the demo. This is a technical demonstration; it is not evidence that an operational activity or physical shipment occurred.
