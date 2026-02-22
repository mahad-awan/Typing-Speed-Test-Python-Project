from time import *
import random as r

# Function to count mistakes
def mistake(paratest, usertest):
    error = 0
    for i in range(len(paratest)):
        try:
            if paratest[i] != usertest[i]:
                error += 1
        except:
            error += 1
    return error


# Function to calculate speed
def speed_time(time_s, time_e, userinput):
    time_delay = time_e - time_s
    time_R = round(time_delay, 2)
    speed = len(userinput) / time_R
    return round(speed)


# Main Program
while True:
    ck = input("Ready to test? (yes / no) : ")

    if ck.lower() == "yes":

        test = [
            "A paragraph is a self contained unit of discourse in writing dealing with a particular point or idea.",
            "My name is gaurav prajapat welcome to wscube tech jodhpur.",
            "Python is a powerful and easy to learn programming language."
        ]

        test1 = r.choice(test)

        print("\n***** Typing Speed Test *****\n")
        print(test1)
        print()

        time_1 = time()
        testinput = input("Enter : ")
        time_2 = time()

        print("\nResults:")
        print("Speed :", speed_time(time_1, time_2, testinput), "characters per second")
        print("Errors :", mistake(test1, testinput))
        print("-----------------------------------\n")

    elif ck.lower() == "no":
        print("Thank you for using Typing Speed Test 😊")
        break

    else:
        print("Invalid input! Please type yes or no.\n")