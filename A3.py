import random

class fruitquiz:
    def __init__(self):
        self.fruits={"Apple":"red",
                     "Orange":"orange",
                     "Mango":"yellow",
                     "Banana":"yellow",
                     "Cherry":"red"}

    def quiz(self):
        while True:
            fruit,color=random.choice(list(self.fruits.items()))

            print("What is the color of {} : ".format(fruit))
            user_ans=input()

            if(user_ans.lower()==color):
                print("Correct answer!")
            else:
                print("Wrong answer!")
            
            option=int(input("Enter 0 ,if u want to play again otherwise enter 1 :"))

            if (option):
                break

print("Welcome to FruitQuiz Game ")
fq=fruitquiz()
fq.quiz()