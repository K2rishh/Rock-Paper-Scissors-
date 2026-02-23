import random
while True:
 print("===================\nRock Paper Scissors\n===================")
 print("1) Rock\n2) Paper\n3) Scissors\n")
 q =int(input("Pick a number ?: "))
 a = random.randint(1,3)
 if q == 1:
    user_choice = "rock"
 elif q == 2:
    user_choice = "paper"
 elif q == 3:
    user_choice = "scissors"

 if a == 1:
    cpu_choice = "rock"
 elif a == 2:
    cpu_choice = "paper"
 elif a == 3:
    cpu_choice = "scissors"
 print("\nYou chose:", user_choice)
 print("CPU chose:", cpu_choice, "\n")
 if q == 1 and a == 1:
    print("Draw")
 elif q == 1 and a == 2:
    print("The computer won!")
 elif q == 1 and a == 3:
    print("You won!")
 elif q == 2 and a == 1:
    print("You won!")
 elif q == 2 and a == 2:
    print("Draw")
 elif q == 2 and a == 3:
    print("The computer won!")
 elif q == 3 and a == 1:
    print("The computer won!")
 elif q == 3 and a == 2:
    print("You won!")
 elif q == 3 and a == 3:
    print("Draw")
 q2 = input("\nwanna try again? y/n?: ")
 if q2 != "y":
    break


