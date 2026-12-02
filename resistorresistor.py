print("Erster Widerstand")
first_resistor=float(input("first resistor: "))
print("Zweiter Widerstand")
second_resistor=float(input("second resistor: "))

if first_resistor ==second_resistor:
   Gesamtwiderstand=first_resistor*second_resistor / first_resistor + second_resistor
else:
    Gesamtwiderstand=first_resistor+second_resistor
print("Gesamtwiderstand:", Gesamtwiderstand)


