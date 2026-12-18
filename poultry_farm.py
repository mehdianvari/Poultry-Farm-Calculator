# Poultry Farm Management System

# 1. Farm information
Period = int(input("Enter number of priode growth:"))
a = int(input("Enter number of chickens in each period: "))
b = int(input("Enter number of farming days in each period: "))

# 2. Daily feed consumption (grams per chicken)
c = float(input("Enter daily corn consumption per chicken (grams): "))
s = float(input("Enter daily concentrate consumption per chicken (grams): "))

# 3. Feed prices (per kilogram)
d = float(input("Enter corn price per kg: "))
g = float(input("Enter concentrate price per kg: "))

# 4. Calculate feed costs
f = (a * b * c * d) / 1000
h = (a * b * s * g) / 1000

e = f + h

# 5. Other farm costs
w = int(input("Enter number of workers: "))
p = float(input("Enter monthly salary per worker: "))
u = float(input("Enter total utility cost: "))
t = float(input("Enter other farm costs: "))

z = (w * p)+u+t

# 6. Revenue
y = int(input("Enter number of chickens sold: "))
q = float(input("Enter selling price per kg of chicken: "))
r = float(input("Enter average weight of each chicken (kg): "))

j = y * q * r

# 7. Profit calculation
total_cost = e + z 
profit = j - total_cost


# farme effeciancy

productivity = r/b

if productivity > 40:
    print ("farme chicken productivity is accepteble")
else:
    print("farming chicken productivity is not okay")

FCR = c+s/r
if FCR>1:
    print("FCR is ACCEOTABE")
else:
    Print("FCR is FAILE")

# 8. Display results
print("\n===== POULTRY FARM REPORT =====")

print("Total feed cost:", e)
print("Total corn cost:", f)
print("Total concentrate cost:", h)
print("Workers salary cost:", z)
print("Revenue:", j)
print("Total costs:", total_cost)
print("Net profit:", profit)
print(format(e,f,h,z,j,total_cost,profit, ","))
