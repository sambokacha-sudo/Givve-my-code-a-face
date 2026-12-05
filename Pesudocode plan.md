INPUT Distance(in km)
INPUT Peak Time (1 for yes, 0 for no)
INPUT Location
INPUT  Student (1 for yes, 0 for no)

IF Distance<0 OR PeakTime NOT IN (0,1) OR Student NOT IN (0,1) THEN
    OUTPUT " Please enter valid inputs"
END IF

IF PeakTime = 1 THEN
    Fare = Distance * 0.5 + 2
ELSE
      Fare = Distance * 0.5
END IF

IF Location = "Accra" THEN
    Fare = Fare + 1
ELSE IF Location =  "Kumasi" THEN
          Fare = Fare + 0.5
ELSE IF Location = "" THEN
          OUTPUT "Please enter a valid location"
           Fare = Fare + 0.85
END IF

IF Student = 1 THEN
    Fare = Fare* 0.8
END IF

IF Fare < 0 PeakTime < 0 OR Distance < 0 THEN
    OUTPUT "Please enter a valid distance and peak time"
END IF

OUTPUT "The estimated fare for this trip is:" Fare, "GHS"






