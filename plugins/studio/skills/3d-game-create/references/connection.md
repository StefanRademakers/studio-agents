# Discover and use the existing 3DNux connection

This plugin bundles instructions, not a new MCP server or remote app. Discover available tools by capability. In the recorded environment, the shared connector exposes `list_instances`, `list_apis`, `query_api` and `execute_api` under a Framenux namespace. Always select the product API `threednux`.

1. Call `list_instances({})`. Select the intended explicit instance ID and project scope; do not assume the first session is the right editor.
2. Call `list_apis({instanceId})`. Verify `threednux` is advertised.
3. Query `api.guide`, then inspect the intended project through its documented context/scene queries. Confirm the project before writes.
4. Read live `api.documentation`, `component.catalog` and `shader.catalog` only as needed. Tool envelopes and product-command arguments are different schemas. Source examples below are discovery patterns, not a promise that every future build has API v54.

Recorded query envelope:

```json
{"instanceId":"SELECTED_INSTANCE_ID","api":"threednux","path":"scene.summary","arguments":{"offset":0,"limit":100}}
```

The connector's `execute_api` takes `instanceId`, `api`, `command`, `arguments` and, where supported, `dryRun`, `expectedRevision`, `expectedScope` and `requestId`. Read the current tool and command definitions before constructing a mutation. Do not paste an unresolved instance placeholder into a call.

If no instance is listed, report **live MCP unverified**. An open localhost game/editor, a source checkout and passing browser dispatch tests are separate evidence. Use an already authorised connection workflow or continue permitted local project/assets work. Do not invent an endpoint, duplicate the server, guess authentication or work around a rejected app launch. Do not open a new session/connection invitation while an existing one is pending.

## Useful product operations, confirmed in generated catalog v54

| Task | Queries / commands to discover |
|---|---|
| Bounded scene inspection | `scene.summary` with offset/limit |
| Available components/shader sockets | `component.catalog`, `shader.catalog` |
| Bulk authoring | `scene.batch`, `mesh.geometry_set`, `material.create`, `material.assign`, `material.surface_set` |
| Native interface | `ui.add`, `ui.update`; v54 includes linked `image` alongside canvas/panel/text/button/toggle |
| Project/assets | `project.asset_import`, `texture.import`, `image.plane_add`, `project.save` |
| Live Play | `runtime.play`, `runtime.stop`, `runtime.state`, `runtime.render`, `runtime.statistics`, `runtime.preview` |
| Isolated camera capture | `scene.game_preview`, then `authoring.job` / `authoring.result` |
| Interchange | `scene.export-glb`; obtain current web-export workflow from the host guide |

Catalog IDs do not replace schemas. For example, native image configuration belongs to `ui.update` and an image-asset reference; it is not an arbitrary remote URL hack.

## Receipts, revisions and readback

Async imports/previews return jobs. Poll the existing `authoring.job` by job ID, then read `authoring.result`; inspect terminal receipts. Reuse the same request ID/arguments to recover an ambiguous operation, rather than issue a fresh write. Reimports preserve `.meta` identity and should use the last known expected revision. Cancellation can happen after a commit.

Synchronous `scene.batch` groups permitted edits into one atomic Undo; source v54 supports up to 1000 commands. Async IO, project persistence and preview jobs stay outside that batch. File writes are not automatically undone by scene Undo.

Read returned object/asset IDs and verify state. Runtime command handles are runtime UUIDs; `contentId` maps serialised references and can include instance prefixes. Do not address objects by a guessed display name. Runtime snapshots were published around 200 ms in the case study: poll an outcome and inspect event history before assuming an action failed.

When image results contain local file paths, open those images before visual claims. Do not infer image contents from metadata or reissue a render just to get inline media.

## Provenance / maintenance

The source for this reference was the product-owned `docs/ai-authoring-guide.md` and generated `docs/api/catalog.json` v54 on 2026-11-04. Refresh against the running host. During this plugin's creation, the connector returned an empty instance list; no live roundtrip is claimed by this package.
