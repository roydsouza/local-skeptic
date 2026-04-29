import os
from pathlib import Path

def list_dir(path: str = "."):
    """Lists contents of a directory within ~/antigravity/."""
    base_path = Path.home() / "antigravity"
    target_path = (base_path / path).resolve()
    
    if not str(target_path).startswith(str(base_path)):
        return f"Error: Access denied. Path {path} is outside of {base_path}"
    
    if not target_path.exists():
        return f"Error: Path {path} does not exist."
    
    try:
        items = os.listdir(target_path)
        return "\n".join(items)
    except Exception as e:
        return f"Error: {str(e)}"

def read_file(path: str):
    """Reads a file within ~/antigravity/."""
    base_path = Path.home() / "antigravity"
    target_path = (base_path / path).resolve()
    
    if not str(target_path).startswith(str(base_path)):
        return f"Error: Access denied."
    
    try:
        return target_path.read_text()
    except Exception as e:
        return f"Error: {str(e)}"

def write_file(path: str, content: str):
    """Writes a file within ~/antigravity/."""
    base_path = Path.home() / "antigravity"
    target_path = (base_path / path).resolve()
    
    if not str(target_path).startswith(str(base_path)):
        return f"Error: Access denied."
    
    try:
        target_path.parent.mkdir(parents=True, exist_ok=True)
        target_path.write_text(content)
        return f"Successfully wrote to {path}"
    except Exception as e:
        return f"Error: {str(e)}"
