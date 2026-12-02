print("Bitte geben Sie ihre Kilometer an")
Kilometer = float(input("enter Kilometer: "))
print("Bitte geben Sie die Mengen des verbrauchten Kraftstoffs an")
Kraftstoff = float(input("enter Krafstoff: "))


if Kilometer !=0:
    Durchschnittsverbrauch = Kraftstoff / Kilometer * 100
    print("Ihr Durschnittsverbrauch beträgt:", Durchschnittsverbrauch)
else:
    print("Ohne gefahrene Kilometer, kein Durschnittsverbrauch")
