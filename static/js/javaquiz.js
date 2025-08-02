// javaquiz.js
const javaQuiz = [
    {
        question: "Which of the following is used to define a class in Java?",
        options: ["class MyClass {}", "define MyClass {}", "public class MyClass {}", "class: MyClass {}"],
        answer: "public class MyClass {}"
    },
    {
        question: "What is the default value of an instance variable in Java?",
        options: ["null", "0", "false", "undefined"],
        answer: "0"
    },
    {
        question: "Which of the following is used to create an object in Java?",
        options: ["new MyClass()", "MyClass.create()", "MyClass()", "None of the above"],
        answer: "new MyClass()"
    },
    {
        question: "Which method is used to start a thread in Java?",
        options: ["start()", "run()", "execute()", "launch()"],
        answer: "start()"
    }
];

function loadQuiz() {
    const quizContainer = document.getElementById("quiz-container");
    let quizHTML = "<ul>";

    javaQuiz.forEach((quiz) => {
        quizHTML += `<li><strong>${quiz.question}</strong><ul>`;
        javaQuiz.options.forEach((option) => {
            quizHTML += `<li>${option}</li>`;
        });
        quizHTML += `</ul></li>`;
    });

    quizHTML += "</ul>";
    quizContainer.innerHTML = quizHTML;
}
