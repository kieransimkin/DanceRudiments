# Agent instructions for DanceRudiments

- Before completing any task or automation, record Blogworthiness: PASS or FAIL with a short reason and source evidence. For PASS, check current posts and pending drafts, and retain the angle and next action or exact delivery blocker. This assessment does not authorise private disclosure or public publication.
- Read README.md, docs/ and the binding examples. Check the native catalogue, integer-pip timing, compositions and the C++, Python, WASM and C# bindings before adding a pattern or adapter.
- Use the relevant existing capabilities as fully as the task warrants. Always look for a useful improvement to this tool. Fix a reusable gap here rather than copying its engine or carrying a private workaround; record why no change is justified when that is the result.
- Submit improvements as PRs to https://github.com/kieransimkin/DanceRudiments/pulls. Never leave a completed reusable improvement only in a local fork. Keep changes focused and preserve the tool's identity and compatibility contracts.
- Add relevant regression coverage, documentation and a reproducible example when behaviour changes. Use tools/release_version.py and tools/check_release_version.py. Run the native and relevant binding tests from .github/workflows/ before packaging.
- Keep the required authoring Python 3.9/3.13 matrix on Ubuntu 24.04 and Windows, with exact Linux/3.13 regeneration and portable checks elsewhere. Rigify acceptance retains its qualified Ubuntu 24.04 host and exact frozen-skeleton comparison. Qualify a host change separately; never loosen profile identity to clear a release.
- Run `python tools/check_package_docs.py` before packaging; every nested first-party `README.md` in the package input trees must retain the canonical author music link. Preserve third-party `sources/` attribution and keep the actual archive checks enabled.
- For Python packaging, read `docs/python-distributions.md`. Keep the CMake Python/Documentation components separate from C++ Development files, preserve sdist rebuild inputs and run the actual archive checks plus a fresh wheel consumer. Browser demo payloads belong to their separate release. Size and quota gates remain mandatory.
- All Python release stages use `packaging/python-size-budget.json`; the final gate requires its complete wheel count plus one sdist and the exact tag version. Policy changes need measured source/package evidence and documentation. A passing local size policy does not clear a PyPI project quota or authorise deletion of published artifacts.
- Keep credentials, account data, private media and rights records out of source, fixtures, logs and packages. Use synthetic fixtures or explicitly authorised public examples and preserve their provenance/licences.
- Use [CONTRIBUTING.md](CONTRIBUTING.md) for review. Maintainers publish accepted, validated improvements as a fresh matching GitHub release and verify configured registry destinations. Preserve existing tags and release assets; publication and deployment remain subject to applicable authorisation.
- Website: https://kieransimkin.co.uk/danceflow/

## Keep README documentation current

- Whenever a feature is added or changed, update the relevant README.md in the same change to reflect the resulting behaviour. This applies to every feature addition or modification, including APIs, commands, configuration, defaults, integrations and removals.
- Update affected feature descriptions, usage instructions, options, examples and limitations. For tools or packages with their own README.md, update that README as well as the repository README when its overview or usage is affected.
- Check the README against the implemented and verified behaviour before committing, opening or merging a PR, publishing a release or handing off the work. A feature change is incomplete until its README documentation is current; a changelog or other documentation does not replace this requirement.

## Released viewers and coordinated CI/CD

