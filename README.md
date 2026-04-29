# Local Skeptic

An independent, lightweight adversarial agent designed to audit and challenge the AntiGravity resident model.

## Overview

The Local Skeptic is built to solve the "Mirror Problem": ensuring that our primary AI agent (AntiGravity) doesn't become overconfident or blind to its own patterns. It uses a separate inference engine (Gemma 4 via SwiftLM) and a custom ReAct loop to provide an outside perspective.

## Features

- **Lightweight ReAct Loop**: Fast, standalone Python implementation that doesn't rely on heavy frameworks.
- **Persona Registry**: Switch between different "skeptic" personas (Auditor, Advocate, Hawk, Monkey).
- **Filesystem Tools**: Built-in capabilities to read and audit code across the entire `~/antigravity` workspace.
- **MCP Enabled**: Exposed as an MCP server for direct integration with other agents.

## Usage

### Standalone
Run the skeptic from the command line:
```bash
cd ~/antigravity/local-skeptic
source .venv/bin/activate
python3 skeptic.py "Audit the following file for logic errors: path/to/file.py" --persona advocate
```

### Personas
Available personas (defined in `personas.json`):
- `auditor`: Technical/Performance audit.
- `advocate`: Conceptual/Logic challenge.
- `hawk`: Security/Vulnerability audit.
- `monkey`: Robustness/Edge-case audit.

## Integration
Other agents can call the Local Skeptic via the MCP tool: `challenge_agent`.
See [AGENTS.md](AGENTS.md) for the integration protocol.
