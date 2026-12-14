# Personal case study / Caso di studio personale

## English

**Context:** a fictional small operation coordinates generic physical-product requests. The design question is how a person can see the next action, check material readiness and hand a request to the next stage.

**Functional contribution:** define a small information model; distinguish overview, individual edits and material demand; express an explicitly triggered, idempotent follow-up rule; write acceptance checks and review the implementation. Coding is AI-assisted. This is a new personal exercise, not evidence of consulting work, client approval or employment responsibilities.

**Tradeoffs:** state remains in memory to avoid collecting visitor data; no real authentication, persistence or integration is simulated as production-ready. Stage changes are explicit and not automatically authorized by stock. A shortage task remains a human follow-up, not a purchase order. Quantities are synthetic; no monetary or business-outcome metrics are presented.

## Italiano

Un’attività immaginaria coordina richieste di prodotti generici. La domanda progettuale è come rendere leggibili azione successiva, fabbisogno e passaggio di consegne. Il contributo del portfolio riguarda modello informativo, requisiti verificabili, processo, regola idempotente e revisione dell’implementazione assistita dall’AI.

Lo stato in memoria evita la raccolta di dati dei visitatori. Una fase non viene autorizzata automaticamente dai materiali; un’attività generata non è un ordine di acquisto. Non si dichiarano lavoro per un cliente, approvazioni, risultati economici o benefici misurati.

```mermaid
flowchart LR
  A[Review fictional request] --> B[Check sample materials]
  B --> C{Shortage?}
  C -->|Yes| D[Explicitly create follow-up]
  D --> E[Human review or simulated receipt]
  E --> B
  C -->|No| F[Explicit stage change]
  F --> G[Local PDF or CSV summary]
```
