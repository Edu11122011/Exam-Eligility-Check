#Take input for the student that he can attende the exam or not
medical_cause=input("did you have a medical cause Y or N: ")
#Take input of the attendance
atten = int(input("enter the attendance of the student: "))

#checking the user input predicting output accordingly

if medical_cause == 'Y': #cheking the condition 1
    print ("You are allowed")
else:
    if atten>=75:  #cheking the condition 2
        print ("Allowed")
    else:
        print ("Not allowed")