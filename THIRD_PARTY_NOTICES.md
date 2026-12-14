# Third-party notices

The only bundled runtime dependency is **pdf-lib 1.17.1**, distributed under the MIT license. The unmodified upstream browser bundle is `public/vendor/pdf-lib-1.17.1.min.js`; its license is `public/vendor/pdf-lib-LICENSE.md`. Included upstream dependency notices remain in the bundle. SHA-256 is checked by `scripts/audit.mjs`.

Playwright 1.62.1 is a development-only browser verification dependency under Apache-2.0; it is not included in the deployed static output. Its dependencies and integrity values are pinned in `package-lock.json`.

The interface uses system fonts; no company fonts, brand asset, product graphic or document template is bundled. The project's own source has no granted reuse license. Third-party licenses remain in force.
