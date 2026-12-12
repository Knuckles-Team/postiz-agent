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

## Negative and boundary cases

Each proving test above includes the refusal or error case that its row names. A vendor outage or an unauthorised call must return the SDK typed error.

## Quality and release proof

Run `uv run pytest tests` and `pre-commit run --all-files` from the repository root. A planned test is added by the code change that lands the row.

## Row test entries

- `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R004.1`: `tests/test_surface_contracts.py::test_every_unbound_operation_is_served` (planned; the regenerating change adds the test): every operation of the measured universe is served by exactly one typed tool with its contract, link and location, and a second generation pass is byte-identical to the committed surface.


## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R004.1` | n/a: the generation validates the pinned upstream routes before any surface change | n/a: the generation input is the pinned upstream routes; a missing or unparsable source refuses the generation before any surface changes | n/a: regeneration is a single build-time pass; no runtime state | `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R004.1` (a partially regenerated surface is never committed; the pass is all-or-nothing and the suite must stay green) | `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R004.1` (regeneration is deterministic: same input source, byte-identical output) | n/a: no runtime limit; the generation budget is set by the builder, not the served surface | n/a: the tool surface is the boundary; upstream auth stays with the existing token handling | `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R004.1` (a regeneration against new upstream routes re-points the pinned source and re-proves the row) |
