# CONN-POSTIZ-AGENT-CONNECTOR-CONTENT — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Proving test | Expected observation |
|---|---|---|---|
| T-001 | `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R001` | `tests/test_default_content_surfaces.py::test_default_content_surfaces` (planned) | `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. |
| T-002 | `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R002` | `tests/test_pack_surface.py::test_every_class_reaches_a_core_class` (planned) | Every lifecycle class reaches a core class and matches the code table. |
| T-003 | `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R002.1` | `tests/test_pack_surface.py::test_every_class_reaches_a_core_class` (planned) | Every class reaches a core class by `rdfs:subClassOf`. |
| T-004 | `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R002.2` | `tests/test_pack_surface.py::test_ontology_states_and_transitions_equal_the_code_machine` and `tests/test_pack_surface.py::test_no_module_or_ontology_file_names_contentdraft` (planned) | Ontology and code agree and `ContentDraft` is absent. |
| T-005 | `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R002.3` | `tests/test_pack_surface.py::test_lifecycle_guidance_names_legal_moves_and_refusal_reasons` (planned) | Guidance names the moves and the reasons. |
| T-006 | `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R003` | `tests/test_pack_extends_core.py` | No core term is redeclared and no retired IRI base remains. |
| T-007 | `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R006` | `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` |
| T-008 | `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R006` | `tests/test_repo_video_source.py::test_the_video_source_stays_inside_the_sentence_ceiling` |
| T-009 | `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R006` | `tests/test_repo_video_source.py::test_the_video_source_names_its_grounding` |
| T-010 | `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R006` | `tests/test_repo_video_source.py::test_the_video_source_holds_no_private_content` |
| T-011 | `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R007` | `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` |
| T-012 | `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R007` | `tests/test_repo_video_source.py::test_the_readme_links_the_video_by_release_asset_url` |

## Negative and boundary cases

Each proving test above includes the refusal or error case that its row names. A vendor outage or an unauthorised call must return the SDK typed error.

## Quality and release proof

Run `uv run pytest tests` and `pre-commit run --all-files` from the repository root. A planned test is added by the code change that lands the row.

## Row test entries

- `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R006`: `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` (with the ceiling, grounding and privacy tests beside it): the committed source validates against its shape, stays inside the sentence ceiling, names the document each sentence echoes, and holds no private content.
- `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R007`: `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` (with the release-asset embed test beside it): the recorded scene content digest matches the committed scene sources, and the README links the video by release asset URL.

- `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R004.1`: `tests/test_surface_contracts.py::test_every_unbound_operation_is_served` (planned; the regenerating change adds the test): every operation of the measured universe is served by exactly one typed tool with its contract, link and location, and a second generation pass is byte-identical to the committed surface.
- `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R005`: `tests/test_surface_aggregator.py::test_the_served_surface_is_byte_identical` (planned): the served surface reads byte-identical through the declaration module alone and through the aggregator's reachable modules.



## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R004.1` | n/a: the generation validates the pinned upstream routes before any surface change | n/a: the generation input is the pinned upstream routes; a missing or unparsable source refuses the generation before any surface changes | n/a: regeneration is a single build-time pass; no runtime state | `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R004.1` (a partially regenerated surface is never committed; the pass is all-or-nothing and the suite must stay green) | `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R004.1` (regeneration is deterministic: same input source, byte-identical output) | n/a: no runtime limit; the generation budget is set by the builder, not the served surface | n/a: the tool surface is the boundary; upstream auth stays with the existing token handling | `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R004.1` (a regeneration against new upstream routes re-points the pinned source and re-proves the row) |
| `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R005` | `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R005` (a malformed aggregator re-export refuses at the reader, naming the module and the line). | `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R005` (the reader follows the aggregator's in-package imports; without the reachable modules it reads nothing rather than a partial surface). | n/a: the audit reads the package offline and holds no shared state. | n/a: the audit reads every reachable module in one run and reports all gaps at once. | n/a: the read is deterministic over the package content. | n/a: the read sets no limit and walks the package only. | n/a: the audit reads the package and holds no credentials. | n/a: the re-export is a module shape inside the package; a rollback restores the single-module declaration file. |
| `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R006` | `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R006` (an empty sentence or a broken palette color refuses, named by the bound test) | n/a: the bound test reads no external service | n/a: one test process reads the files | n/a: validation refuses before any upload | n/a: the suite reruns identically | n/a: the suite bounds the run | n/a: the test reads the checkout only | n/a: no state persists between releases |
| `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R007` | `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R007` (a stale digest refuses before any upload) | n/a: the README holds a plain release URL | n/a: one release cuts per version | n/a: a missing asset fails the release procedure | n/a: cutting the release is idempotent | n/a: the release procedure bounds the run | n/a: only the owner cuts a release | n/a: a removed release fails the embed check |
