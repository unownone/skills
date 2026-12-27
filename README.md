<p align="center"><img src="assets/banner.svg" alt="Skills by Imon Roy — useful workflows for agents and people" width="900"></p>

# Skills

Practical instructions that help your agent work with **Resume AI**, **jobOS**, and **Engineering Workflows**. Pick the workflows you need, connect a service when required, and stay in control of edits, applications, and shipping changes.

[Get started](#get-started) · [Browse skills](#the-skills) · [Connect an MCP](#connect-the-service) · [Releases](https://github.com/unownone/skills/releases) · [Contribute](CONTRIBUTING.md)

[![Cursor plugin setup](https://img.shields.io/badge/Cursor-Plugin_setup-252525)](#cursor-plugins) [![Claude Code](https://img.shields.io/badge/Claude_Code-Install-b74e29)](#get-started) [![Codex](https://img.shields.io/badge/Codex-Install-00695c)](#get-started)

## Cursor plugins

Copy the marketplace URL below. In Cursor, if your Plugins settings offer **Add marketplace**, paste the URL and install the plugin by name. On managed teams, ask your admin to add the repository under **Dashboard → Plugins**. Availability varies by version and plan.

Each ZIP contains a complete plugin with its manifests and skills. Resume AI and jobOS also include MCP configuration. Use ZIPs with clients that support plugin imports. Downloading a ZIP alone does not activate it.

[Download Resume AI](https://github.com/unownone/skills/raw/main/downloads/resume-ai.zip) · [Download jobOS](https://github.com/unownone/skills/raw/main/downloads/jobos.zip) · [Download Engineering Workflows](https://github.com/unownone/skills/raw/main/downloads/engineering-workflows.zip)

## Get started

### 1. Add the marketplace

Use this repository as your marketplace source:

```text
https://github.com/unownone/skills
```

Adding the marketplace makes **Resume AI**, **jobOS**, and **Engineering Workflows** available to browse. Install the plugin you want and approve its connection when needed. Choose one installation method per agent to avoid duplicates.

<details open>
<summary><strong>ChatGPT / Codex desktop — no terminal</strong></summary>

1. Open **Plugins** in the sidebar.
2. Choose **Add → Add a marketplace**.
3. Enter `https://github.com/unownone/skills` and add it.
4. Find **Resume AI**, **jobOS**, or **Engineering Workflows** in the added marketplace and install it. Complete sign-in if prompted.

The repository includes a Codex marketplace and portable plugin manifests. Menu availability varies by app version and account. The marketplace flow has not yet been verified end to end in the desktop app.

</details>

<details>
<summary><strong>Cursor — marketplace</strong></summary>

Open Cursor's plugin marketplace or marketplace settings, add the GitHub repository URL above as a marketplace source, and select **Resume AI**, **jobOS**, or **Engineering Workflows** to install. The repository includes Cursor's marketplace and plugin manifests. Cursor's exact menu labels and this installation flow have not yet been verified in a running Cursor client; consult your version's marketplace UI.

</details>

<details>
<summary><strong>Grok Build — marketplace browser</strong></summary>

In Grok Build, open the **Marketplace** tab using `/marketplace` (or open the plugins modal and switch tabs). Press **a**, enter `https://github.com/unownone/skills`, and add the source. Select **Resume AI**, **jobos**, or **engineering-workflows**, then press **i** to install. In the Plugins tab, enable the plugin and follow Grok's trust prompt so its skills and MCP can load; refresh or start a new session if needed. See the [Grok Build plugin guide](https://github.com/xai-org/grok-build/blob/main/crates/codegen/xai-grok-pager/docs/user-guide/09-plugins.md). This catalog has not yet been tested in a running Grok client.

</details>

<details>
<summary><strong>Claude Code</strong></summary>

In Claude Code, add the marketplace and install the plugins you want:

```text
/plugin marketplace add unownone/skills
/plugin install resume-ai@unownone-skills
/plugin install jobos@unownone-skills
/plugin install engineering-workflows@unownone-skills
```

Resume AI and jobOS include an MCP connection. Engineering Workflows needs no remote service. See [Claude Code marketplace documentation](https://code.claude.com/docs/en/plugin-marketplaces).

</details>

<details>
<summary><strong>Other agents or editable skill files</strong></summary>

The [skills CLI](https://github.com/vercel-labs/skills) can install individual skills into supported agents, including Codex, Cursor, Claude Code, and OpenCode:

```bash
npx skills@latest add unownone/skills
npx skills@latest add unownone/skills --list
npx skills@latest add unownone/skills --skill resume-ai
npx skills@latest add unownone/skills --skill evidence-driven-iteration
```

To update installed skills, use `npx skills@latest update`; add again to discover new skills. Pin a release or commit for reproducible installs. Alternatively, copy an individual skill directory into your agent's documented skills location. Configure the MCP connection separately for service-backed skills.

</details>

<details>
<summary><strong>Claude Desktop and other MCP clients</strong></summary>

Where your product, plan and version support custom remote MCP connectors, add the URL below and complete sign-in. MCP connectivity does not automatically install these skill files; provide the instructions separately using a mechanism supported by your client. ChatGPT / Codex desktop users can use the marketplace steps above when available.

</details>

### 2. Connect the service (if needed)

Engineering Workflows is a standalone skill and does not require MCP, an account, or credentials. For service-backed skills, add the matching URL as a remote HTTP MCP server in your client and complete authorization in your browser. Client setup and OAuth support vary.

| Service | MCP URL | What it does |
| --- | --- | --- |
| Resume AI | `https://resumes.ikr.one/mcp` | Review and edit your private resume drafts |
| jobOS | `https://jobs.ikr.one/mcp` | Work with your job search and boards |

Resume AI uses OAuth and separate read, write, and publish scopes. Grant only what the task needs; publishing needs your explicit approval. For jobOS, finish Hub onboarding and use the live registry for up-to-date skills and MCPs. A connection alone is not permission to apply or send outreach.

### 3. Try it

Ask your agent:

> Use Resume AI to review my current resume. Show me suggested improvements before changing anything.

> Use jobOS to find roles matching my profile. Do not apply yet.

> Use evidence-driven iteration to reproduce a failing test, verify a bounded fix, and report the exact candidate. Do not push or deploy.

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

### Engineering Workflows

| Skill | Use it to |
| --- | --- |
| [evidence-driven-iteration](plugins/engineering-workflows/skills/evidence-driven-iteration/SKILL.md) | Reproduce measurable defects, test distinct hypotheses, and verify the exact integration candidate against unchanged acceptance criteria. |

Use this for debugging, document fidelity, performance, migration and API contract failures. It includes an [experiment brief](plugins/engineering-workflows/skills/evidence-driven-iteration/references/experiment-brief.md) and an [integration workflow](plugins/engineering-workflows/skills/evidence-driven-iteration/references/workflow.md); it does not authorize release actions.

## Source and releases

Product workflows are versioned snapshots, not automatic mirrors. Engineering Workflows is maintained here directly. Resume AI workflows originate from commit `c8ea18ff0a36968d0d66cae12dc5a2254355dbb4d5c5303556a37bab907d130b`; jobOS workflows originate from commit `ebfa392abe1a438c057053682a53d9f88b46a2cd`. The jobOS source is [public](https://github.com/unownone/jobos). The Resume AI application and server are in [unownone/resume-ai](https://github.com/unownone/resume-ai), currently private with open-sourcing planned. MCP configuration in this repository connects to hosted services; it does not include their server implementations.

See the [changelog](CHANGELOG.md) for changes, [releases](https://github.com/unownone/skills/releases) for versioned snapshots, and [contributing guide](CONTRIBUTING.md) for validation and release instructions.

## License

[MIT](LICENSE). jobOS-derived material retains its [original MIT notice](plugins/jobos/LICENSE).
