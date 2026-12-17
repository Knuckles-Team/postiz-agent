# CONN-POSTIZ-AGENT-CONNECTOR-CONTENT — The connector serves its packaged content

Owner: postiz-agent. Cross-repo IDs: `SCION-CONNECTOR-CONTROL-R071`, `SCION-CONNECTOR-CONTROL-R073`.

## Purpose and user stories

The `postiz-mcp` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

## Delivery mapping

Component: postiz-agent connector
Part: conn.business.postiz-agent — postiz-agent

Code: ../../postiz_agent/__init__.py

## Why a new spec

Searched `specs/` of `postiz-agent` with `git grep` for the terms of this spec. No other spec of this repository owns the capability, so this spec owns it.

## User Scenarios & Testing

### User Story 1 - Default content (Priority: P1)

The fleet operator and the engine rely on this behaviour of `postiz-agent`: `pyproject.toml` declares `postiz-mcp` as the single `scion_sdk.connector` entry point. It is proven independently of the other stories.

**Acceptance Scenarios**:

1. **Given** the `postiz-agent` connector built from the default branch, **When** `tests/test_default_content_surfaces.py::test_default_content_surfaces` runs, **Then** `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt.
2. **Given** the connector is configured, **When** the behaviour of row `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R003` (pack extends only the core ontology) is exercised, **Then** no core class or property is redeclared and no retired IRI base remains. Test: `tests/test_pack_extends_core.py::test_pack_declares_no_core_term`.

### Edge Cases

- The vendor service is unreachable or rejects the credential: the connector returns the SDK typed error and never a partial result.
- An argument outside the documented inputs is refused with the SDK typed refusal and causes no effect on the vendor service.
- If `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R003` is not met, its proving test fails: pack extends only the core ontology.

## Requirements

- **FR-001**: Default content. Rows: `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R001`.
- **FR-002**: The post lifecycle machine is described in the ontology (rollup). Rows: `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R002`, `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R002.1`, `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R002.2`, `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R002.3`.
- **FR-003**: Pack extends only the core ontology. Rows: `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R003`.
- **FR-004**: Channel administrator agent. Rows: `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R006`.
- **FR-005**: Postiz operator agent. Rows: `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R007`.
- **FR-006**: Social Media Manager agent. Rows: `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R008`.

## Success Criteria

- **SC-001**: `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. Rows: `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R001`.
- **SC-003**: No pack term redeclares a core term and no retired IRI base remains. Rows: `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R003`.
- **SC-004**: The prompt `postiz-channel-administrator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R006`.
- **SC-005**: The prompt `postiz-operator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R007`.
- **SC-006**: The prompt `social_media_manager` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R008`.

## Assumptions

- The `postiz-agent` package keeps the entry point and module layout named in the rows.
- The shared SDK supplies the transport, authentication, retry and certification helpers the rows reuse.

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R001` | plan.md Production caller chain | T-001 | tests/test_default_content_surfaces.py::test_default_content_surfaces |
| FR-002 | `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R002`, `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R002.1`, `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R002.2`, `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R002.3` | [plan.md](plan.md) | T-002 | [test-spec.md](test-spec.md) |
| FR-003 | `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R003` | [plan.md](plan.md) | T-006 | [test-spec.md](test-spec.md) |
| FR-004 | `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R006` | [plan.md](plan.md) | T-007 | [test-spec.md](test-spec.md) |
| FR-005 | `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R007` | [plan.md](plan.md) | T-008 | [test-spec.md](test-spec.md) |
| FR-006 | `CONN-POSTIZ-AGENT-CONNECTOR-CONTENT-R008` | [plan.md](plan.md) | T-009 | [test-spec.md](test-spec.md) |

## Cross-connector use cases

The postiz-agent connector's served record classes join with the classes other fleet connectors serve through the identities below. Each competency question joins a class this connector serves with a declared core class the fleet's queries read.

### CQ-1 Which served broadcast session records reference a system through the broadcastedVia link?

- Join keys: the served broadcast session identity and the system it references through broadcastedVia.
- OWL: :BroadcastSession :broadcastedVia core:System.
- SHACL: every served broadcast session that follows broadcastedVia resolves to a declared core:System.
- UQL: SELECT ?d ?c WHERE { ?d a postiz:BroadcastSession ; postiz:broadcastedVia ?c . ?c a core:System }.

### CQ-2 Which served broadcast session records reference a social post through the derivedFromContent link?

- Join keys: the served broadcast session identity and the social post it references through derivedFromContent.
- OWL: :BroadcastSession :derivedFromContent core:SocialPost.
- SHACL: every served broadcast session that follows derivedFromContent resolves to a declared core:SocialPost.
- UQL: SELECT ?d ?c WHERE { ?d a postiz:BroadcastSession ; postiz:derivedFromContent ?c . ?c a core:SocialPost }.

### CQ-3 Which served engagement metric records reference a social post through the engagementOf link?

- Join keys: the served engagement metric identity and the social post it references through engagementOf.
- OWL: core:EngagementMetric :engagementOf core:SocialPost.
- SHACL: every served engagement metric that follows engagementOf resolves to a declared core:SocialPost.
- UQL: SELECT ?d ?c WHERE { ?d a core:EngagementMetric ; postiz:engagementOf ?c . ?c a core:SocialPost }.
