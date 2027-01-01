#Imports

#Code

#functions
def Base_rate():
    #base rate calculation
    miles = float(input("Enter the number of miles: "))
    print("Miles: ", miles)
    bushel_type = input("What are you hauling? ").lower()
    if bushel_type == "beans" or bushel_type == "wheat" or bushel_type == "peas":
        bushels = 900
    elif bushel_type == "corn":
        bushels = 964
    elif bushel_type == "barley":
        bushels = 1125  
    elif bushel_type == "oats":
        bushels = 1687.5  
    print("Bushels: ", bushels)
    base_rate = (miles * 2.25)/bushels
    #fuel surcharge calculation
    newHigherPrice = float(input("Enter the new higher price of diesel: "))
    fuel_surcharge = ((miles/5) * newHigherPrice)/bushels
    return base_rate, fuel_surcharge

#main
main = input("What would you like to do? (1) Calculate base rate (2) Exit: ")
while main != "2":
    if main == "1":
        rate, surcharge = Base_rate()
        print("________________________________")
        print("Base Rate: ", rate)
        print("Fuel Surcharge: ", surcharge)
        print("________________________________")
    main = input("What would you like to do? (1) Calculate base rate (2) Exit: ")


