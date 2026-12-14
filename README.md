# Operations Studio — Alessio Bessone

**Business Analysis · Operations Management · Process Automation**

An independent personal portfolio project: a new browser application demonstrating generic request coordination, material readiness and explicit follow-up automation. All customers, products, quantities and dates are fictional. The project makes no claim of affiliation, customer endorsement or measured business outcomes.

[Italiano](README.it.md) · [Case study](docs/CASE-STUDY.md) · [Requirements](docs/REQUIREMENTS.md) · [Architecture](docs/ARCHITECTURE.md) · [Verification](docs/VERIFICATION.md)

![Desktop overview](docs/media/overview-1440.png)

[Mobile overview](docs/media/overview-390.png) · [Workflow](docs/media/workflow-1440.png) · [Guided video](docs/media/portfolio-demo.webm)

## What you can try

- Search and filter 18 synthetic orders; edit stage, priority and a temporary note.
- Inspect five generic workflow stages and a computed material plan.
- Simulate material receipts and generate one follow-up task per shortage without duplicates.
- Complete tasks, download original browser-generated PDF/CSV reports and reset the sample.
- Switch the interface between Italian and English.

These are implemented demonstration capabilities, not claims about a real organization. The sample contains no prices, revenue figures or claims of productivity improvement.

## Run and verify

Node.js 24. No package installation is needed to run or build the application.

```sh
npm start
# http://127.0.0.1:4173
npm test
npm run audit
npm run build
```

Browser checks require `npm ci` and Playwright's Chromium/FFmpeg. Start the server, then run `npm run test:browser`. `npm run record` creates the silent guided walkthrough. The GitHub Actions workflow runs tests, security checks, dependency audits, the static build and desktop/mobile verification.

## Scope and authorship

Alessio Bessone presents the functional framing, requirements, process choices and reviewable implementation as a personal portfolio, with AI-assisted coding. This repository does not establish an employment title, exclusive human authorship, stakeholder interviews or delivery to a client. The application was written anew for this generic demonstration. No company logo, product catalog, operational source tree, document template or prior screenshot/video is included in this snapshot. PDF pages are drawn from scratch; the geometric icon is original to this project.

Changes live only in browser memory. Reload or reset restores the deterministic sample. Do not enter real information. There is no backend, account, database, analytics tracker, email delivery or integration. The runtime CSP blocks network connections (`connect-src 'none'`). Hosting still serves static files and may keep its own standard access logs.

Source is visible for portfolio review. No project reuse license is granted. The bundled MIT-licensed PDF library retains its [notice](THIRD_PARTY_NOTICES.md). Technical checks and independent implementation are risk-reduction measures, not legal clearance or a guarantee about rights. See [publication boundaries](docs/PUBLICATION.md).
