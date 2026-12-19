# Project documentation

Start with the [product requirements](prd/README.md) for the behavior you are changing. Follow the header link to its [technical design](tdd/README.md).

Hedonary uses the header fields from the Swift macOS app template's requirements and design outlines. This repository also puts the target version in the filename.

## Names

| Document | Path |
| --- | --- |
| PRD | `docs/prd/NNN-vX.Y.Z-topic.md` |
| TDD | `docs/tdd/vX.Y.Z-topic.md` |

`NNN` is a three-digit sequence that continues across versions. Check the PRD index before assigning the next number. `X.Y.Z` is the marketing version the document targets. The repository has no release yet, so the first version is `0.1.0`.

## Header

Use Markdown bullets for `Status`, `Version`, and the relationship fields. Resolve links relative to the document.

- A PRD links to its TDD under `Technical design`. The TDD links back under `Requirements`.
- A revision links to its predecessor with `Revises`. The predecessor links back with `Revised by`.
- `Proposed` means the document is waiting for review. `Accepted` means the acceptance criteria are in force. `Superseded` means a later document replaces it.

List each active document in its directory README with version, status, and scope. Write these documents in English.
