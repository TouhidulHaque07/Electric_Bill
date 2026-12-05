customerName=input("Enter Customer Name:")
electric_Units=int(input("Enter Electric Unit Used:"))
demand_charge=50
electric_cost=0

print(f"Custormt Name:{customerName} Electric Used:{electric_Units}")

if electric_Units<0:
    print("Error: Unit cannot be negative!")
else:
    if electric_Units<=75:
        electric_cost=electric_Units*5
    elif electric_Units<=200:
        electric_cost=75*5+(electric_Units-75)*7
    elif electric_Units<=300:
        electric_cost=75*5+125*7+(electric_Units-200)*8
    elif electric_Units>300:
        electric_cost=75*5+125*7+100*8+ (electric_Units-300)*10

    VAT=(electric_cost+demand_charge)*0.05
    Total_bill=electric_cost+demand_charge+VAT
    print(f"Total Bill:{Total_bill:.2f}")



    
