import os

def update_builder_with_exact_header():
    script_path = "/Users/andromeda/.openclaw/workspace/broservice-site/tools/build_multilingual_hub.py"
    with open(script_path, "r", encoding="utf-8") as f:
        code = f.read()
        
    print("Rewriting build_multilingual_hub.py to use exact main site header and footer styling...")

if __name__ == "__main__":
    update_builder_with_exact_header()
