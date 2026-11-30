# Conditional Statements in Python (if/elif/else)

grade = 40

if grade >= 50:
    print("You passed!")
else:
    print("You failed.")

print("Grading done.")

#%%

#elif
"""
A: 70+
B:60-69
C:50-59
F: less than 50
"""
grade = 70

if grade >= 70:
    print("You passed with an 'A'")
elif grade >= 60:
    print("You passed with an 'B'")
elif grade >= 50:
    print("You passed with an 'C'")    
else:
    print("You failed :(")

print("Grading done.")

#%%
#Nested if
sport = "Golf"
p1_score = 10
p2_score= 9

if sport == "Golf":
    print("Golf")
elif sport == "basketball":
    print("basketball")
else:
    print("Unknown sport")

#%%
sport = "Golf"
p1_score = 10
p2_score= 9

if sport.lower() == "golf":

    if p1_score == p2_score:
        print("It's a draw!")
    elif p1_score < p2_score:
        print("Player 1 wins")
    else:
        print("Player 2 wins!")

elif sport.lower() == "basketball":

    if p1_score == p2_score:
        print("It's a draw!")
    elif p1_score > p2_score:
        print("Player 1 wins")
    else:
        print("Unknown sport")

else:
    print("Unknown sport")

#%%

#Refactor
