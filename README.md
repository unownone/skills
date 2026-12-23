# Skills

A catalog of portable [Agent Skills](https://agentskills.io/specification), grouped into two independently installable product plugins. Each skill loads a short entry point first; its complete workflow lives in `references/workflow.md` and is loaded when needed.

| Plugin | Skills | MCP |
| --- | --- | --- |
| [Resume AI](plugins/resume-ai) | `resume-ai`, `resume-ai-import` | [resumes.ikr.one/mcp](https://resumes.ikr.one/mcp) |
| [jobOS](plugins/jobos) | `agent-session`, `board-management`, `deep-research`, `job-apply`, `job-discovery`, `job-outreach`, `skill-and-mcp-catalog`, `skill-maintainer` | [jobs.ikr.one/mcp](https://jobs.ikr.one/mcp) |

## Install skills

List available skills, then install the ones you need with the [skills CLI](https://github.com/vercel-labs/skills):

```sh
npx skills add unownone/skills --list
npx skills add unownone/skills --skill resume-ai --skill resume-ai-import
npx skills add unownone/skills --skill agent-session --skill job-discovery
```

The CLI supports multiple agent clients; choose a client in its prompt. Skills are instructions, not an MCP connection: configure the server separately if your client does not install plugin MCP settings.

## Claude Code plugins

Add this repository as a marketplace, then install either plugin:

```text
/plugin marketplace add unownone/skills
/plugin install resume-ai@unownone-skills
/plugin install jobos@unownone-skills
```

The plugin includes its skills and HTTP MCP configuration. Approve OAuth in your browser when prompted. See [Claude Code plugin marketplaces](https://code.claude.com/docs/en/plugin-marketplaces).

## Cursor

The repository includes a [Cursor marketplace](.cursor-plugin/marketplace.json) and separate plugin manifests. Use Cursor's plugin marketplace support where available, or install the skills using the CLI above and configure the MCP connection separately. See [Cursor's plugin examples](https://github.com/cursor/plugins).

## Codex, OpenCode and other agents

Use the skills CLI if it lists your client, or copy a skill directory into the client's documented skills location. Configure the corresponding HTTP MCP server using that client's settings. Codex can also use its own skill installation mechanism. Client support and MCP OAuth support vary by version; these instructions do not imply every client supports repository marketplaces.

## Claude Desktop, ChatGPT Desktop and Grok

Connect the appropriate hosted MCP URL in a client that supports custom remote MCP connectors and OAuth. Availability depends on the product, account, plan and version. Desktop apps do not automatically acquire skills just from an MCP URL; where supported, provide the relevant skill instructions separately. Grok/Grok bot support for these plugin manifests has not been verified. Do not paste access tokens or resume contents into a public repository or chat.

## Connections and scope

- Resume AI uses Streamable HTTP and OAuth authorization code with PKCE. Start with read access; request write only for edits and publish only for an explicitly approved publication. Its `skill_registry` tool advertises the server's matching skills and versions. Check the deployed server version before relying on a workflow.
- jobOS uses its Hub MCP and browser OAuth. Use its live registry for the current shared skills and MCP inventory. The bundled base workflows reference jobOS project files; run them in the [jobOS project](https://github.com/unownone/jobos) or use the authenticated Hub's documentation and registry. They are not a replacement for Hub onboarding.

The MCP JSON files are connection definitions, not MCP server source code. The jobOS server source is in [unownone/jobos](https://github.com/unownone/jobos). The Resume AI server is integrated with its application in [unownone/resume-ai](https://github.com/unownone/resume-ai). That source repository is currently private; open-sourcing it is planned.

## Sources and updates

The Resume AI workflows were copied from `unownone/resume-ai` at `c8ea18ff0a36968d0d66cae12dc5a2254355dbb4d5c5303556a37bab907d130b`. The jobOS workflows were copied from [unownone/jobos](https://github.com/unownone/jobos) at `ebfa392abe1a438c057053682a53d9f88b46a2cd`; its MIT notice is retained in the plugin. These are snapshots, not automatic mirrors. Review upstream changes and MCP compatibility when updating them.
