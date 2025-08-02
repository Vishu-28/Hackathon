<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Quiz</title>
    <link href="https://stackpath.bootstrapcdn.com/bootstrap/4.5.2/css/bootstrap.min.css" rel="stylesheet">
    <style>
        body {
            background-color: #f8f9fa;
            font-family: 'Roboto', sans-serif;
            background-image: url('https://img.freepik.com/free-photo/top-view-alphabet-letters-frame_23-2148718188.jpg?t=st=1733509210~exp=1733512810~hmac=d90fef1399dafd241adc0f684abe226d366324a0107816e5dc040f884099b48a&w=1380');
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            height: 100vh; /* Full viewport height */
            display: flex;
            justify-content: center; /* Horizontally center */
            align-items: center; /* Vertically center */
        }
        .container {
            margin-top: 50px;
            max-width: 800px; /* Increased max-width for larger quiz box */
            width: 100%; /* Take full width but capped at 800px */
            padding: 30px; /* Increased padding */
            background-color: rgba(255, 255, 255, 0.8); /* Slight background overlay */
            border-radius: 15px;
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
        }
        h2 {
            color: #343a40;
            font-weight: bold;
            font-family: 'Arial', sans-serif;
            text-align: center;
        }
        .quiz-question {
            margin-bottom: 30px; /* Increased margin */
        }
        .btn-next {
            background-color: #6a0dad; /* Purple button color */
            border: none;
            border-radius: 25px; /* Rounded corners */
            color: #fff; /* White text */
            font-size: 1.2rem; /* Reduced font size */
            padding: 12px 30px; /* Reduced padding for smaller dimensions */
            transition: background-color 0.3s;
            margin-top: 20px; /* Space from quiz options */
            margin-left: 10px; /* Positioned slightly to the right of the quiz box */
        }
        .btn-next:hover {
            background-color: #4b0082; /* Darker purple on hover */
            color: #fff; /* Keep text white */
        }
        .form-check-label {
            font-size: 1.3rem; /* Slightly larger font for options */
            margin-bottom: 20px; /* Increased margin for options */
        }
    </style>
</head>
<body>
    <div class="container mt-5">
        <h2>Quiz</h2>
        <div id="quiz-container" class="quiz-question"></div>
    </div>

    <script>
        const quizData = [
            {
                question: "What is the correct syntax to output 'Hello World' in Python?",
                options: [
                    "echo('Hello World')",
                    "print('Hello World')",
                    "console.log('Hello World')",
                    "printf('Hello World')"
                ],
                correctAnswer: 1
            },
            {
                question: "Which of the following is not a data type in Python?",
                options: [
                    "int",
                    "str",
                    "char",
                    "list"
                ],
                correctAnswer: 2
            },
            {
                question: "How do you create a function in Python?",
                options: [
                    "function myFunction()",
                    "def myFunction()",
                    "create myFunction()",
                    "def function myFunction()"
                ],
                correctAnswer: 1
            }
        ];

        let currentQuestionIndex = 0;
        let score = 0;

        // Load the current question
        function loadQuestion() {
            const quizContainer = document.getElementById("quiz-container");
            const questionData = quizData[currentQuestionIndex];

            let questionHTML = `<h3>Question ${currentQuestionIndex + 1}: ${questionData.question}</h3>`;

            questionData.options.forEach((option, index) => {
                questionHTML += `
                    <div class="form-check">
                        <input class="form-check-input" type="radio" name="option" value="${index}" id="option${index}">
                        <label class="form-check-label" for="option${index}">${option}</label>
                    </div>
                `;
            });

            questionHTML += `<button class="btn btn-next" onclick="submitAnswer()">Next</button>`;

            quizContainer.innerHTML = questionHTML;
        }

        // Submit the selected answer
        function submitAnswer() {
            const selectedOption = document.querySelector('input[name="option"]:checked');

            if (selectedOption) {
                const answerIndex = parseInt(selectedOption.value);
                if (answerIndex === quizData[currentQuestionIndex].correctAnswer) {
                    score++;
                }
                currentQuestionIndex++;

                if (currentQuestionIndex < quizData.length) {
                    loadQuestion();
                } else {
                    displayScore();
                }
            } else {
                alert("Please select an answer before proceeding.");
            }
        }

        // Display the score and feedback
        function displayScore() {
            const quizContainer = document.getElementById("quiz-container");
            const totalQuestions = quizData.length;
            const percentage = (score / totalQuestions) * 100;
            let feedback = "";

            if (percentage < 30) {
                feedback = "Better luck next time!";
            } else if (percentage >= 31 && percentage <= 50) {
                feedback = "Can do better.";
            } else if (percentage >= 51 && percentage <= 80) {
                feedback = "Good!";
            } else if (percentage > 80) {
                feedback = "Excellent!";
            }

            quizContainer.innerHTML = `
                <h3>Your score: ${score} out of ${totalQuestions}</h3>
                <h3>Percentage: ${percentage.toFixed(2)}%</h3>
                <h3>${feedback}</h3>
            `;
        }

        // Load the first question when the page loads
        window.onload = loadQuestion;
    </script>
</body>
</html>
