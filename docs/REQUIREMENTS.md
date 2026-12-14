# Requirements / Requisiti

These are requirements for this personal demonstration, not an organization's specifications. / Requisiti del progetto personale, non specifiche aziendali.

| ID | Behavior / Comportamento | Acceptance / Criterio |
|---|---|---|
| FR-01 | Search and combine filters / Ricerca e filtri | Exact sample ID produces one result; a different stage excludes it |
| FR-02 | Explicit order edit / Modifica esplicita | Stage, priority and note change only on save; invalid values are rejected |
| FR-03 | Material readiness / Fabbisogno | Demand excludes ready orders; a validated simulated receipt reduces shortage |
| FR-04 | Follow-up automation / Automazione | Repeating the manual rule does not duplicate tasks; a continuing shortage can reopen its task |
| FR-05 | Local reports / Report locali | CSV safely quotes notes and neutralizes spreadsheet formulas; PDF is valid and marked synthetic |
| FR-06 | Reset / Ripristino | Initial stages, empty notes, stocks and two tasks are restored |
| NFR-01 | Isolation / Isolamento | No runtime network client; CSP connect-src none; zero external requests in tested paths |
| NFR-02 | Responsive and bilingual / Mobile e lingue | Seven views at 390/1440 px, IT/EN, without page-level horizontal overflow |
| NFR-03 | Provenance / Provenienza | No prior corporate source modules, assets, templates or media in the new snapshot; third-party PDF bundle matches upstream hash |

Tests do not establish legal ownership, absence of every possible vulnerability or behavior under every browser. / I test non certificano la titolarità legale né ogni possibile comportamento.
