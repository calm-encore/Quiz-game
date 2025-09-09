# a quiz game which asks random questions from user 
import random 
quiz_questions = {
        "What is the capital of France?": "Paris",
        "Which planet is known as the Red Planet?": "Mars",
        "Who wrote the play 'Romeo and Juliet'?": "Shakespeare",
        "What is the largest mammal in the world?": "Blue whale",
        "In which year did World War II end?": "1945",
        "Which element has the chemical symbol 'O'?": "Oxygen",
        "Who painted the Mona Lisa?": "Da Vinci",
        "Which is the smallest prime number?": "2",
        "What is the currency of Japan?": "Yen",
        "Which language has the most native speakers?": "Mandarin",
        "Which organ in the human body pumps blood?": "Heart",
        "Who was the first person to step on the Moon?": "Neil Armstrong",
        "Which gas do plants absorb from the atmosphere during photosynthesis?": "Carbon dioxide",
        "Which is the fastest land animal?": "Cheetah",
        "What is the square root of 64?": "8",
    }
    
def quiz(q_bank):
    ques = random.sample(list(q_bank.keys()),k = len(q_bank))
    score = 0

    print("Game Commences now....\nHave fun :)\nIncase you wanna exit, just say (Exit)")
    
    for q in ques:
        print(q)
        ansr = input("Enter your answer: ")
        if ansr.strip().lower() == "exit":
            print("See you next time...!")
            break
        ryt_ansr = q_bank[q].strip().lower()
        if ansr.lower() == ryt_ansr:
            print("Congrats...thats right!")
            score+=1
        else :
            print(f"Sorry wrong Answer :( Correct: {ryt_ansr}")
        
    print(f"Thanks for Playing, your Score -> {score}")

quiz(quiz_questions)       