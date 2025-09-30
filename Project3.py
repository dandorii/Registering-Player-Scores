#School project na hindi ko siya masolve during logprog time so ito yung ginawa ko
Team = int(input("Enter a Number of Teams: "))
Player = int(input("Enter a Number of Players: "))

print(f"Number of Teams: {Team}")
print(f"Number of Players: {Player}")
highest_Average = 0
highest_Player = 0
highest_score = 0
highest_Team = 0

for Teams in range(Team):
    print(f"Team {Teams + 1}")
    print("Scores: ")
    total = 0
    for Players in range(Player):
     score = int(input(f"Player {Players + 1}: "))
     total += score

     if score > highest_score:
        highest_score = score
        highest_Player = score
        highest_Player = Players + 1
        highest_Team = Teams + 1
         
    average = total / Player
    print(f"Average Score: {average:.2f}")
      
    if average > highest_Average:
        highest_Average = average 

print(f"Winning Team: Team{Team} with the highest average of {highest_Average:.2f}")
print(f"Highest Scorer: Player{highest_Player} of Team{highest_Team} with a score of {highest_score}")
    


   


