# website

Static site for this study, built with Vite and TypeScript. build/project_data.py projects results/extension/summary.json and claims.json into public/data.json; build/check_projection.py checks that projection; tools/check_export.py checks an exported comparison file. UI-SPEC.md holds the design, palette.json the colour pairs.

    npm ci
    npm run build      # writes dist/
    npm run check
    npm run preview    # serves on 127.0.0.1

SITE_BASE sets the path the host serves the site under (default `./`).
