import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RULES_FILE = BASE_DIR / "data" / "eligibility_rules.json"

def load_rules():
    with open(RULES_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

RULES = load_rules()

def check_eligibility(user_data):
    eligible_schemes = set()
    all_scheme_ids = set(rule['scheme_id'] for rule in RULES)

    for scheme_id in all_scheme_ids:
        is_eligible = True
        scheme_rules = [r for r in RULES if r['scheme_id'] == scheme_id]
        
        for rule in scheme_rules:
            key = rule['condition_key']
            operator = rule['operator']
            required_value = rule['value']
            user_value = user_data.get(key)

            # Debug check
            # print(f"Checking {scheme_id} - Key: {key}, User: {user_value}, Req: {required_value}")

            # 1. Greater Than or Equal (Integers)
            if operator == ">=":
                if user_value is None:
                    is_eligible = False
                    break
                # FORCE CONVERT TO INT for safety
                try:
                    if int(user_value) < int(required_value):
                        is_eligible = False
                        break
                except ValueError:
                    # If conversion fails, fail the rule safely
                    is_eligible = False
                    break
            
            # 2. Exact Match (Strings)
            elif operator == "==":
                if str(user_value).lower() != str(required_value).lower():
                    is_eligible = False
                    break
            
            # 3. "IN" Operator (Lists)
            elif operator == "in":
                options = str(required_value).lower().split('|')
                if str(user_value).lower() not in options:
                    is_eligible = False
                    break
                    
        if is_eligible:
            eligible_schemes.add(scheme_id)

    return list(eligible_schemes)