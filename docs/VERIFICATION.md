# Verification — 14 December 2026

## English

This version replaces the earlier application with a new generic implementation. None of the previous operational source modules, logos, fonts, embedded templates, catalog drawings or screenshots/videos is part of the current application snapshot. It uses system fonts, a new geometric icon, 18 fictional generic-product orders and PDF pages drawn from scratch. The only reused runtime artifact is the unmodified public MIT-licensed pdf-lib dependency, verified by upstream SHA-256.

Local checks passed: seven domain/security tests; seven views at 1440×1000 and 390×844; Italian/English; explicit edit and reset; a receipt; repeatable follow-up generation without duplicates; task completion; HTML treated as text; CSV and valid PDF download; zero observed external requests, WebSockets, popups, script errors or CSP violations in the tested paths. Screenshots and the silent guided video were recorded anew from this application.

GitHub Actions repeats installation with a lockfile and lifecycle scripts disabled, Node tests, current-file/integrity audit, branch-history attribution audit, npm audits for development/runtime dependencies, build and Playwright verification. Actions are pinned to commits and use contents:read only. No deployment credential is used by CI. Check the actual release run before treating CI as passed.

History replacement removes old content from the advertised branch histories; it cannot erase server caches, old pull-request refs, copies already downloaded or third-party clones. A locally retained pre-cleanup backup is outside this public snapshot. The audit is a technical check, not legal clearance or a guarantee of risk elimination.

## Italiano

La nuova versione sostituisce l’applicazione precedente con codice e interfaccia generici nuovi. Non include moduli operativi, loghi, font, modelli incorporati, disegni di catalogo o media precedenti. L’unico artefatto runtime riutilizzato è una libreria pubblica MIT, verificata con hash upstream.

Superati localmente sette test e le prove browser sulle sette viste a 1440/390 px: lingue, modifica, ripristino, ricevimento, regola senza duplicati, completamento attività ed esportazioni. Nessuna richiesta esterna o violazione CSP osservata nei percorsi provati. I media sono nuovi.

La bonifica della cronologia riguarda i branch pubblicati; non garantisce la cancellazione di cache, vecchi riferimenti PR o copie di terzi. Una copia locale precedente resta fuori dallo snapshot pubblico. Non sono stati modificati ambienti, repository o database operativi. I controlli non costituiscono una valutazione legale della titolarità.
