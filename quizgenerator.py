import random 
import json # used to load some files 

def loadquestions():
   with open("questions.json", "r") as file: # opening the file
      questions = json.load(file)["questions"] # reading the value stored under the "questions" key in the dictionary in json file and storing into questions
   return questions

def getrandomquestions(questions, numQuestions):
   if(numQuestions > len(questions)):
      numQuestions = len(questions) # avoiding an out-of-bounds error
   random_questions = random.sample(questions, numQuestions)
   return random_questions

def askQuestions(question):
   print(question["question"])
   for i, option in enumerate(question["options"]):
      print(str(i + 1) + ".", option)
   
   number = int(input("Enter you number: "))
   if(number < 1 or number > len(question["options"])):
      print("Invalid number. Wrong answer.")
      return False
   correctans = question["options"][number - 1] == question["answer"]
   if correctans:
      print("Correct!")
   else:
      print("Wrong :(\nCorrect answer was: ", question["answer"])
   return correctans

questions = loadquestions()
randomQuestions = getrandomquestions(questions, 2)
correct = 0

for question in questions:
   isCorrect = askQuestions(question)
   if isCorrect:
      correct += 1

print("You got", correct, "answers correct!")





