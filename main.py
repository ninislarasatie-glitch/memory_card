from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton,
    QGroupBox, QRadioButton, QButtonGroup,
    QHBoxLayout, QVBoxLayout,
)
from random import randint, shuffle


class Question():
    # on correct answer and three incorrect answers
    def __init__(self, question, right_answer, wrong1, wrong2, wrong3):
        # all lines must be given when creating the object
        self.question = question
        self.right_answer = right_answer
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3


app = QApplication([])


# List of questions

question_list = []

question_list.append(
    Question(
        'Yakut national house',
        'Urasa',
        'Igloo',
        'Khata',
        'Yurta'
    )
)

question_list.append(
    Question(
        'What color is not on the American flag?',
        'Green',
        'Red',
        'White',
        'Blue'
    )
)

question_list.append(
    Question(
        'What is the smallest continent?',
        'Australia',
        'Asia',
        'Europe',
        'Africa'
    )
)


# Window

window = QWidget()
window.setWindowTitle("Memory Card")
window.resize(400, 250)


# Question

label_question = QLabel("Which nationality does not exist?")
label_question.setAlignment(Qt.AlignCenter)


# Button

answer = QPushButton("Reply")


# Group Box

RadioGroupBox = QGroupBox("Answer options")


# Radio Buttons (options)

answer1 = QRadioButton("Enets")
answer2 = QRadioButton("Smurf")
answer3 = QRadioButton("Chulyms")
answer4 = QRadioButton("Aleuts")


# Button Group

RadioGroup = QButtonGroup()
RadioGroup.addButton(answer1)
RadioGroup.addButton(answer2)
RadioGroup.addButton(answer3)
RadioGroup.addButton(answer4)


# Layout answers (2 x 2)

line1 = QHBoxLayout()
line1.addWidget(answer1)
line1.addWidget(answer2)

line2 = QHBoxLayout()
line2.addWidget(answer3)
line2.addWidget(answer4)

answers_layout = QVBoxLayout()
answers_layout.addLayout(line1)
answers_layout.addLayout(line2)

RadioGroupBox.setLayout(answers_layout)


# Result panel

AnsGroupBox = QGroupBox('Test Result')

lb_Result = QLabel('Are you correct or not?')
lb_Correct = QLabel('The answer will be here!')


# Layout for result

layout_res = QVBoxLayout()

layout_res.addWidget(
    lb_Result,
    alignment=(Qt.AlignLeft | Qt.AlignTop)
)

layout_res.addWidget(
    lb_Correct,
    alignment=Qt.AlignHCenter,
    stretch=2
)

AnsGroupBox.setLayout(layout_res)


# Main layout

layout_line1 = QHBoxLayout()
layout_line1.addWidget(label_question)

layout_line2 = QHBoxLayout()
layout_line2.addWidget(RadioGroupBox)
layout_line2.addWidget(AnsGroupBox)

AnsGroupBox.hide()


layout_line3 = QHBoxLayout()
layout_line3.addStretch()
layout_line3.addWidget(answer)
layout_line3.addStretch()


layout_card = QVBoxLayout()
layout_card.addLayout(layout_line1)
layout_card.addLayout(layout_line2)
layout_card.addLayout(layout_line3)


# Show result

def show_result():
    RadioGroupBox.hide()
    AnsGroupBox.show()
    answer.setText('Next Question')


# Show question

def show_question():
    RadioGroupBox.show()
    AnsGroupBox.hide()
    answer.setText('Reply')

    # Reset radio buttons

    RadioGroup.setExclusive(False)

    answer1.setChecked(False)
    answer2.setChecked(False)
    answer3.setChecked(False)
    answer4.setChecked(False)

    RadioGroup.setExclusive(True)


# Answers

answers = [
    answer1,
    answer2,
    answer3,
    answer4
]

# Ask question

def ask(q: Question):
    # function to randomize answers

    shuffle(answers)
    answers[0].setText(q.right_answer)
    answers[1].setText(q.wrong1)
    answers[2].setText(q.wrong2)
    answers[3].setText(q.wrong3)

    label_question.setText(q.question)
    lb_Correct.setText(q.right_answer)

    show_question()


# Show correct / wrong answer

def show_correct(res):
    lb_Result.setText(res)
    show_result()


# Check answer

def check_answer():

    if answers[0].isChecked():
        # Correct answer
        show_correct('Correct!')
        window.score += 1

        print(
            'Statistics\n'
            'Total questions:',
            window.total,
            '\n-Right answers:',
            window.score
        )

        print(
            'Rating:',
            (window.score / window.total * 100),
            '%'
        )

    elif (
        answers[1].isChecked()
        or answers[2].isChecked()
        or answers[3].isChecked()
    ):

        # Wrong answer

        show_correct('Wrong answer!')

        print(
            'Statistics\n'
            'Total questions:',
            window.total,
            '\n-Right answers:',
            window.score
        )

        print(
            'Rating:',
            (window.score / window.total * 100),
            '%'
        )


# Next question

def next_question():

    # Randomized question

    window.total += 1

    print(
        'Statistics\n'
        '-Total questions:',
        window.total,
        '\n-Right answers:',
        window.score
    )

    cur_question = randint(
        0,
        len(question_list) - 1
    )

    q = question_list[cur_question]

    ask(q)


# Button click

def click_answer():

    if answer.text() == 'Reply':
        check_answer()
    else:
        next_question()


# Window

window.setLayout(layout_card)
window.setWindowTitle('Memory Card')


# Connect button

answer.clicked.connect(click_answer)


# Score

window.score = 0
window.total = 0


# Start game

next_question()


# Show window

window.show()
app.exec()

