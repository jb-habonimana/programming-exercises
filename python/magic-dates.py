#Pront user enter month (in numerical form)
month = int(input("Enter the month (Numerical form): "))
#pront user to enter a day
day = int(input("Enter the daygit status: "))
#prompt user to enter year (two digit)
year = int(input("Enter the year (two digits): "))
#Calculate the product of month* date
month_day_product = month * day
#Check if month * date equals year
if month_day_product == year:
    print("The date is magic.")
#Display the result
else:
    print("The date is not magic.")
print('\n')
