# Validation and integration boundaries / 検証・統合境界

## Stage gates

| Stage | Evidence to preserve | Reject if |
| --- | --- | --- |
| Scope | allowed references, engine/runtime versions, target platform, resolution, seed | unknown rights or uncontrolled tool access |
| Environment | a small level, same camera, navigation/route coverage, before/after screenshots | inaccessible route, broken collision or camera |
| Nature/material | deterministic seed, mesh counts, LOD tiers, GPU/CPU support, water/weather approximations | incompatible renderer, missing texture or unsupported hardware |
| Character | scale and coordinate system, bind pose, rig/clip provenance, front/side/back renders | clipping, wrong axes, lost animation, asset terms unknown |
| Physics | time step, contact tests, convergence or residuals where appropriate; record actual GPU adapter and precision | visible penetrations or unsupported solver treated as valid |
| Output | frame count, fps, dimensions, actual decode, visual review and timing traces | absent frames, flashing, broken geometry, undisclosed audio |

For performance comparisons fix the **same** camera, scene, resolution, seed, engine and GPU backend. Record p50/p95 frame time, CPU/GPU memory, dropped frames and errors; compare one component at a time. Do not extrapolate upstream numbers to user hardware. WebGPU access can depend on browser, GPU and secure context; WebGL fallback is not an equivalence proof.

Water visual rendering, procedural weather, animal animation and neural deformation are distinct tasks. No visual benchmark establishes scientific fluid/biomechanical accuracy. NeDO requires separate checks of solver and weights. Blender interchange tests should check geometry and actual material appearance, not only export existence.

## Safety, rights, and reproducibility

- Read pinned README and license; then review exact installable release, package lock, scripts, dependencies, asset rights and advisory status. GitHub license metadata is not a package license certification.
- Use isolated project folders, local-only service bindings, explicit read/write limits, and a disposable scene; no automatic downloads, installation, external model/API calls, remote service exposure or publishing.
- For Blender MCP, use typed tools and disable arbitrary execution where supported until individually reviewed. No cloud assets, tokens or remote connections are necessary for initial trials.
- Reference imagery, textures, model weights, avatars, recordings and bundled samples can have different rights and privacy requirements. Do not propagate personally identifying images or company files to an external service. Keep credits. The 3D Animator Lite skill is a link-only entry.
- Walzer is an audio sequencing candidate, not permission to obtain songs. Only original or authorized audio should be supplied. This kit contains no music, audio transcriptions, samples or generated audio.
- The planner is a selection checklist. A candidate being present does not imply integration, installation, compatibility, safety or benchmark validation.

## 日本語の最小検証

最初は一つのローカルシーンでカメラ・解像度・シードを固定。比較対象を一つずつ足し、fps単体ではなくフレーム時間p50/p95、メモリ、目視異常・欠落を記録する。WebGPUとWebGLは別評価。描画がきれいでも科学的な精度やファイル互換性は保証されない。物理は時間刻み・接触・貫通を別評価。素材・スキル・重み・音源のライセンスと外部通信を個別確認。
