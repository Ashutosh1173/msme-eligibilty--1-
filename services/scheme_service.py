import json
import markdown
import os
from pathlib import Path

# 1. Setup Paths
CURRENT_DIR = Path(__file__).resolve().parent
BASE_DIR = CURRENT_DIR.parent
DATA_DIR = BASE_DIR / "data"
SCHEME_MD_PATH = DATA_DIR / "scheme_details"
SCHEMES_FILE = DATA_DIR / "schemes.json"

# 2. Load Schemes
with open(SCHEMES_FILE, "r", encoding="utf-8") as f:
    SCHEMES = json.load(f)

def get_schemes_by_ids(scheme_ids):
    target_ids = [str(sid) for sid in scheme_ids]
    return [s for s in SCHEMES if str(s["scheme_id"]) in target_ids]

def get_scheme_description(scheme_id):
    """
    Debug version: Prints exactly what is happening.
    """
    print(f"\n--- DEBUGGING SCHEME ID: {scheme_id} ---")
    
    # 1. Find Scheme
    scheme = next((s for s in SCHEMES if str(s["scheme_id"]) == str(scheme_id)), None)
    if not scheme:
        print("❌ Scheme not found in JSON.")
        return "<h1>Error: Scheme Not Found</h1>"

    # 2. Get Filename
    group = scheme.get("description_group")
    if not group:
        print("❌ 'description_group' missing in JSON.")
        return "<h1>Error: No Description Configured</h1>"

    # 3. Build Path
    filename = f"{group}.md"
    file_path = SCHEME_MD_PATH / filename
    print(f"📂 Looking for file: {file_path}")

    # 4. Check File Existence
    if not file_path.exists():
        print("❌ File does not exist on disk!")
        return f"<h1>Error: File {filename} missing</h1>"

    # 5. Read File
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            raw_text = f.read()
            
        print(f"✅ File read successfully! Length: {len(raw_text)} characters.")
        
        if len(raw_text) == 0:
            return "<h1>Warning: The description file is empty.</h1>"

        # 6. Convert to HTML
        html_content = markdown.markdown(raw_text)
        return html_content

    except Exception as e:
        print(f"❌ CRITICAL ERROR: {e}")
        return f"<h1>System Error</h1><p>{e}</p>"