print("Bitte geben Sie ihre auftragssumme ein")
auftragssumme = float(input("enter auftragssumme: "))

if auftragssumme <=100:
    rechnungsbetrag = auftragssumme + 5.50
if auftragssumme >=100 and auftragssumme <=200:
    rechnungsbetrag = auftragssumme + 3.00
if auftragssumme >=200:
    rechnungsbetrag = auftragssumme

print("Ihr Rechnungsbetrag beträgt:", rechnungsbetrag)


