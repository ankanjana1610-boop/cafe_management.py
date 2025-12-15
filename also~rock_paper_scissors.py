import random

def gameWin(comp,you):
    if comp==you:
       return None
    elif comp=='R':
        if you=='S':
          return False
        elif you=='P':
           return True
    elif comp=='P':
         if you=='R':
           return False
         elif you=='S':
           return True
    elif comp=='S':
         if you=='P':
          return False
         elif you=='R':
            return True
      
comp=("comp turn:Rock(R),Paper(P),Scissor(S)?")
randomin=random.randint(1,3)
if randomin==1:
     comp='R'
elif randomin==2:
     comp='P'
elif randomin==3:
     comp='S'
you=input("your turn:Rock(R),Paper(P),Scissor(S)?\n")
a=gameWin(comp,you)

print(f"computer chose:{comp}\nYou chose:{you}")
if a==None:
    print("It's a Tie")
elif a==True:
     print("You Won!")
else:
    print("You Lost!")