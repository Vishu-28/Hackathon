// cquiz.js
const cQuiz = [
    {
        question: "Which of the following is used to define a function in C?",
        options: ["function myFunc()", "int myFunc()", "void myFunc()", "myFunc()"],
        answer: "int myFunc()"
    },
    {
        question: "What is the correct syntax to output 'Hello, World!' in C?",
        options: ["printf('Hello, World!');", "echo 'Hello, World!';", "cout << 'Hello, World!';", "print('Hello, World!');"],
        answer: "printf('Hello, World!');"
    },
    {
        question: "What does the following code do in C: `int a = 10; a++;`",
        options: ["Increments the value of a", "Decrements the value of a", "Sets a to 10", "None of the above"],
        answer: "Increments the value of a"
    },
    {
        question: "Which header file is used for input/output operations in C?",
        options: ["<stdio.h>", "<iostream>", "<conio.h>", "<stdio>"],
        answer: "<stdio.h>"
    }
];

function loadQuiz() {
    const quizContainer = document.getElementById("quiz-container");
    let quizHTML = "<ul>";

    cQuiz.forEach((quiz) => {
        quizHTML += `<li><strong>${quiz.question}</strong><ul>`;
        cQuiz.options.forEach((option) => {
            quizHTML += `<li>${option}</li>`;
        });
        quizHTML += `</ul></li>`;
    });

    quizHTML += "</ul>";
    quizContainer.innerHTML = quizHTML;
}
