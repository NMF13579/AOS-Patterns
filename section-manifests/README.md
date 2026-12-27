# Section Manifests

Place a filled manifest here when introducing a new repository section, pattern family, schema family, or advisory engine.

Recommended naming:
- `section-manifests/<section-id>.yaml`

Minimum expectation:
- copy `templates/new-section-manifest.template.yaml`
- fill it for the proposed section
- keep `section_identity.section_root` aligned with the top-level repository root being introduced

Soft gate behavior:
- the validator emits a `WARNING` when it detects a new section-like top-level root without a matching manifest in this directory;
- warnings do **not** fail the validator, but they make the omission visible in CLI and JSON output.

Example filled manifest:
- `section-manifests/obs-quality-gates.example.yaml`
