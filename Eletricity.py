units = int(input("Enter electricity units Consumed:"))
if units <=100:
    bill = 0
elif units <=200:
    bill = (units - 100)*5
else:
    bill = (100 * 5)+ (units - 200)*10
if bill > 1500:
    extra_charge = bill * 0.10
    bill = bill + extra_charge
print("Electricity Units:",units)
print("Total Eletricity Bill: Rs.",bill)
