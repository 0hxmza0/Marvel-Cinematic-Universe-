#Q1

file_name = input("Enter filename: ") # Prompts the user to enter a filename and stores it.

print("<< WELCOME TO THE SHIELD DATABASE >>\n") # Prints a welcome message.

movie = [] # Setting an empty list to store movie titles.
date = []  # Setting an empty list to store release years.

with open(file_name, 'r') as file: # Opens the specific file in read mode.
    for line in file: # Goes through each line in the file.
        seperation = line.strip() # Removes leading whitespace from the line.
        seperation = seperation.split(",") # Splits the line by comma into a list.
        movie.append(seperation[0]) # Appends the all the movie titles to the 'movie' list.
        date.append(seperation[1]) # Appends the all the release years to the 'date' list.

print(movie) # Prints the list of movie titles.
print(date)  # Prints the list of release years.

#Q2

for i in range(len(movie)): # Loops through the 'movie' list using its index.
    order = movie[i] + ' ' + date[i] # Concatenates movie title and release year.
    print(str(i + 1) + '. ' + order) # Prints the numbered list of movies and their years in order starting from 1 to how many there are.

pick_number = int(input("\nEnter a number between 1-9: ")) # Asks the user to enter a number and converts it to an integer.

print('The movie is', movie[pick_number - 1]) # Prints the movie title corresponding to the user's number.

guess = input("\nGuess the release year: ") # Asks the user to enter a guess for the release year of the movie chosen .

if guess == date[pick_number - 1]: # Checks if the guess matches the correct release year.
    print("Correct! Well done, Agent!") # Prints a success message if correct.
else:
    print("Sorry, that is incorrect. The correct year is", date[pick_number - 1]) # Prints an incorrect message and shows the actual correct year.

#Q3

for i in range(len(movie)):  # Loops through the 'movie' list using its index.
    order = movie[i]  # Gets the movie title of the current index.
    print(str(i + 1) + '. ' + order)  # Prints the numbered list of movie titles only.

same = True  # Setting a boolean variable to control the loop for correct movie input.

while same:  # Loop continues as long as an existing movie title has not been entered.
    guess = input("\nEnter a movie: ")  # Prompts the user to enter a movie title.
    if guess in movie:  # Checks if the entered movie title is in the 'movie' list.
        same = False  # If found, then setting the 'same' to False to exit the loop.
    else:
        print("Invalid")  # If not found, print "Invalid" and loop continues.

attempt = 0  # Initializes a counter for guessing attempts.
correct_year = int(date[movie.index(guess)])  # Retrieves the correct release year for the chosen movie.
valid = False  # Initializes a boolean flag, indicating an incorrect guess.

while attempt < 3 and not valid:  # Loop allows up to 3 attempts or until a correct guess.
    print("\nAttempt " + str(attempt + 1))  # Displays the current attempt number.

    if attempt == 1: # Checks if it's the second attempt.
        print("The guess is lower" if release < correct_year else "The guess is higher") # Provides a hint based on the previous guess.
    elif attempt == 2: # Checks if it's the third attempt.
        hint = str(correct_year)[:3] + "*"  # Generates a hint of the correct year with asterisk substituting the last digit for example 2011 will be show as 201*
        print("Hint:", hint) # Prints the hint.

    release = int(input("Guess the release year: "))  # Asks the user to enter a guess for the movie's correct release year.

    if release == correct_year:  # Checks if the current guess is correct.
        print("Correct! Well done, Agent!")  # Prints a success message.
        valid = True  # Sets 'valid' to True to exit the loop.
    else:
        attempt += 1  # Increases the attempt counter by one if it is incorrect incorrect.

if not valid:  # If all 3 attempts were used incorrectly.
    print("Sorry, you've used all attempts. The correct year was", correct_year) #Tells the user and reveals the correct year.

#Q4

for i in range(len(movie)):  # Loops through the 'movie' list using its index.
    order = movie[i]  # Gets the movie title of the current index.
    print(str(i + 1) + '. ' + order)  # Prints the numbered list of movie titles only.


score_list = []  # Setting an empty list to keep track of scores per round.
final_score = 0  # Setting the total cumulative score.
again = True  # Creating a boolean variable to control the main game loop.

while again:  # Main game loop, continues as long as the user wants to play.
    guess = input("\nEnter a movie: ")  # Asks the user for a movie title to start a new round.

    while guess not in movie:  # Loop to validate the movie input.
        print("Invalid movie. Please try again.") # Error message for invalid movie.
        guess = input("Enter a movie: ") # Asks the user to guess again until that movie exists.

    correct_year = int(date[movie.index(guess)])  # Gets the correct release year for the chosen movie.
    attempt = 0  # Resets the attempt counter for the current round.
    right = False  # Sets a boolean flag showing if the guess is correct for the round.
    prev_guess = 0 # Stores the previous incorrect guess for hint purposes.

    while attempt < 3 and not right:  # Inner loop for guessing the year (up to 3 attempts).
        print("\nAttempt", attempt + 1)  # Prints the current attempt number.

        if attempt == 1: # If it's the second attempt.
            print("Your guess is lower" if prev_guess < correct_year else "Your guess is higher") # Provides a hint about the previous guess being lower or higher.
        elif attempt == 2: # If it's the third and final attempt.
            hint = str(correct_year)[:3] + "*"  # Creates a hint of the first 3 digits of the year and the last one substituted with asterisk.
            print("Hint:", hint) # Prints the hint.

        guess_year = int(input("Guess the release year: "))  # Prompts for the release year guess.

        if guess_year == correct_year:  # Checks if the current guess is correct.
            print("Correct! Well done, Agent!") # Prints a success message.
            score = 3 - attempt  # Calculates score based on attempts (3, 2, or 1 point).
            score_list.append(score) # Adds the score to the list.
            right = True  # Sets 'right' to True to exit the inner loop.
        else:
            prev_guess = guess_year  # Stores the current incorrect guess.
            attempt += 1  # Adds to the attempt counter.

    if not right:  # If the user didn't guess correctly within 3 attempts.
        print("Sorry, you've used all attempts. The correct year was", correct_year) # Tells the user and reveals the answer.
        score_list.append(0) # Adds 0 to the score list for this round.

    final_score = sum(score_list)  # Calculates the total score.
    print('\nYour total score is', final_score) # Displays the current total score.

    do_it = input("Do you want to continue (y/n): ") # Asks if the user wants to play another round.
    if do_it != 'y': # If the user enters anything other than 'y'.
        again = False # Sets 'again' to False to terminate the main game loop.

print("\nGame Over! Your final score is", final_score) # Prints "Game Over" and the final score.

print("Your rank is", end=" ") # Prints "Your rank is " without a newline.
if final_score >= 16: # Checks final score for ranking.
    print("Guardian of the MCU Timeline") # Assigns highest rank.
elif final_score >= 11: # Checks for second highest rank.
    print("Earth's Mightiest Hero") # Assigns second highest rank.
elif final_score >= 6: # Checks for third rank.
    print("Avenger in Training") # Assigns third rank.
else: # For scores less than 6.
    print("S.H.I.E.L.D. Recruit") # Assigns lowest rank.