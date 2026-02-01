import json

# Load the rules
with open("data/eligibility_rules.json", "r", encoding="utf-8") as f:
    rules = json.load(f)

# IDs of the missing schemes: 
# 14=ZED, 15=Lean, 16=Incubation, 18=IPR
missing_schemes = ["14", "15", "16", "18"]

print("\n" + "="*60)
print(" 🕵️ DETECTIVE MODE: WHY ARE THESE SCHEMES FAILING?")
print("="*60)

for rule in rules:
    if rule["scheme_id"] in missing_schemes:
        s_id = rule["scheme_id"]
        key = rule["condition_key"]
        op = rule["operator"]
        val = rule["value"]
        
        # Make it easy to read
        print(f"Scheme {s_id} requires:  '{key}'  {op}  '{val}'")

print("="*60 + "\n")