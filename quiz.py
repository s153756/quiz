import requests
import html

class Question:
    def __init__(self, category, questionStr, correctAnswerFlag):
        self.category = category
        self.questionStr = questionStr
        self.correctAnswerFlag = correctAnswerFlag


class Quiz:
    def __init__(self, numQuestions):
        self.apiUrl = "https://opentdb.com/api.php?difficulty=easy&type=boolean&amount="
        self.numQuestions = numQuestions
        self.questionsList = []
        self.loadQuestions(numQuestions)

    def loadQuestions(self, numQuestions):
        response = requests.get(self.apiUrl + str(numQuestions))

        if response.ok:
            data = response.json()
            results = data["results"]

            for q in results:
                category = q["category"]
                questionStr = html.unescape(q["question"])
                print(questionStr)  # Możesz usunąć, jeśli nie chcesz wyświetlać pytań od razu
                correctAnswerFlag = (q["correct_answer"].lower() in ['true', '1'])

                qObj = Question(category, questionStr, correctAnswerFlag)
                self.questionsList.append(qObj)

    def startQuiz(self):
        print("\nWelcome in Quiz!")
        numCorrectUserAnswers = 0
        n = 0
        numQuestions = len(self.questionsList)

        while n < numQuestions:
            q = self.questionsList[n]
            print("\nQuestion nr " + str(n+1) + ": " + q.questionStr)

            answer = input("Give correct answer (y/n): ").strip().lower()
            answerBool = (answer == "y")

            if answerBool == q.correctAnswerFlag:
                print("Correct!")
                numCorrectUserAnswers += 1
            else:
                print("Not correct!")

            n += 1

        print("\nNumber of correct answers:", numCorrectUserAnswers, "from", len(self.questionsList))


# Uruchomienie quizu
quiz = Quiz(10)
quiz.startQuiz()
