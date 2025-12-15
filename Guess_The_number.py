import random
n=random.randint(1,100)
a=-1
Guesses=0
while(a!=n):
    Guesses+=1
    a=int(input('Enter the number you guessed :'))
    if a>n:
        print('Make it lower.')
    else:
        print('Make it higher.')
print(f"Guessed the number {n} correctly in {Guesses} Guesses.")