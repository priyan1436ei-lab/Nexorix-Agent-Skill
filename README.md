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
