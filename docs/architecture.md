# Architecture / Architettura

New vanilla JavaScript ES modules, semantic HTML and CSS. `domain.js` holds the deterministic sample and pure domain operations; `app.js` renders the UI, validates explicit actions and generates downloads. No backend or database exists. The build copies only `public/` to `dist/`; it does not deploy tests, documentation or development packages.

Nuovi moduli JavaScript, HTML e CSS. `domain.js` gestisce campione e operazioni; `app.js` interfaccia e download. Non ci sono backend o database. La build copia soltanto `public/` in `dist/`.

```mermaid
flowchart LR
  Static[Static hosting] --> Browser[Browser]
  Browser --> UI[New UI module]
  UI --> Domain[Generic domain module]
  Domain --> Memory[Synthetic in-memory sample]
  UI --> PDF[MIT PDF library]
  PDF --> Download[Local download]
```

```mermaid
sequenceDiagram
  actor Visitor
  participant UI
  participant Model as In-memory sample
  Visitor->>UI: Review shortage
  Visitor->>UI: Run follow-up rule
  UI->>Model: Add or reopen task keyed by material
  Model-->>UI: Updated task list
  Visitor->>UI: Run the same rule again
  UI->>Model: Reuse the same task key
  Model-->>UI: No duplicate
```

Runtime CSP denies network connections, workers, embedded frames, objects and form submission. Dynamic values are escaped before HTML rendering. CSV fields that could start formulas are prefixed with an apostrophe. PDF text is drawn directly on new pages with standard fonts. Hosting access logs are separate from application state.
