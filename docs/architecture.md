# Architecture / Architettura

```mermaid
flowchart TB
  U[Authenticated visitor / Visitatore autenticato] --> V[Vercel protection / Protezione Vercel]
  V --> S[Static demo / Demo statica]
  S --> UI[Management interface / Interfaccia gestionale]
  UI --> M[Browser memory / Memoria del browser]
  M --> D[Fictional dataset / Dati inventati]
  UI --> P[Local PDF generation / PDF locali]
  UI --> A[Local charts / Grafici locali]
  UI --> C[Simulated communications / Comunicazioni simulate]
```

The derived application is deployed separately from the public documentation repository. It has no application backend, operational database, mail gateway or active business integration. Libraries and fonts are bundled locally. Security headers restrict browser connections; a request guard rejects external destinations, API routes and mutation requests.

L’applicazione derivata è distribuita separatamente dal repository pubblico di documentazione. Non dispone di backend applicativo, database operativo, gateway email o integrazioni aziendali attive. Librerie e font sono locali. I controlli tecnici verificano l’isolamento osservato; non certificano la titolarità del codice.
