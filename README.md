# BrightMinds

A bilingual static microsite designed to explain an academic English and
technology tutoring offering to parents, and make it easy to request a
consultation. The project demonstrates a compact, responsive public website
without requiring a custom backend or a customer account.

[Public website demo](https://brightmindsparis.vercel.app/) ·
[Portfolio case study](https://syedtashfin.com/case-studies/brightminds-microsite)

[![Static site checks](https://github.com/SyedTashfin/Freelance-Teaching/actions/workflows/ci.yml/badge.svg)](https://github.com/SyedTashfin/Freelance-Teaching/actions/workflows/ci.yml)

## Implementation

- HTML, CSS and browser JavaScript modules; no application server.
- English/French UI text, structured section navigation, responsive layout and
  accessible controls.
- Contact and consultation links, form UI and optional voice introduction.
- Search metadata, sitemap, robots file and static deployment copy in `dist/`.

The repository demonstrates the design and implementation of a lead-generation
microsite. It does not contain validated conversion metrics, an operational
customer database, or evidence of current paid teaching availability. A language
selector and legal placeholders are not evidence of compliance.

## Run locally

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

Open [localhost:8000](http://127.0.0.1:8000). Some visual assets and Tailwind
are loaded from external sources; the core HTML and scripts are in this tree.
Do not submit a real contact request or payment when reviewing the demo.

## Verify

```bash
python3 scripts/verify_static.py
for file in assets/js/*.js; do node --check "$file"; done
```

CI checks local HTML references, section IDs, JavaScript syntax, and whether the
committed deployable assets match the source. It does not publish the site,
exercise contact or payment endpoints, or claim a full security or accessibility
audit. Existing public hosting is separate from this workflow.

## License

See [LICENSE](LICENSE).
