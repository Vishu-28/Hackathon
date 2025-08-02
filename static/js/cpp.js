// cquiz.js
const cppQuiz = [
    {
        question: "Which of the following is a correct way to declare a variable in C++?",
        options: ["int x;", "var x;", "let x;", "x: int;"],
        answer: "int x;"
    },
    {
        question: "What is the correct syntax to output 'Hello, World!' in C++?",
        options: ["printf('Hello, World!');", "cout << 'Hello, World!';", "System.out.println('Hello, World!');", "echo 'Hello, World!';"],
        answer: "cout << 'Hello, World!';"
    },
    {
        question: "Which of the following is the correct header file for input/output in C++?",
        options: ["#include <iostream>", "#include <stdio.h>", "#include <input.h>", "#include <stream.h>"],
        answer: "#include <iostream>"
    },
    {
        question: "What does the `main()` function in C++ do?",
        options: ["It defines the entry point of the program.", "It defines the main menu.", "It runs the background processes.", "None of the above."],
        answer: "It defines the entry point of the program."
    }
];

function loadQuiz() {
    const quizContainer = document.getElementById("quiz-container");
    let quizHTML = "<ul>";

    cppQuiz.forEach((quiz) => {
        quizHTML += `<li><strong>${quiz.question}</strong><ul>`;
        cppQuiz.options.forEach((option) => {
            quizHTML += `<li>${option}</li>`;
        });
        quizHTML += `</ul></li>`;
    });

    quizHTML += "</ul>";
    quizContainer.innerHTML = quizHTML;
}
