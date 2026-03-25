class QuizGame:
    def __init__(self):
        self.score = 0
        self.questions = [
            ("What is the capital of India??","New Delhi"),
            ("What planet if known as the Red Planet??","Mars"),
            ("What is 7 + 5??","12"),
            ("Who wrote Harry Potter??","J.K Rowling"),
            ("What is the largest mammal??","Blue Whale"),
               ]  
    def ask_question(self,questions,answer):
        user = input(questions + "").lower() 
        if user == answer:
            print("Correct!!!")
            self.score += 1
        else:
            print("Incorrect!!!")

    def play(self):
        print("Welcome to the Quiz Game!!")
        for q,a in self.questions:
            self.ask_question(q,a)

            print()
        print("Quiz Over!!!!")
        print("Final Score: ",self.score)

game = QuizGame()
game.play()
