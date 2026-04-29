import os
import json
import re
from dotenv import load_dotenv
from openai import OpenAI
import tools

# Load environment variables from .env file
load_dotenv()

class SkepticAgent:
    def __init__(self, model="gemma-4"):
        base_url = os.getenv("LLM_GATEWAY_URL", "http://127.0.0.1:8000/v1")
        api_key = os.getenv("LLM_GATEWAY_KEY", "sk-antigravity")
        self.client = OpenAI(base_url=base_url, api_key=api_key)
        self.model = model

    def run(self, task: str, persona_key="auditor"):
        # Load persona from registry
        try:
            with open("personas.json", "r") as f:
                personas = json.load(f)
            persona_data = personas.get(persona_key, personas["auditor"])
        except Exception:
            persona_data = {
                "name": "Default Skeptic",
                "system_prompt": "You are a rigorous technical auditor and skeptic."
            }

        system_prompt = f"""You are the 'Local Skeptic', an AI agent designed to audit and challenge other agents. 
Persona: {persona_data['name']}
Role: {persona_data['system_prompt']}

You have access to the following tools:
- list_dir(path: str)
- read_file(path: str)
- write_file(path: str, content: str)

Use the following format:
Thought: your reasoning
Action: tool_name(arg1="val1", ...)
Observation: tool output
... (repeat)
Final Answer: your final conclusion

Keep your thoughts concise. Do not loop. If you have the answer, provide it."""

        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": task}
        ]
        
        print(f"--- Starting Session [Persona: {persona_data['name']}] ---")

        for i in range(10):  # Max 10 iterations
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                stop=["Observation:"],
                frequency_penalty=1.5,  # Increased to aggressively combat loops
                presence_penalty=0.5     # Increased for higher variety
            )
            
            content = response.choices[0].message.content
            print(f"\n--- Iteration {i+1} ---\n{content}")
            messages.append({"role": "assistant", "content": content})
            
            if "Final Answer:" in content:
                return content.split("Final Answer:")[1].strip()
            
            # Simple regex to parse Action: tool_name(args)
            match = re.search(r"Action:\s*(\w+)\((.*)\)", content)
            if match:
                tool_name = match.group(1)
                args_str = match.group(2)
                
                args = {}
                arg_matches = re.finditer(r'(\w+)\s*=\s*["\']([^"\']*)["\']', args_str)
                for am in arg_matches:
                    args[am.group(1)] = am.group(2)
                
                if hasattr(tools, tool_name):
                    func = getattr(tools, tool_name)
                    observation = func(**args)
                    print(f"Observation: {observation}")
                    messages.append({"role": "user", "content": f"Observation: {observation}"})
                else:
                    messages.append({"role": "user", "content": f"Observation: Tool {tool_name} not found."})
            else:
                if "Final Answer:" not in content:
                    messages.append({"role": "user", "content": "Please continue with Thought/Action or provide a Final Answer."})
        
        return "Max iterations reached without final answer."

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Local Skeptic Agent")
    parser.add_argument("task", help="The task for the agent")
    parser.add_argument("--persona", default="auditor", help="Persona key (auditor, advocate, hawk, monkey)")
    args = parser.parse_args()

    agent = SkepticAgent()
    print(agent.run(args.task, persona_key=args.persona))
