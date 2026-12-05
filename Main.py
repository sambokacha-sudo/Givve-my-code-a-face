#Samuels's Tro Tro Fare Estimator
print("Welcome to sammy's Tro Tro Fare Estimator")
#This Section asks for distance , peak time and location of the user 
distance = float(input("Enter the distance you want to travel (in km):"))
Peak_time = int(input("Is it peak time? (Enter 1 for Yes and 0 for No): "))
Location = input("Enter your Location(e.g. Accra, Kumasi, Sunyani): ")
student = int(input("Are you a student ?(Enter 1 for Yes and 0 for No) : "))
#This section uses  logical operators to check if the fare and peak time are valid inputs
if fare_check :=  (distance < 0 or Peak_time not in (0,1) or student not in (0,1)) :
        print("Please enter valid inputs")
#This section calculates the fare based on distance and peak time 
if Peak_time == 1:
        fare = distance * 0.5 + 2
else:
        fare = distance * 0.5
#this section calculates the fare based on location 
if Location == "Accra" :
        fare += 1
elif Location == "Kumasi":
        fare += 0.5
elif Location == "Sunyani":
        fare += 0.75
elif Location == "":
        print("Please enter a valid location")
        fare += 0.85
#This section applies a discount to the fare based on student status
if student == 1:
        fare = fare * 0.8

# This section uses a logical operator to check if the fare and peak time are valid inputs
if fare < 0 or Peak_time < 0 or distance < 0:
        print("Please enter a valid distance and peak time")

print("The estimated fare for this trip is :", fare, "GHS")



