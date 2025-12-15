import random

Comp=random.choice([1,2,3])
youstr=input('Enter your Choice:').lower()
youdict={'r':1,'p':2,'s':3}
reversedict={1:'ROCK',2:'PAPER',3:'SCISSOR'}

you=youdict[youstr]
print(f'Computer chose: {reversedict[Comp]}\nYou chose: {reversedict[you]}')

if (Comp==you):
    print("It's a tie!")
else:
    if (Comp==1 and you==2):
      print('You won!')
    elif (Comp==2 and you==1):
      print('You lost!')
    elif (Comp==3 and you==1):
      print('You won!')
    elif (Comp==1 and you==3):
      print('You lost!')
    elif (Comp==3 and you==2):
      print('You lost!')
    elif (Comp==2 and you==3):
      print('You won!')