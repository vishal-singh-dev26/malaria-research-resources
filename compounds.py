import csv

# Phytocompound Database

compounds = [
    {
        "name": "Linoleic acid",
        "pubchem_id": 5280450,
        "formula": "C18H32O2",
        "weight": 280.45
    },
    {
        "name": "Gamma-Linolenic acid",
        "pubchem_id": 5280933,
        "formula": "C18H30O2",
        "weight": 278.43
    },
    {
        "name": "Oleic acid",
        "pubchem_id": 445639,
        "formula": "C18H34O2",
        "weight": 282.47
    },
    {
        "name": "Beta-Amyrin",
        "pubchem_id": 73145,
        "formula": "C30H50O",
        "weight": 426.72
    }
]

# Display database

print("MALARIA PHYTOCOMPOUND DATABASE")
print("=" * 50)

for c in compounds:
    print("Name:", c["name"])
    print("PubChem ID:", c["pubchem_id"])
    print("Formula:", c["formula"])
    print("Molecular Weight:", c["weight"], "g/mol")
    print("-" * 50)

# Export to CSV

with open("compounds.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=compounds[0].keys()
    )
    writer.writeheader()
    writer.writerows(compounds)

print("Database exported successfully!")