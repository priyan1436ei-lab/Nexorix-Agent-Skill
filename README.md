# Nexorix Agent Skill

**Modular engineering skills for building local-first AI assistants and reliable agentic applications.**

Nexorix is a reusable skill framework for AI coding agents, targeting Antigravity workflows and Windows-based local AI development. It is not a standalone assistant.

## Capabilities

- Master skill with a registry of 30 specialist modules
- Local LLMs, multilingual voice, RAG and persistent memory
- Desktop and browser automation, orchestration and recovery
- Security, approval boundaries, testing and release engineering
- Comparative benchmark scoring with evidence requirements

## Project layout

- `nexorix-agent-skill/`: master instructions, references, scripts and tests
- `skills/`: independently scoped specialist skills
- `benchmarks/`: evaluation scenarios and scoring utilities
- `.github/workflows/`: automated checks

## Status

Development preview. Antigravity integration, clean Windows installation and matched comparative AI benchmarks have not yet been verified. No claim of benchmark superiority is made.

## Existing setup and usage documentation

# Nexorix Agent Skill

An original local-first AI assistant engineering skill for Windows and Antigravity. This is a development skill, not a complete autonomous assistant.

## Install
Clone this repository, verify your Antigravity skill directory in its documentation/settings, and run:
```powershell
.\install.ps1 -SkillsDirectory "C:\path\to\verified\skills"
```
The installer copies the skill and refuses to overwrite an existing installation. It does not install AI models or third-party runtimes.

## Tests
```powershell
python -m unittest discover -s tests -v
```
The bundled Python helper validates proposed tool names and flags review requirements. It is not a sandbox or authorization mechanism.

## Architecture and upstream references
See [SKILL.md](nexorix-agent-skill/SKILL.md). Research references include Agent Skills, smolagents, Microsoft UFO, OpenHands and llama.cpp. No upstream code is bundled. Hardware compatibility, actual local inference, speech, and Windows automation require separate implementation and testing.

