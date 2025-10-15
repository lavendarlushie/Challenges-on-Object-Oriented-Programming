class flashcard:
    def __init__(self,word,meanings):
        self.word=word
        self.meanings=meanings

    def __str__(self):
        return self.word+'('+self.meanings+')'
    
flash=[]
print("Welcome to Flash Card Application")

while True:
    word=input("Enter the name you want to add flashcards : ")
    meanings=input("Enter the meaning of the name : ")
    flash.append(flashcard(word,meanings))
    option=int(input("Enter 0 , if you want to add another flashcard otherwise enter 1 : "))

    if (option):
        break

print("\n Your Flashcards")
for i in flash:
    print(">",i)