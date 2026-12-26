# MediaVibe Studio for agents

Skills and the connection to MediaVibe Studio for AI agents. This repository is generated; changes are made
in the MediaVibe Creative suite repository.

## Claude Code (terminal and the Code tab of the desktop app)

```
/plugin marketplace add StefanRademakers/studio-agents
/plugin install studio@mediavibe
```

Then type `/studio:` to see the skills (`/studio:director`, `/studio:sheets`, `/studio:genai-helper`,
`/studio:image-prompts`). The plugin also adds the Studio connection: type `/mcp`, choose studio and sign in
with your Studio account. Update later with `/plugin marketplace update mediavibe`.

## Codex (CLI, IDE and the desktop app)

```
codex plugin marketplace add StefanRademakers/studio-agents
codex plugin add studio@mediavibe
codex mcp login studio
```

The skills appear as `studio:director`, `studio:story-writer` and so on, the same names as in Claude, and the
plugin adds the Studio connection; the last line signs in with your Studio account. Update later with
`codex plugin marketplace upgrade mediavibe`. Without plugins, `node install-codex.mjs` copies the skills
as `studio-<name>` and `codex mcp add studio --url https://studio.stefanrademakers.nl/mcp` adds the connection.

## Any other agent

Add https://studio.stefanrademakers.nl/mcp as a remote MCP server and sign in. The agent reads the same skills through the connection.

## What you need

A MediaVibe Studio account, and Studio open in your browser with a project. The agent asks in that tab
before it connects. Paid generations start only when you press Generate.
