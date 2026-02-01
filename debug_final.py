import json

# Load the rules
with open("data/eligibility_rules.json", "r", encoding="utf-8") as f:
    rules = json.load(f)

# Scheme 3 (SC/ST Hub) and Scheme 9 (NER)
target_schemes = ["3", "9"]

print("\n" + "="*60)
print(" 🕵️ FINAL DEBUG: WHY ARE SCHEME 3 & 9 FAILING?")
print("="*60)

for rule in rules:
    if rule["scheme_id"] in target_schemes:
        s_id = rule["scheme_id"]
        key = rule["condition_key"]
        op = rule["operator"]
        val = rule["value"]
        
        print(f"Scheme {s_id} requires:  '{key}'  {op}  '{val}'")

print("="*60 + "\n")