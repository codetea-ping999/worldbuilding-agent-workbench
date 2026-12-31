# Cinematic city: layered lighting research / 都市映像の階層ライティング

**Additional case study**, separate from the 16-source catalog and its CLI. This is a metadata/guide review, not a seventeenth executable integration or a benchmark. No upstream source, scripts, skill text, scene, assets, footage, sound or model weights have been copied, downloaded or executed here.

## Source / 固定出典

- Repository: [Prithvi-Web/cinematic-city-blender](https://github.com/Prithvi-Web/cinematic-city-blender)
- GitHub default branch `main`, commit `e507bb439a4e7f8b549265dad5738ed6b8b5b3d0`, observed 2026-12-30 UTC. [README at that commit](https://github.com/Prithvi-Web/cinematic-city-blender/blob/e507bb439a4e7f8b549265dad5738ed6b8b5b3d0/README.md).
- Latest non-prerelease GitHub Release observed: [v1.0](https://github.com/Prithvi-Web/cinematic-city-blender/releases/tag/v1.0), tag commit `8be2cb71f9438fa28f377849f571e9272701f9eb`, published 2026-12-16 UTC. This release metadata is not an execution, package validation or stability guarantee.
- [Chapter 0: setup and small first shot](https://github.com/Prithvi-Web/cinematic-city-blender/blob/e507bb439a4e7f8b549265dad5738ed6b8b5b3d0/docs/00-start-here.md), [Chapter 9: haze and grade](https://github.com/Prithvi-Web/cinematic-city-blender/blob/e507bb439a4e7f8b549265dad5738ed6b8b5b3d0/docs/09-haze-and-grade.md), [Chapter 14: failure lessons](https://github.com/Prithvi-Web/cinematic-city-blender/blob/e507bb439a4e7f8b549265dad5738ed6b8b5b3d0/docs/14-mistakes.md). For the technique of light separation, Chapter 9 is the primary reference; Chapter 0 provides context, prerequisites and a minimal first-shot route.
- [MIT license](https://github.com/Prithvi-Web/cinematic-city-blender/blob/e507bb439a4e7f8b549265dad5738ed6b8b5b3d0/LICENSE) covers upstream code as described in its README. The author credits CG artist Abrar Ahmed for original cinematic inspiration and describes a recreation of composition, street layout and camera motion. The author states no original footage was included and assets were built anew. That statement is not a blanket license for reproducing the reference work, likenesses, signs, brand elements, soundtrack or third-party assets. This workbench recommends original scenes and independently verified asset/material/music licenses, not reproducing the source film. Keep appropriate credit when referencing the research itself.

## Distinguish the numbers / 時間を分けて評価

All figures below are **author-reported**, from the pinned README/chapters. They are not our benchmark, GPU measurement, or guarantee on any other hardware. Author environment: MacBook Air M5 16 GB, Blender 5.3.1 on macOS; only this environment was reportedly tested. README requests Blender 5.3+, Python 3, numpy/scipy/OpenImageIO and FFmpeg; Chapter 0 notes Python 3.13 was used. Linux was anticipated but not tested, and the shell approach is not PowerShell compatible. Package and OS/toolchain compatibility require separate review.

| Phase | Author-reported result | Meaning / 解釈 |
|---|---|---|
| Project workflow | 13 modeling agents + 4 reviewers + 4 fixers | Total 21 roles, not measured parallel execution or guarantee of one-night production. 総数で同時稼働21体とは断定しない。 |
| Procedural city | 7,496,077 unique triangles, 5,454 objects, 15 modules, 1,311 people, 150 vehicles | Geometry/scene complexity, not render performance. |
| Material + geometry rebuild | Roughly 50 s for procedural textures, 45 s to assemble; headline about 90 s | Rounded subtotal ~95 s, excludes installation, planning, full render, separate steam simulation, editorial review and final export. ジオメトリ等の再生成で完成映像90秒ではない。 |
| Final shot | 10 s at 24 fps, 240 frames, 7680 × 3216 (wide 8K), Cycles 32 samples + OIDN | Author reports about 4 minutes/frame and 17.5 hours total. The rounded per-frame time need not multiply to exact wall time (240 × 4 min = 16 h). Do not infer a guaranteed 17.5-hour saving. |
| Memory during final shot | ~7 GB graphics memory, ~11 GB Blender total; ~17 GB observed peak | Distinct scopes; do not add these figures. On the 16 GB system the author calls memory tight. |
| Haze/grade iteration | Seconds per frame once dry render and required references exist | No new path-tracing pass for **look-only** changes, not a claim of seconds for rendering an entire city or the full finished film. |
| Failed render | First frame checked about 11 minutes after starting; missing textures after moving the scene; author reports 12 minutes lost | Inspect a representative rendered frame at native size before long batch work. |

The 90-second rebuild and 17.5-hour final render are separate stages of one author workflow. The saving applies to repeating the expensive render **only when** the post-processing layer alone is changed. Do not compare times from different stages/resolutions to derive a measured speedup.

## Architecture / レイヤー別の考え方

```mermaid
flowchart LR
    A[Original static scene + camera + sun] --> B[Dry render / linear EXR passes]
    A --> C[Sun-view depth reference]
    A --> D[Per-frame camera data]
    B --> E[Denoise using surface/albedo/normal evidence]
    C --> F[Separate camera-volume haze]
    D --> F
    B --> F
    E --> G[Composite layers]
    F --> G
    G --> H[Color grade / review]
    H -->|look only| F
    H -->|camera/sun/geometry change| A
```

- **Base scene:** model and material work produces a linear dry image and auxiliary data (albedo, normals and distance). Preserve these rather than converting the only copy into a graded display image. The author uses separate denoising and steam layers. Denoising is not physically accurate re-lighting and may remove detail; inspect edges and temporal continuity.
- **Lighting cache:** a depth image from the sun encodes static occlusion. A camera-aligned volumetric grid estimates which air samples see sunlight, their scattering and attenuation. It is combined in post with the dry render and then graded. This removes world-fog integration from the path-tracing pass; it is an approximate camera-space method, not a full volume transport solver. A static sun map can be reused for a static scene; the moving people and vehicles were explicitly excluded from the author's map to avoid flicker. Their volumetric shadows are therefore not represented. Camera data must be refreshed if the camera changes.
- **Look adjustments:** the source guide uses a separate `look.json` configuration. Changing only the fog/color appearance can reuse the appropriate base results. Changing camera, sun, scene models/materials or other dependencies invalidates relevant cached passes. Never silently reuse stale visibility, depth or camera data. Preserve original output, identify all cached inputs, and re-render affected layers rather than claiming the entire scene stays valid.
- **Noise and lighting:** the haze pass is deterministic-style post-processing rather than stochastic Cycles world-volume tracing, so the author reports it adds no path-tracing noise. It does not remove all image artifacts or noise from the base render; low depth quality, edge discontinuities and grid discretization can still be visible.

## Known failure modes / 限界と切り替え条件

| Limitation identified by author | Review implication |
|---|---|
| Near glass may reflect a distant tower without that tower's corresponding haze | Check reflection and refraction consistency separately. If important, use a physically appropriate renderer volume or separately reviewed hybrid technique. |
| Strong fog does not attenuate direct light on buildings or scatter energy into shade accurately | Thin daylight haze may be acceptable; dense fog requires comparison with full volume lighting. |
| Single depth value per pixel is insufficient for transparency, foliage edges, multi-layer steam | Inspect depth-edge halos, alpha and layer compositing. For important thin/transparent objects use an appropriate method/pass structure. |
| Approximate single scattering; no complete multiple scattering | Treat dense or physically complex volume shots as unsupported until independently validated. |
| Only sun and sky drive this fog estimate; no halos/beams from lamps, headlights, neon | Not a standalone night/interior lighting technique. Use local real volume lighting or full-volume comparison when point/area lights matter. |
| Moving occluders excluded from static sun map | Check their shadows and temporal consistency; re-evaluate the method if motion changes the effect. |

**Decision:** preserve a renderer-native volume option for reflective glass, dense fog, dynamic shadows and night lighting. Do not regard changing haze in post as a physically exact replacement for Cycles volume integration.

## Proposed small original experiment (not run) / 独自ミニ実験計画（未実施）

Use an original synthetic arrangement of generic blocks and a camera, with no real persons, identifiable artwork, existing city-shot recreation, downloaded music or assets. Select a supported isolated test environment and use a short, low-resolution preview first. Define acceptance thresholds before measurement; no numbers below have been measured. Compare a dry-plus-post approximation and renderer-native volume reference at the same image dimensions, frame range, scene, camera and stated quality settings; preserve both results and the exact software versions. Avoid comparing low-resolution post results with full-resolution native renders.

| Measure | Evidence to keep |
|---|---|
| Correctness of visible lighting | Start/middle/end full images and crops of shadow boundaries, glass/mirrors, foliage/alpha and light halos; human review of expected differences. |
| Temporal quality | Sequence review for flicker, moving-occluder discrepancies, jitter, optical/depth edges and denoiser detail loss. |
| Repeatability | Exact synthetic scene and configuration hashes, renderer/post versions, seeds if applicable, cached input hashes; repeat look-only update and verify base pass remains unchanged. |
| Compute and storage | Wall time for scene build, dry render, map/depth export, denoise, post, full export separately; peak RAM/GPU memory with scope and source, swap and artifact size; cold/warm-run distinction. |
| Re-edit benefit | Time only after valid base passes exist; compare same required look change to appropriate full-volume reference, not unrelated stages. Verify stale-cache rejection on camera/geometry/sun change. |
| QA/recovery | Check textures and material paths before batch; decode output frame count/duration/format; inspect actual frames, preserve recoverable intermediates, distinguish partial from complete. |

All proposed metrics are plans. No Blender invocation, GPU workload, generated material, scene render, visual QA or compatibility result was produced in this review. The catalog selection tool and 16 existing entries are unchanged.