- Read [docs/released-viewers.md](docs/released-viewers.md) before changing dependency, build or release behaviour. The sibling layout is `DanceRudiments/`, `react-timeline-sequence/`, and `stemlab/` under one parent.
- Release the two companions first (React Timeline Sequence, then DanceRudiments), verify their configured publication workflows and public registries, then synchronize/rebuild/test/release StemLab. A merge or tag alone is not a verified release.
- StemLab must target the **latest stable official releases**. No unreleased main commit, mutable development override, local `file:` archive or vendor package may substitute for a missing release. Latest is resolved before the build and locked to exact published versions, release commits and registry hashes for that run; fail visibly on stale or incompatible dependencies rather than falling back silently.
- Use the canonical `stemlab/scripts/Release-DanceFlow.ps1` coordinator from the shared parent directory. Preview first; `-Execute` explicitly performs scoped commits, normal pushes and fresh tags; `-Resume` must preserve source identities and existing tags/assets. Never force-push, move release tags, commit unrelated work, bypass failed checks or change approvals/protections/credentials to manufacture a pass.
- Long release waits must report the current phase, bounded retry attempt, elapsed time or timeout, and safe failure diagnostics before sleeping. Separate upload from registry verification in CI; never log credentials or weaken exact payload/source checks. Keep machine-readable CLI stdout separate from progress on stderr.
- Update this repository's README.md and AGENTS.md in the same change whenever release policy, dependency rules, automation, commands, controls or validation change. Keep relevant package/feature READMEs current too. A separate guide or changelog does not replace the root README update.
- Preserve the master-plus-drums/percussion beat-routing contract, 64-pips-per-beat native recording clock, per-dimension bars and combined waveform/spectrogram lanes. New UI features must be supplied by released shared APIs and genuinely rebuilt frontend assets, not copied engines or marker strings.
- Distinguish source CI, package publication, full-song inference, browser/audio QA, artifact packaging, actual Pages deployment and live URL/audio verification. Keep all four Arcadians pages together; do not report unexecuted, skipped or older-commit checks as success. CI playback evidence is not subjective listening QA.

## Full ecosystem and release preflight

