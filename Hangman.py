print("----------Hangman----------")
print("Start guessing!!!!")
word='india'
guess=''
attempt=10


while attempt>0:
    fail=0
    for char in word:
        if char in guess:
            print(char)
        else:
            print("_")
            fail+=1
        
    if fail==0:
        print(f"You won the game")
        break
    attempts=input("Guess the character:")
    guess+=attempts

    
    if attempts not in word:
        attempt-=1
        print("Wrong")
        print("You now have ",attempt,"attempts remaining")
        if attempt==0:
            print(f"You dont have more attempts left,the word was{word}")
