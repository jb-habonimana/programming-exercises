#Mass and Weight
#Prompt the user to enter object's mass in kg
#Calculate the mass value in newtons using weight = mass x 9.8
#if mass > 500 newtons
#Display: 'Too heavy'
#if weight < 100 newtons
#Display: 'Too light'

#Prompt the user to enter the object's mass in kg
mass = float(input("Enter the mass (kg): "))
#Calculate the weight of the mass's object in Newtons
weight = mass * 9.8

# Check whether the object's weight is below 100 newtons
if weight < 100:
    print("Too light.\n") 
# Check whether the object's weight is above 500 newtons
elif weight > 500:
    print("Too heavy.\n")
# Display the calculated weight when it is between 100 and 500 newtons
else:
    print(f'Weight for the {mass} kg is {weight:,.2f}\n')
