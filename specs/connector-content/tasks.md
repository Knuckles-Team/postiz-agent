# CONN-POSTIZ-AGENT-CONNECTOR-CONTENT — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R012.4 description`. Tasks run producer first; a checked task has landed.

- [x] T001 [US1] CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R001 Default content.
- [ ] T002 [US2] CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R002 The post lifecycle machine is described in the ontology (rollup).
- [ ] T003 [US2] CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R002.1 State, transition and machine classes roll up to the core vocabulary.
- [ ] T004 [US2] CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R002.2 The ontology states equal the code enum; a draft is a state and not a post class.
- [ ] T005 [US2] CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R002.3 The pack, skills and prompts state the legal moves and the refusals.
- [x] T006 [US1] CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R003 Pack extends only the core ontology.
- [ ] T007 [US1] CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R004.1 Regenerate the client and the served surface from the pinned Postiz public API v1 routes so the 217 unbound operations are served, normalizing the double-slash extraction artifact to the single-slash served form; bound test `tests/test_surface_contracts.py::test_every_unbound_operation_is_served` (planned).
- [ ] T008 [US1] CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R005 Serve the surface through the package aggregator: keep the declaration module as the re-export, keep the served surface byte-identical and bind the differential test.
- [ ] T009 [US1] CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R006 Channel administrator agent.
- [ ] T010 [US1] CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R007 Postiz operator agent.
- [ ] T011 [US1] CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R008 Social Media Manager agent.
- [ ] T012 [US1] CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R009 The connector declares what it provides to the core.
