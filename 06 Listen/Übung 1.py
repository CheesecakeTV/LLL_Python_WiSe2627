einkaufsliste = ["Apfel", "Brot", "Milch"]

einkaufsliste += ["Banane", "Käse"]
einkaufsliste.sort()

if not "Gurken" in einkaufsliste:
    einkaufsliste.append("Gurken")

print(len(einkaufsliste))

wuensche = ["Pfirsich", "Ananas", "Schokolade"]
einkaufsliste.extend(wuensche)

del einkaufsliste[-1]

print(einkaufsliste)
