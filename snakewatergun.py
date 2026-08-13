import random

choices = ['snake', 'water', 'gun']
user = input("Enter your choice (snake/water/gun): ").lower()
if(user not in choices):
    print("Invalid choice! Please choose snake, water, or gun."print())
else:
    computer=random.choice(choices)
    print(f"Computer chose: {computer}")
    if(user==computer):
        print("It's a tie!")
    elif(user=='snake' and computer=='water'):
        print("You win! Snake drinks water.")
    elif(user=='water' and computer=='gun'):
        print("You win! Water douses gun.")
    elif(user=='gun' and computer=='snake'):
        print("You win! Gun kills snake.")
    else:
        print("You lose! Better luck next time.")   
