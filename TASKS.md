# TASKS: Local Skeptic

## 🔁 Recurring Tasks
| Task | Interval | Last Done | Next Due |
| :--- | :--- | :--- | :--- |
| Audit Gateway Config | Weekly | 2026-04-29 | 2026-05-06 |

## 🟢 Active Tasks
- [x] Initial Proof of Concept (PoC)
- [x] Filesystem toolset implementation
- [x] Custom ReAct loop (`skeptic.py`)
- [x] MCP Server implementation (`server.py`)
- [x] Persona Registry (`personas.json`)
- [x] Model Tuning (Frequency Penalty)

## 🚀 Future Enhancements
- [ ] **Multi-Model Support**: Allow switching between different local models (e.g., Llama 3) via CLI.
- [ ] **Stateful Conversations**: Add a `session_id` to the MCP tool to allow multi-turn debates.
- [ ] **Tool Expansion**: Add `grep` and `find` tools to allow the Skeptic to search the codebase more efficiently.
- [ ] **Persona-specific Tooling**: Give the 'Hawk' persona specific security tools (e.g., static analysis wrappers).
- [ ] **Automatic Conflict Resolution**: Logic for me (Antigravity) to automatically reconcile Skeptic feedback into a "Refined Plan".
