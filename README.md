<p align="center"><img src="assets/banner.svg" alt="Skills by Imon Roy — useful workflows for agents and people" width="900"></p>

# Skills

Practical instructions that help your agent work with **Resume AI** and **jobOS**. Pick the workflows you need, connect the matching service, and stay in control of edits, applications, and sharing.

[Get started](#get-started) · [Browse skills](#the-skills) · [Connect an MCP](#connect-the-service) · [Releases](https://github.com/unownone/skills/releases) · [Contribute](CONTRIBUTING.md)

## Get started

### 1. Install skills

Install from the repository with the [skills CLI](https://github.com/vercel-labs/skills). It lets you choose skills and supported agents, including Codex, Cursor, Claude Code and OpenCode.

```bash
npx skills@latest add unownone/skills
```

To see the catalog first, or install just one skill:

```bash
npx skills@latest add unownone/skills --list
npx skills@latest add unownone/skills --skill resume-ai
```

The CLI installs files into your agent's skill location. Select one installation method per agent to avoid duplicates. To update installed skills, use `npx skills@latest update`; add again to discover new skills. For a reproducible install, pin a release or commit instead of the moving default branch.

<details>
<summary><strong>Claude Code plugins</strong></summary>

In Claude Code, add the marketplace and install one or both product plugins:

```text
/plugin marketplace add unownone/skills
/plugin install resume-ai@unownone-skills
/plugin install jobos@unownone-skills
```

Each plugin includes its skills and MCP connection. See [Claude Code marketplace documentation](https://code.claude.com/docs/en/plugin-marketplaces).

</details>

<details>
<summary><strong>Codex, Cursor, OpenCode and other agents</strong></summary>

Use the CLI above and select your agent, or copy an individual skill directory into the location documented by your agent. Cursor marketplace manifests are included, but installation from this marketplace has not yet been verified in a running Cursor client. For Codex and OpenCode, use the skills CLI and add the relevant MCP separately.

</details>

<details>
<summary><strong>Claude Desktop, ChatGPT Desktop and Grok</strong></summary>

Where your product, plan and version support custom remote MCP connectors, add the URL below and complete sign-in. MCP connectivity does not automatically install these skill files. Supply the relevant skill instructions through a supported mechanism in your client. Grok plugin and MCP support have not been verified for this catalog.

</details>

### 2. Connect the service

Add the matching URL as a remote HTTP MCP server in your client and complete authorization in your browser. Client setup and OAuth support vary.

| Service | MCP URL | What it does |
| --- | --- | --- |
| Resume AI | `https://resumes.ikr.one/mcp` | Review and edit your private resume drafts |
| jobOS | `https://jobs.ikr.one/mcp` | Work with your job search and boards |

Resume AI uses OAuth and separate read, write, and publish scopes. Grant only what the task needs; publishing needs your explicit approval. For jobOS, finish Hub onboarding and use the live registry for up-to-date skills and MCPs. A connection alone is not permission to apply or send outreach.

### 3. Try it

Ask your agent:

> Use Resume AI to review my current resume. Show me suggested improvements before changing anything.

> Use jobOS to find roles matching my profile. Do not apply yet.

For an import, try: “Use `resume-ai-import` to import my resume into a private draft and verify it against the source.”

## The skills

Skills have short entry points and load detailed workflows only when needed. Choose one based on the job you want done.

### Resume AI

| Skill | Use it to |
| --- | --- |
| [resume-ai](plugins/resume-ai/skills/resume-ai/SKILL.md) | Review, tailor, export, and share a saved resume revision. |
| [resume-ai-import](plugins/resume-ai/skills/resume-ai-import/SKILL.md) | Import a resume while checking its text, structure, and formatting. |

### jobOS

| Skill | Use it to |
| --- | --- |
| [agent-session](plugins/jobos/skills/agent-session/SKILL.md) | Start a session and route a request through jobOS. |
| [job-discovery](plugins/jobos/skills/job-discovery/SKILL.md) | Find and shortlist relevant roles without applying. |
| [job-apply](plugins/jobos/skills/job-apply/SKILL.md) | Prepare and complete an authorized application. |
| [job-outreach](plugins/jobos/skills/job-outreach/SKILL.md) | Prepare and send authorized job-related outreach. |
| [deep-research](plugins/jobos/skills/deep-research/SKILL.md) | Research a company, role, person, or portal with sources. |
| [board-management](plugins/jobos/skills/board-management/SKILL.md) | Organize jobs on native jobOS boards. |
| [skill-and-mcp-catalog](plugins/jobos/skills/skill-and-mcp-catalog/SKILL.md) | Discover and evaluate skills and MCPs. |
| [skill-maintainer](plugins/jobos/skills/skill-maintainer/SKILL.md) | Maintain the jobOS catalog and registry. |

jobOS workflows assume an authenticated Hub and may reference files in the [jobOS repository](https://github.com/unownone/jobos). Use that project or the Hub's documentation; these skills are not a standalone job board.

## Source and releases

These are versioned snapshots, not automatic mirrors. Resume AI workflows originate from commit `c8ea18ff0a36968d0d66cae12dc5a2254355dbb4d5c5303556a37bab907d130b`; jobOS workflows originate from commit `ebfa392abe1a438c057053682a53d9f88b46a2cd`. The jobOS source is [public](https://github.com/unownone/jobos). The Resume AI application and server are in [unownone/resume-ai](https://github.com/unownone/resume-ai), currently private with open-sourcing planned. MCP configuration in this repository connects to hosted services; it does not include their server implementations.

See the [changelog](CHANGELOG.md) for changes, [releases](https://github.com/unownone/skills/releases) for versioned snapshots, and [contributing guide](CONTRIBUTING.md) for validation and release instructions.

## License

[MIT](LICENSE). jobOS-derived material retains its [original MIT notice](plugins/jobos/LICENSE).
