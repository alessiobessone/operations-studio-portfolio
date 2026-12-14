# Operations Studio — Alessio Bessone

**Business Analysis · Operations Management · Process Automation**

Progetto personale indipendente: una nuova applicazione browser per illustrare coordinamento di richieste, disponibilità dei materiali e automazione esplicita dei follow-up. Clienti, prodotti, quantità e date sono inventati. Non vengono dichiarati affiliazioni, approvazioni di clienti o risultati aziendali misurati.

[English](README.md) · [Caso di studio](docs/CASE-STUDY.md) · [Requisiti](docs/REQUIREMENTS.md) · [Architettura](docs/ARCHITECTURE.md) · [Verifiche](docs/VERIFICATION.md)

![Panoramica desktop](docs/media/overview-1440.png)

[Panoramica mobile](docs/media/overview-390.png) · [Flusso di lavoro](docs/media/workflow-1440.png) · [Video guidato](docs/media/portfolio-demo.webm)

## Funzioni verificabili

- Ricerca e filtri su 18 ordini sintetici; modifica di fase, priorità e nota temporanea.
- Cinque fasi generiche e fabbisogno materiali calcolato sul campione.
- Ricevimenti simulati e generazione di una sola attività per ciascuna carenza, senza duplicati.
- Completamento attività, esportazioni PDF/CSV originali e ripristino del campione.
- Interfaccia italiana e inglese.

Il progetto dimostra queste funzioni, senza attribuirle a un’azienda reale. Non contiene prezzi, fatturato o dichiarazioni di risparmio di tempo o aumento della produttività.

## Avvio

Node.js 24. Avvio e build non richiedono installazione di pacchetti.

```sh
npm start
# http://127.0.0.1:4173
npm test
npm run audit
npm run build
```

Per i test browser occorrono `npm ci` e Chromium/FFmpeg di Playwright. Avviare il server, poi `npm run test:browser`. `npm run record` registra il percorso guidato senza audio. GitHub Actions esegue test, audit, build e verifica desktop/mobile.

## Perimetro e contributo

Alessio Bessone presenta impostazione funzionale, requisiti, scelte di processo e implementazione verificabile come portfolio personale, con programmazione assistita dall’AI. Non si dichiarano qualifiche lavorative, paternità umana esclusiva, interviste o consegne a un cliente. L’applicazione è stata scritta nuovamente per questa dimostrazione generica. Lo snapshot non include loghi aziendali, cataloghi di prodotti, sorgenti operativi, modelli documentali o media precedenti. I PDF sono disegnati da zero e l’icona geometrica è originale del progetto.

Le modifiche restano in memoria nel browser. Ricaricamento e ripristino ricreano il campione. Non inserire dati reali. Non ci sono backend, account, database, tracker, invio email o integrazioni. La CSP blocca le connessioni di rete del runtime (`connect-src 'none'`); l’hosting distribuisce file statici e può mantenere i suoi normali log di accesso.

Codice visibile per consultazione del portfolio, senza concessione di una licenza di riuso del progetto. La libreria PDF MIT mantiene le [attribuzioni](THIRD_PARTY_NOTICES.md). Riscrittura e controlli tecnici riducono l’esposizione, ma non costituiscono una garanzia legale sui diritti. [Limiti di pubblicazione](docs/PUBLICATION.md).
