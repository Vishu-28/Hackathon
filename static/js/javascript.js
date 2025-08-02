// javascriptquiz.js
const jsQuiz = [
    {
        question: "What is the correct way to declare a variable in JavaScript?",
        options: ["var x;", "let x;", "const x;", "all of the above"],
        answer: "all of the above"
    },
    {
        question: "Which of the following is a valid JavaScript function declaration?",
        options: ["function myFunction()", "function:myFunction()", "myFunction() function", "myFunction() : function"],
        answer: "function myFunction()"
    },
    {
        question: "Which symbol is used to assign a value to a variable in JavaScript?",
        options: ["=", "==", "===", "->"],
        answer: "="
    },
    {
        question: "What is the result of the following code: `console.log(2 + '2')`?",
        options: ["4", "22", "NaN", "undefined"],
        answer: "22"
    }
];

function loadQuiz() {
    const quizContainer = document.getElementById("quiz-container");
    let quizHTML = "<ul>";

    jsQuiz.forEach((quiz) => {
        quizHTML += `<li><strong>${quiz.question}</strong><ul>`;
        quiz.options.forEach((option) => {
            quizHTML += `<li>${option}</li>`;
        });
        quizHTML += `</ul></li>`;
    });

    quizHTML += "</ul>";
    quizContainer.innerHTML = quizHTML;
}
