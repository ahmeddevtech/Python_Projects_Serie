import random

user_wins = 0
computer_wins = 0
user_loses = 0
computer_loses = 0
ties = 0
options = ['rock','paper','scissors']

while True:
  user_input = input("Type Rock/paper/Scissors or Q to quit : ").lower()
  if user_input == "q":
    break
  if user_input not in options:
    continue
  random_number = random.randint(0,2)
  # rock: 0, paper: 1, scissors: 2
  computer_pick = options[random_number]
  print('Computer picked', computer_pick + ".")
  if user_input == "rock" and computer_pick == "scissors":
    print('You won!')
    user_wins += 1
    computer_loses += 1
  elif user_input == "paper" and computer_pick == "rock":
    print('You won!')
    user_wins += 1
    computer_loses += 1
  elif user_input == "scissors" and computer_pick == "paper":
    print('You won!')
    user_wins += 1
    computer_loses += 1
  elif user_input == computer_pick:
    print('Tie.')
    ties += 1
  elif user_input == "scissors" and computer_pick == "rock":
    print('You won!')
    computer_wins += 1
    user_loses += 1
  elif user_input == "rock" and computer_pick == "paper":
    print('You won!')
    computer_wins += 1
    user_loses += 1
  elif user_input == "paper" and computer_pick == "scissors":
    print('You won!')
    computer_wins += 1
    user_loses += 1

print('You      : won', user_wins, "| lost", user_loses, '| ties', ties, '.')
print('computer : won', computer_wins, "| lost", computer_loses,'| ties', ties, '.')
print("Goodbye!")