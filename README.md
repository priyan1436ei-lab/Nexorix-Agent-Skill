<p align="center">
  <img src="assets/nexorix_agent_command_center.png" alt="Nexorix AI agent command center concept artwork" width="100%">
</p>

# Nexorix Agent Skill

**Modular engineering skills for building local-first AI assistants and reliable agentic applications.**

<p align="center">
  <img src="https://img.shields.io/badge/Status-Development%20Preview-orange" alt="Development preview">
  <img src="https://img.shields.io/badge/Specialists-30-blue" alt="30 specialist skills">
  <img src="https://img.shields.io/badge/Focus-Local%20AI-teal" alt="Local AI">
</p>

Nexorix is a reusable skill framework for AI coding agents, designed for Antigravity workflows and Windows-based local AI development. It guides an agent through architecture, implementation, debugging, security and verification.

## Inside the skill framework

![Nexorix AI agent skill hub concept artwork](assets/nexorix_ai_agent_skill_hub.png)

The master skill interprets the requested deliverable, selects relevant specialist instructions, guides implementation, and asks for evidence before declaring completion.

| Domain | Specialist capabilities |
|---|---|
| AI | Local LLM, model selection, RAG, documents, multimodal, memory, voice |
| Automation | Desktop, browser, orchestration, recovery, tool design |
| Quality | Debugging, test-driven development, architecture, evaluation, performance |
| Security | Agent security, dependency audit, human approval |
| Application | API, database, UI, accessibility, configuration, network, observability |
| Delivery | Release engineering, offline packaging, skill authoring |

Explore the [master skill](nexorix-agent-skill/SKILL.md) and [specialist modules](skills/). Both illustrations are conceptual project branding.

## How Nexorix works

1. **Understand** the requested task, existing project and hardware constraints.
2. **Route** the task to the relevant specialist skills.
3. **Build** the implementation using researched tools and explicit permission boundaries.
4. **Verify** behavior with targeted tests and regression checks.
5. **Improve** using recorded evidence and evaluation criteria.

### Example use case

Ask an AI coding agent to build an offline Windows voice assistant. Nexorix guides hardware inspection, local model selection, speech integration, permission-aware automation and acceptance testing. Actual execution depends on the host agent and available tools.

## Project layout

- `nexorix-agent-skill/` — Master instructions, references and helper scripts
- `skills/` — Independently scoped specialist skills
- `benchmarks/` — Evaluation scenarios and scoring utilities
- `tests/` — Python helper tests
- `.github/workflows/` — Automated checks
- `assets/` — Nexorix artwork

## Install

Clone the repository and verify your Antigravity skill directory in its documentation or settings.

```powershell
git clone https://github.com/priyan1436ei-lab/Nexorix-Agent-Skill.git
cd Nexorix-Agent-Skill
.\install.ps1 -SkillsDirectory "C:\path\to\verified\skills"
```

The current installer copies the master skill and refuses to overwrite an existing installation. The specialist modules are available separately in `skills/`. It does not install AI models or third-party runtimes.

## Tests

```powershell
python -m unittest discover -s tests -v
```

The bundled Python helper validates proposed tool names and flags review requirements. It does not enforce execution permissions or provide sandbox isolation. The benchmark scoring utility evaluates recorded trials.

## Research and references

See [SKILL.md](nexorix-agent-skill/SKILL.md) for architecture and research references, including Agent Skills, smolagents, Microsoft UFO, OpenHands and llama.cpp. No upstream code is bundled.

## Release status

Development preview. Antigravity integration, clean Windows installation, actual local inference, speech, Windows automation and matched comparative AI benchmarks still require verification. Nexorix is an engineering instruction framework for building assistants. See [preview release notes](RELEASE_NOTES.md).

