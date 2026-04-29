# AGENTS: Local Skeptic Integration

This file defines the protocol for other AI agents (including the AntiGravity resident model) to interact with the Local Skeptic.

## 🛠 MCP Tool: `challenge_agent`

The Local Skeptic is exposed as an MCP server. Agents can trigger an adversarial audit using the `challenge_agent` tool.

### Arguments
- `task` (string): The description of the audit or challenge. Include paths to relevant files.
- `persona` (string, optional): The persona to adopt. Default: `auditor`.
    - Options: `auditor`, `advocate`, `hawk`, `monkey`.

### Example Call
```json
{
  "name": "challenge_agent",
  "arguments": {
    "task": "Critique the implementation plan for the memory-api in ~/antigravity/tools/memory-api.",
    "persona": "advocate"
  }
}
```

## 🤝 Negotiation Protocol

When a resident model receives feedback from the Skeptic:
1. **Analyze**: Compare the Skeptic's findings with the original plan.
2. **Verify**: Check for hallucinations (the Skeptic may invent hypothetical bugs).
3. **Reconcile**: If the critique is valid, update the plan.
4. **Respond**: Inform the user of the reconciliation.

> [!TIP]
> Use the `advocate` persona for high-level architectural reviews, and the `auditor` persona for code-level optimization.