Before every new workflow run, check the latest stable official release and observe the actual runtime used by the job. Follow [the shared preflight](https://github.com/kieransimkin/DanceFlow/blob/main/docs/workflows/release-preflight.md) and this project's [people-and-agent guide](docs/ECOSYSTEM.md). Review the complete relevant capability inventory rather than only a familiar command. Consider every DanceFlow component against the actual task; use and compose all applicable supported capabilities, and improve a concrete reusable gap in its canonical repository. Record why existing capabilities suffice when no change is justified. No catalogue checklist expands the task, authorises model downloads/training, or proves integration. Preserve exact source/package identity, clocks, model-local storage, privacy, costs, immutable releases and separate deployment gates.

## Release mesh demos and Pages

- Read `docs/release-demo.md` and `docs/mesh-demos.md` before changing demo builds or deployment. Keep the root native visualizer and `meshes/` gallery together in `dist/pages`. `demo-release.yml` is the sole Pages publisher; main/PR `visualizer.yml` runs remain artifact-only and must not erase a released mesh route.
- Build from the exact validated tag and commit. Use tag pushes or manual dispatch for an existing compatible published tag; do not depend on a `release.published` event created with `GITHUB_TOKEN`. Old tags without the gallery cannot be retrofitted, moved or overwritten.
- Retain the `DANCERUDIMENTS_PAGES_ENABLED == 'true'` guard, `github-pages` environment, approvals and protections. Read Pages configuration without enabling or changing it. Only the latest stable official release may deploy, with a second latest-release check after waiting for the shared deployment concurrency slot. Older-tag attachment builds must report a Pages skip accurately.
- A `main` branch deployment rule does not authorize version tags. If the environment rejects a tag, report the exact annotation and request the maintainer's explicit tag-rule authorization; do not bypass it. Once authorized, retry the failed deployment from the same run while its artifact remains available. Do not rebuild or overwrite completed release attachments to recover a deployment-only failure.
- Keep original mesh geometry separate from captured source motion. The selected two-source builder may download only its explicitly requested, pinned files and must retain CMU/converter terms, hashes, units, axes and unverified musical timing. Optional motion files must remain outside the default catalogue and base package artifacts.
- Run `npm test`, `test_mesh_demo_assets.py`, `test_release_pages.py`, the existing native visualizer/MIDI browser gates, and `tools/test_mesh_demo_browser.py` for the complete site before sealing release assets. Preserve the shared native 64-pip sampler, exact profile bindings, lazy scene loading and resource disposal. A `--gallery-only` receipt is local evidence and cannot seal a complete release site.
- Bind browser evidence to every packaged site file and the exact release identity. Keep archives outside the Pages tree. Existing release assets are immutable: compare every collision before upload, retain identical bytes and refuse changed assets; never use `--clobber` for demo releases.
- Distinguish source tests, browser QA, sealed artifacts, attachment verification, actual Pages deployment and live route/asset verification. Check hosted precompressed motion bytes without HTTP content decoding. Do not report a successful main preview or older-commit deployment as a verified mesh release.

## Rigify motion validation

For rig-motion changes, read `docs/rig-motion.md`, `docs/rigify-catalogue.md` and
`docs/motion-sources.md`. Keep native 64-pip playback and the existing normalized
Recording contract; do not introduce another live sampler. Preserve each saved
profile's numbered channels and fingerprint. Regenerate built-in profiles only
with the explicitly pinned Blender/Rigify source, and label contextual components
and custom rigs accurately. Run the `test_motion*.py` and `test_rig*.py` suites
and `tools/test_blender_rigify_bridge.py` in the pinned `bpy` environment for
Blender-facing changes. For interchange changes, also run
`tools/test_blender_motion_imports.py --output-dir .cache/blender-imports`.
The `Rigify motion` workflow supplies that optional
integration gate. Use synthetic fixtures; research catalogue entries do not
authorize downloading or bundling third-party motion, models or media.

## Source-world evidence, corrected loops and timing review

Read `docs/source-motion-completion.md`, `docs/world-motion-analysis.md`,
`docs/loop-repair.md` and `docs/song-loop-preview.md` for analysis changes. Use
the canonical offline world evaluator; do not add another FK implementation to
review tools or a second live sampler. World evidence must bind to the exact
capture bytes, saved profile and original timestamps. Preserve family lineage,
tempo ambiguity and explicit abstention.

Keep corrected loop derivatives separate from raw sources/candidates. Before
exporting numerical seam success, verify the final annotated compiled payload,
all decoded rows, half-open native extent, wrap tangent and available contact
constraints. Native parity failure aborts the action. Missing contacts and human
musical/skin/seam review are separate from numerical success. Timing revisions
must retain exact report/source hashes and never bridge missing source coverage.

Run `python -m pytest` for the affected source, world, loop, rig and motion
suites, including `test_source_motion_completion.py` and
`test_song_alignment_review.py`; function-style tests must not be hidden by
unittest-only discovery. Run `npm test`, the source song-preview browser gate,
and Kandi's `--finished-motion`/`--repair-report` browser checks for review UI
changes. Use a project-owned fresh `NUMBA_CACHE_DIR` for audio preview jobs.
The source integration workflow may pin an exact companion feature commit for
tests; publish that commit before starting dependent remote CI. This exception
does not change release dependencies or authorise deployment.

### Explicit loop review and promotion

Read `docs/loop-review.md` for changes to saved selections, the local authoring
workspace or reviewed optional packages. Reuse `compile_repaired_loop` for both
automatic proposals and explicit boundaries, and keep all live samples in the
existing native player. Timing revisions bind the original capture bytes;
visual review separately binds the exact corrected motion, target assets, saved
calibration and retarget implementation. A boundary/beat/timing/target change
must invalidate prior acceptance. Preserve drafts, immutable revisions and
optimistic write conflicts. Automated test workspaces and exported fixtures
must never claim human musical/visual approval.
Use process-lifetime file locking for workspace mutations, so interruption
releases the lock without deleting or stealing another writer's lock file.

Keep the local server on loopback, with capability headers, origin/host checks,
port-specific asset cookies, bounded JSON and an explicit asset allowlist. Do
not expose arbitrary paths/commands or change the public gallery's pinned scene
policy. Validate portable source rest transforms with the canonical world
evaluator before preparing a scene; do not guess bone maps or calibration poses.

Run the loop-review Python/workspace suites, the shared timing/Kandi JS tests and
`tools/test_loop_review_browser.py` on an automated-test workspace for relevant
changes. Verify package ZIP/reload/native parity and stale-review rejection.
The broad authoring CI installs its optional authoring dependencies after the
base-wheel smoke check and uses pytest. Source dependency pins must be available
on the official remote. PyPI publication checks out the exact source before
size validation; an external project-quota failure must remain visible and must
not trigger deletion or replacement of immutable releases.

The source-first workflow installs the exact npm dependencies and requires
Python/JavaScript portable-rig parity. Build its full-character fixture with
`tools/build_loop_review_test_fixture.py`, using synthetic motion, WAV and timing
annotations with the checked-in Kandi assets. Upload receipts, screenshots and
the explicitly test-only package; do not upload the full workspace or real
source/audio assets as part of that fixture's evidence.

## Private collection auditions

Read `docs/song-loop-preview.md` before changing collection previews. Reuse the
existing StemLab matcher, world-motion envelopes and native Kandi sampler; do not
copy a timing, FK or motion engine. Keep the public two-scene gallery pinned.
Collection skin playback requires an explicit local build mode, exact original
source/profile hashes, a declared calibration frame and the reviewed bone map.
Unsupported sources remain source-rig previews; never invent their calibration.

Default generated song artifacts remain audio-free. Copy example masters only
with `--local-example-audio`, keep that bundle private and serve it through the
read-only loopback allowlist/capability route. Preserve host/origin checks,
port-specific cookies, bounded asset reads and SHA-256 checks. Separate original
source time from musically estimated full Actions and closed derivatives.

Movement preference uses the existing world/root-relative speed envelopes,
normalised by rest body scale, with the original tempo/seam score and playback
ratio retained. Activity is an editorial ranking, not rhythm confidence, skin
approval or proof of physical units. Test held versus moving poses and inspect
the actual changing native samples and deformed skin in the isolated collection
browser check. Keep real masters and mocap payloads out of fixtures and packages.

## Optional motion packages

Read `docs/motion-packages.md` and `docs/blender-motion-import.md` for changes to
optional model recordings. Keep motion payloads in ignored `motion-packs/`,
outside base npm/Python/native artifacts and the default catalogue. Do not add
automatic downloads, global data registration or a second live sampler.
Source-package downloads require task authorization and source-specific rights;
retain licence, attribution, source hash and conversion changes with every pack.
Never label a source skeleton as a Rigify retarget or time-only data as musical
beat alignment. Preserve complete-action pip bounds and distinguish action counts
from chunk counts.

Run `test_motion_packages.py`, `test_bvh_import.py`, the TypeScript package/page
tests via `npm test`, and the existing rig/recording tests. Blender import changes
also require `tools/test_blender_motion_batch.py` in the pinned runtime. The
`motion-import` extra supplies NumPy only for offline BVH conversion. Verify
base-package file lists exclude generated motion data before packaging; npm's
separate recording WASM asset must match its checked-in source hashes.

## Preflight temporary-directory access

Before any long, costly, model-backed, media-rendering, build, test, packaging or release command that creates private or atomic temporary directories, run a disposable preflight with the exact runtime, user or sandbox, and intended output parent. The probe must create a unique directory, write and read a file, atomically rename it, then remove the file and directory.

Keep temporary data and caches under the owning project on `Z:`; model weights and model-specific caches remain under that project's ignored `models/`. If the probe returns `WinError 5`, access denied, a rename failure or a cleanup failure, stop before the expensive command. Preserve the exact error and use the documented narrowly approved unrestricted recovery from the outset only when the task requires it. Use a fresh output directory and do not repeat the already-failing full job in the restricted shell.

After any unrestricted recovery, verify that the final output is readable and writable from the normal managed environment. If it is not, copy the completed bytes into a pre-created project-local directory that passed the probe, verify hashes, and retain the original failure and recovery evidence. Do not edit global ACLs, switch caches to `C:`, terminate unrelated processes or claim the underlying permission problem is fixed. Repositories that own temporary-directory creation should provide and test a reusable preflight helper rather than relying only on this instruction.
