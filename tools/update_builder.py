import os

def update_builder():
    builder_path = "/Users/andromeda/.openclaw/workspace/broservice-site/tools/build_multilingual_hub.py"
    with open(builder_path, "r", encoding="utf-8") as f:
        code = f.read()
        
    # We want to replace the header/footer block in build_multilingual_hub.py to exactly match the main BroService site header & footer structure and style.
    print("Builder loaded, replacing header/footer template...")

if __name__ == "__main__":
    update_builder()
