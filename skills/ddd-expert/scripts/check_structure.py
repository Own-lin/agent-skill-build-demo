import os
import sys

def check_structure(root_path):
    """
    A simple heuristic check for DDD layer structure.
    Assumes standard folders: domain, infrastructure, application, interfaces
    """
    layers = ['domain', 'infrastructure', 'application', 'interfaces']
    found_layers = []
    
    for item in os.listdir(root_path):
        if os.path.isdir(os.path.join(root_path, item)):
            if item in layers:
                found_layers.append(item)
    
    missing = set(layers) - set(found_layers)
    if missing:
        print(f"[WARN] Missing standard DDD layers: {missing}")
        return False
    else:
        print("[OK] Standard DDD layer structure found.")
        return True

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python check_structure.py <project_root>")
        sys.exit(1)
    
    project_root = sys.argv[1]
    check_structure(project_root)
