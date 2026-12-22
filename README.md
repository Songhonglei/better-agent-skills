# better-agent-skills

> Skill suite for getting more out of your AI agent ([OpenClaw](https://github.com/openclaw/openclaw), [Hermes](#), Claude Code, Codex CLI, Cursor, Cline, and more).

A growing, security-conscious collection of portable agent skills — from
zero-dependency environment diagnostics to cross-tool memory transfer and
multi-agent coordination. All authored by **Evan Song** (@Songhonglei).

[![Skills](https://img.shields.io/badge/skills-19-blue)](https://github.com/Songhonglei/better-agent-skills/tree/main/skills)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Author](https://img.shields.io/badge/author-Evan%20Song-orange)](https://github.com/Songhonglei)

---

## 🧩 Skills in this suite

> Categorization follows the Better Agent canonical taxonomy — Agent Memory & Boot / Agent Identity & Profile / Workspace & Session / Cross-container Coordination / Agent Workflow.

### 🧠 Agent Memory & Boot

| Skill | Latest | What it does |
|-------|--------|--------------|
| [`init‑hooks`](skills/init-hooks) | **v1.0.4** | Run scripts automatically on every container/host boot — survives gateway restarts, container restarts and rebuilds. Registry-driven, idempotent, with inline / local-script / remote-CDN hook types. |
| [`subagent‑timeout‑config`](skills/subagent-timeout-config) | **v1.0.0** | One-click subagent timeout configurator for OpenClaw with preset profiles. |
| [`claw‑memory‑manager`](skills/claw-memory-manager) | **v1.1.0** | One-command management of OpenClaw built-in memory features. Configure Dreaming (Light→REM→Deep auto consolidation) with tunable half-life, max-age, IANA timezone. |
| [`consolidate‑memory`](skills/consolidate-memory) | **v1.0.0-wb** | Reflective memory housekeeping for WorkBuddy — merge duplicates, retire stale entries, fix relative dates and prune a bloated MEMORY.md back under its cap. Backs up first, applies fixes one at a time. |

### 🪪 Agent Identity & Profile

| Skill | Latest | What it does |
|-------|--------|--------------|
| [`copy‑my‑profile`](skills/copy-my-profile) | **v1.0.0** | Portable Markdown profile for AI tools — like vCard for AI assistants. Extract once from Tool A, paste into Tool B. Supports 10+ tools. |
| [`agent‑avatar‑manager`](skills/agent-avatar-manager) | **v1.0.1** | Manage your OpenClaw Agent's avatar. Send an image/URL, or describe a style and let Freepik vector search pick. |
| [`rename‑session`](skills/rename-session) | **v1.0.0** | Rename or auto-generate a friendly session label. Random label generator (zh/en with locale auto-detect), multi-agent auto-detection. |

### 🗃️ Workspace & Session

| Skill | Latest | What it does |
|-------|--------|--------------|
| [`codex-thread-repair`](skills/codex-thread-repair) | **v1.0.1** | Repair one Codex Desktop task whose recent turns are hidden by a damaged rollout sequence. Resolves by title or thread ID, creates targeted backups, preserves message bodies, and refuses unfamiliar corruption patterns. |
| [`recover‑codex‑project‑chats`](skills/recover-codex-project-chats) | **v1.1.0** | Restore local projects, chat membership and sidebar spaces after GPT account switches, with guarded one-click recovery, full backups and provider/history diagnosis. |
| [`workspace‑git‑setup`](skills/workspace-git-setup) | **v1.0.3** | One-command Git tracking with a security-focused `.gitignore` (credentials / TLS / SSH keys auto-excluded), large-file guard, and `--audit` mode. |
| [`session‑recovery`](skills/session-recovery) | **v1.0.1** | Recover lost agent session content and file changes from on-disk conversation logs. Streaming and OOM-safe on 700MB+ daily logs. |
| [`token‑slim`](skills/token-slim) | **v1.0.0** | Guided token optimization for agent workspaces — identifies bloat, recommends slimming, supports beast mode. |
| [`hello‑env`](skills/hello-env) | **v1.0.2** | Zero-dependency Bash environment health check for Linux, macOS, containers, K8s pods. |
| [`collective‑memory`](skills/collective-memory) | **v1.0.0** | Broadcast a single memory note to multiple AI agent workspaces in one shot — upserts into MEMORY.md / AGENTS.md / TOOLS.md. |

### Agent Workflow

Workflows that help agents collaborate and manage work more effectively — from project roles and task delegation to agent teams and shared project knowledge. Each skill documents its own platform prerequisites and preserves existing business authorization rules.

| Skill | Latest | What it does |
|-------|--------|--------------|
| [`mulitca-cost-dashboard`](skills/mulitca-cost-dashboard) | **v1.0.2** | Self-hosted Multica companion cost dashboard. Collect all-workspace usage, estimate model costs, maintain price versions and inspect attribution gaps on servers and computers running Multica. |
| [`multica-squad-onboard`](skills/multica-squad-onboard) | **v1.0.0** | Check existing project/squad prerequisites, configure different project-scoped captain and worker instructions, add the shared scheduler, repair the project owner when explicitly authorized, and verify with a read-only preview. |
| [`multica-squad-load-balancer`](skills/multica-squad-load-balancer) | **v1.0.1** | Filter workers by capability, online runtime and concurrency capacity, dispatch by live load, and verify delegation and retry chains before business execution. Reconcile existing or uncertain execution instead of automatically reassigning. |
| [`openviking-projects`](skills/openviking-projects) | **v1.1.1** | Set up local project knowledge with mirror/offline installation, reviewed source lists, one global read-only MCP routed by project code and workspace, and verified incremental synchronization. |

### 🌐 Cross-container Coordination

| Skill | Latest | What it does |
|-------|--------|--------------|
| [`agent‑team‑mesh`](skills/agent-team-mesh) | **v1.0.0** | Team-wide P2P mesh for OpenClaw agents running on different containers/pods. Each gateway listens on its own pod for direct WebSocket calls. |

---

## 📦 Install

Three ways to install, pick what fits your agent:

### Option 1 — ClawHub (recommended for OpenClaw users)

```bash
# For skills that have also been published on ClawHub
clawhub install <skill-name>
# e.g.
clawhub install hello-env
clawhub install claw-memory-manager
```

### Option 2 — skills.sh CLI (works for Claude Code, Cursor, Cline, Continue, OpenClaw, and 30+ other agents)

```bash
npx -y skills add Songhonglei/better-agent-skills -s <skill-name>
# e.g.
npx -y skills add Songhonglei/better-agent-skills -s copy-my-profile
```

### Option 3 — Direct from GitHub

```bash
# Clone the whole suite
git clone https://github.com/Songhonglei/better-agent-skills.git
cp -r better-agent-skills/skills/<skill-name> /path/to/your/agent/skills/

# Or just one skill via curl + tar
curl -sL https://github.com/Songhonglei/better-agent-skills/archive/refs/heads/main.tar.gz | \
  tar -xzf - --strip-components=2 better-agent-skills-main/skills/<skill-name>
```

---

## 🎯 Use cases

| Scenario | Try |
|----------|-----|
| Track Multica model costs and usage across a Workspace | [`mulitca-cost-dashboard`](skills/mulitca-cost-dashboard) |
| Keep project knowledge current across agent workspaces | [`openviking-projects`](skills/openviking-projects) |
| Set up an existing Multica project for squad dispatch | [`multica-squad-onboard`](skills/multica-squad-onboard) |
| Delegate Multica squad work by capability and live load | [`multica-squad-load-balancer`](skills/multica-squad-load-balancer) |
| A Codex task exists but its latest turns disappeared | [`codex-thread-repair`](skills/codex-thread-repair) |
| Codex project folders exist but show no chats | [`recover‑codex‑project‑chats`](skills/recover-codex-project-chats) |
| New machine setup, want quick env diagnostic | [`hello‑env`](skills/hello-env) |
| Worried about losing workspace history | [`workspace‑git‑setup`](skills/workspace-git-setup) |
| Switching from Tool A to Tool B, don't want to retrain | [`copy‑my‑profile`](skills/copy-my-profile) |
| Agent runs out of context too fast | [`token‑slim`](skills/token-slim) |
| Want agent to remember things better across days | [`claw‑memory‑manager`](skills/claw-memory-manager) |
| Memory has grown bloated, duplicated or stale | [`consolidate‑memory`](skills/consolidate-memory) |
| Lost conversation history after crash | [`session‑recovery`](skills/session-recovery) |
| Multiple agents need to share knowledge | [`collective‑memory`](skills/collective-memory) |
| Multiple agents need to call each other | [`agent‑team‑mesh`](skills/agent-team-mesh) |
| Subagent keeps timing out | [`subagent‑timeout‑config`](skills/subagent-timeout-config) |
| Want to give your agent a personalized look | [`agent‑avatar‑manager`](skills/agent-avatar-manager) |
| Sessions all have terrible default names | [`rename‑session`](skills/rename-session) |
| Init logic keeps getting lost on container rebuild | [`init‑hooks`](skills/init-hooks) |

---

## 🛡️ Quality standards

Every skill in this suite follows these standards:

- **Zero secret leakage** — automated scan before publish
- **Cross-platform** — Linux + macOS + (where applicable) Windows-via-WSL/Git-Bash
- **Locale-aware** — language defaults from `$LC_ALL` / `$LC_MESSAGES` / `$LANG`, not hardcoded
- **Safe defaults** — auto-backup before write, `--dry-run` for high-risk ops, validate before sync
- **Portable frontmatter** — `name + description` only, ≤1024 bytes (works on strict YAML parsers like Qoder)
- **Real attribution** — `**Author**` / `**Repository**` / `**License**` in every SKILL.md body
- **Single dependency budget** — pure stdlib (Python) or pure Bash where possible

---

## 📚 Related ecosystems

- [OpenClaw](https://github.com/openclaw/openclaw) — open-source agent framework (most skills target this primarily)
- [ClawHub](https://clawhub.com) — public skill marketplace
- [SkillHub.cn](https://skillhub.cn) — AI skills community optimized for users in China
- [skills.sh](https://www.skills.sh) — multi-agent skill installer (`npx skills`)
- [Anthropic Skills spec](https://docs.anthropic.com) — the underlying SKILL.md format

---

## 🤝 Contributing

Want to fork a skill, file an issue, or suggest improvements? Open an issue
or PR on this repo. For new skills, start by reading any existing skill's
`SKILL.md` to see the conventions used.

---

## 👤 Author

**Evan Song** — [github.com/Songhonglei](https://github.com/Songhonglei)

Built and maintained as part of daily AI-agent productivity work; skills are
released here as they stabilize.

## 📄 License

MIT © 2026 Evan Song — see [LICENSE](LICENSE).
