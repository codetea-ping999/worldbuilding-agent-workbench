# Worldbuilding Agent Workbench

A reviewed catalog of 16 worldbuilding tool candidates across environment design, nature, characters, and creative workflows. Connect a few suitable pieces rather than blindly installing all of them.

[日本語](README.ja.md) • [Detailed source catalog](docs/SOURCES.md) • [Acceptance gates](docs/VALIDATION.md) • [Cinematic lighting case study](docs/CINEMATIC_LIGHTING.md)

**Status:** public upstream metadata and pinned README inspection only. One original URL (scottstts/NeDO) returned 404; its same-owner NeDO-Web-Sim project is cataloged as a candidate, not a confirmed rename. No upstream software was installed, executed, downloaded as a package, or integrated. This repository redistributes no upstream implementation, model, clip, recording, skill or asset.

## Pipeline

```mermaid
flowchart LR
  A[Reference and scope] --> B[Walkable environment]
  B --> C[Terrain and materials]
  C --> D[Weather and nature]
  D --> E[Characters and motion]
  E --> F[Camera and output]
  F --> G[Independent review]
  G -->|specific correction| C
```

## Offline selection

Python 3.11+; standard library only. The tool lists metadata and offers non-executing, non-installing candidate plans.

```sh
python3 workbench.py validate
python3 workbench.py list --category nature
python3 workbench.py plan --profile browser-world
python3 workbench.py plan --profile cinematic
python3 workbench.py plan --profile deformation
python3 -m unittest discover -s tests -v
```

Source snapshots, including default-branch commit and latest non-prerelease GitHub release (where found), are in [sources.lock.json](sources.lock.json). A source snapshot is not a dependency lock or package attestation. Resolve exact package/release compatibility separately. No runtime or renderer benchmarks have been performed.

Our own code and documentation are MIT. Linked projects and all individual assets retain their own terms. In particular, the 3D Animator Lite skill has custom redistribution restrictions; link only. No third-party media is bundled.
