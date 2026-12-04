total_resistance = input("calculate in series or in parallel (series/parallel):  ")

first_resistor=float(input("first resistor: "))
second_resistor=float(input("second resistor: "))

if total_resistance=="series":
    print("total resistance",first_resistor+second_resistor)
else:
    total_resistance=(first_resistor*second_resistor)/(first_resistor+second_resistor)
    print("total resistance",total_resistance)


