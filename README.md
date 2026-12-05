# Givve-my-code-a-face

Assignment: Give Your Code a Face
Project Name: Sammy’s Tro Tro Fare Estimator
Cohort : D
Chosen Brief(Brief was used as a starting point and was improved on): Tro Tro Fare Estimator


 Running Process and User Guide
Software Requirements : Python 3.11(For Windows/Mac) Is required to view program
Step 1: Make sure python 3 is open and installed on your computer
Step 2:  Open a terminal or command prompt inside the folder
Step 3 : Run the program: ```bash
   python main.py

Instructions: Once the program is open follow the prompts the first once you would see would inquire about location students status and If it is peak time or Not. Input the Data and await Output.

Live Web Link  :  https://farewise-trip-compass.lovable.app

Five Test Cases
1. Normal Case with location costs(Accra) with location costs
Case Type: Normal(Peak time is no, Location is Accra and not a student)
Inputs: Distance is 10km , Peak Time is 0(No)
Expected Output : 6.0 GHS(NO error Message)
Actual Output: "The estimated fare for this trip is : 6.0 GHS"

2. Normal at peak time with added location cost(Kumasi) with location costs
Case Type: Peak Time( on)
Inputs: Distance is 10km, Location is Kumasi, Peak time is yes(1) and the user is not a student(0)
Expected Output: 7.5 GHS
Actual Output : The estimated fare for this trip is : 7.5 GHS

3. Student Discount Test with location costs
Case Type: Student (yes(1))
Inputs: Distance 10 km, Peak 0, Location Accra, Student 1
Expected Output : 4.80 GHS
Actual Output: The estimated fare for this trip is : 4.800000000000001 GHS

4. Boundary(0 Km) with location costs
Case Type: Boundary
Inputs: O for all inputs and location is sunyani
Expected Output: 0.75
Actual Output : 0.75

 5. Bad input (Negative distance) with location costs
Case Type : Bad Input
Inputs: Distance is -4km Peak times is yes Location is Accra Students is no
Expected Output: Warning Message and invalid outputs
Actual Output: Please enter valid inputs
Please enter a valid distance and peak time
The estimated fare for this trip is : 1.0 GHS

Reflection
My fare rules and inputs and my validation logic were all transferred to the web interface and replaced with the graphical buttons and boxes of the web app . Side-by-side testing revealed that there was one case where my Python code displays two error messages, but the app only displays one. The AI website builder after being prompted to change the colors to blue added orangish blue accents which i felt were unnecessary. The Web App may be useful to commuters and possibly trotro mates, but I will need to tweak the colour accent, simplify the input handling, and generate simplify error messages before I can make it general.



   
      




