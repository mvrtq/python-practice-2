#practice2
name=input("Enter driver name: ")
destination=input("Enter destination: ")
distance=float(input("Enter distance (km): "))
consumption=float(input("Enter fuel consumption (L/100km): "))
price=float(input("Enter fuel price (KZT/L): "))
print("="*30)

litres_needed=distance*consumption/100
fuel_cost=litres_needed*price
if distance<100:
    trip="Short trip"
elif distance<500:
    trip="Medium trip"
else:
    trip="Long trip"

print("Driver : ", name)
print("Destination: ", destination.upper())
print("Distance : ", distance, "km")
print("Fuel cost: ",fuel_cost , "KZT")
print("Category: ",trip )
print("="*30)
print("Cost breakdown: ")
for i in range(100,int(distance),100):
    print(i," km ->", price*consumption/100*i, "KZT")

print("Destination uppercase: ",destination.upper())
destination=destination.lower()
print("Destination lowercase: ", destination)
print("Length: ", len(destination))
print("Letter 'a' count: ", destination.count("a"))