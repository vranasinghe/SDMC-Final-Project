# SDMC website

Website source for S&D Management Consultants, built from a customised Consen template with a dependency-free Node.js static generator.

## Run locally

Requires Node.js 18 or newer; tested with Node.js 24. No npm dependencies need installing.

```sh
cd sdmc
npm run build
npm run serve
```

Open http://localhost:8080/. The default build is a staging preview with indexing disabled. Consultation forms validate input but do not send requests while their endpoint is unconfigured.

## Project files

- `sdmc/src/`: page templates, shared components, JSON content, styles and website images.
- `sdmc/build/`: static generator and local preview server.
- `sdmc/tests/` and `sdmc/tools/`: validation and asset-processing tools.
- `docs/`: architecture, brand, content approvals and audit documentation.
- `consenbuyerfile/`: preserved original template resources used by the build.

Generated `sdmc/dist/`, local diagnostic screenshots and raw Lighthouse reports are excluded from new commits. Some audit documents reference local evidence files that are intentionally not included. Existing versioned diagnostic artifacts remain in the repository history.

See [the website README](sdmc/README.md) for production-build and validation commands. Publication requires the outstanding content, asset and service-scope approvals documented under `docs/`.
