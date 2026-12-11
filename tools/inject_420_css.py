import os

root_dir = "/Users/andromeda/.openclaw/workspace/broservice-site"
count = 0

for dirpath, _, filenames in os.walk(root_dir):
    if ".git" in dirpath or "tools" in dirpath or "assets" in dirpath:
        continue
    for filename in filenames:
        if filename == "index.html":
            filepath = os.path.join(dirpath, filename)
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()
            
            # Determine relative depth for assets path
            rel_path = os.path.relpath(filepath, root_dir)
            depth = rel_path.count(os.sep)
            # e.g., if depth is 0 (root index.html), path is assets/css/bs-420-features.css
            # if depth is 1 (info/beaches/index.html), path is ../../assets/css/bs-420-features.css
            if depth == 0:
                css_href = "assets/css/bs-420-features.css?v=20261211"
            elif depth == 1:
                css_href = "../assets/css/bs-420-features.css?v=20261211"
            elif depth == 2:
                css_href = "../../assets/css/bs-420-features.css?v=20261211"
            else:
                css_href = "../" * depth + "assets/css/bs-420-features.css?v=20261211"

            if "bs-420-features.css" not in content:
                # Inject right after bs-agency4.css
                target = "bs-agency4.css"
                if target in content:
                    replacement = f'{target}">\n    <link rel="stylesheet" href="{css_href}'
                    content = content.replace(f'{target}">', replacement)
                else:
                    # Fallbox before </head>
                    content = content.replace("</head>", f'    <link rel="stylesheet" href="{css_href}">\n</head>')
                
                with open(filepath, "w", encoding="utf-8") as f:
                    f.write(content)
                count += 1

print(f"Injected bs-420-features.css into {count} HTML files.")
