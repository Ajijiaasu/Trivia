import requests
import html

score = 0
tries = 3

api = "https://opentdb.com/api.php"
params = {
    "amount": 10,
    "type": "boolean",
    "difficulty": "medium"
}

response = requests.get(api, params=params)
response.raise_for_status()
data = response.json()
question_data = data["results"]

for question in question_data:
    question_text = question["question"]
    answers = question["correct_answer"]
    player = input(print(html.unescape(f"{question_text} True or False?")))

    if player == answers:
        score += 1
        print(f"Correct! Your score is {score}")   
    else:
        tries -= 1
        print(f"Incorrect. {tries} more tries.")

    if tries == 0:
        print(f"Game Over. Your score is {score}.")
        break
    
    if score == 10:
        print("Congratulations! You did it!")
        break