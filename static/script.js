const questions = [
    {
        question: "When studying, what helps you most?",
        options: [
            { text: "Diagrams and images", value: "visual" },
            { text: "Listening and discussions", value: "auditory" },
            { text: "Reading and writing notes", value: "reading" },
            { text: "Hands-on practice", value: "kinesthetic" }
        ]
    },
    {
        question: "You remember people best by:",
        options: [
            { text: "Their face or where you meet them", value: "visual" },
            { text: "Their voice or accent", value: "auditory" },
            { text: "Their name written down", value: "reading" },
            { text: "Interacting with them in person", value: "kinesthetic" }
        ]
    },
    {
        question: "What do you prefer in class?",
        options: [
            { text: "Slides and visuals", value: "visual" },
            { text: "Lectures and discussion", value: "auditory" },
            { text: "Textbooks and notes", value: "reading" },
            { text: "Activities and labs", value: "kinesthetic" }
        ]
    },
    {
        question: "What do you do when you are confused?",
        options: [
            { text:"Seeing it demonstarted visually", value: "visual" },
            { text:"Talking it through with someone", value: "auditory" },
            { text: "Reading step by step instructions", value: "reading" },
            { text: "Trying it out yourself", value: "kinesthetic" }
      ]
    },
    {
        question: "You are given a brand-new board game. What do you do first?",
        options: [
            { text:"Study the board layout/pieces", value: "visual" },
            { text:"Ask someone to explain the rules", value: "auditory" },
            { text: "Read the instruction booklet carefully", value: "reading" },
            { text: "Start playing and figure it out as you go", value: "kinesthetic" }
      ]
    },
    {
        question: "What makes information stick for you?",
        options: [
            { text:"Seeing patterns", value: "visual" },
            { text:"Hearing repition", value: "auditory" },
            { text: "Writing it down", value: "reading" },
            { text: "Using it in real life", value: "kinesthetic" }
      ]
    },
    {
        question: "You understand a math concept once you:",
        options: [
            { text:"See it graphed", value: "visual" },
            { text:"Have someone explain the reasoning", value: "auditory" },
            { text: "Read the steps", value: "reading" },
            { text: "Solve several problems yourself", value: "kinesthetic" }
      ],
        isTieBreaker: true
    }
];

let currentQuestion = 0;
const answers = [];
const categoryScores = {
    "visual": 0,
    "auditory": 0,
    "reading": 0,
    "kinesthetic": 0
};

const questionEl = document.getElementById("question");
const optionsEl = document.getElementById("options");
const formEl = document.getElementById("quizForm");

function getTiedCategories() {
    const scores = Object.values(categoryScores);
    const maxScore = Math.max(...scores);
    return Object.keys(categoryScores).filter(cat => categoryScores[cat] === maxScore);
}

function loadQuestion() {
    optionsEl.innerHTML = "";

    const q = questions[currentQuestion];
    questionEl.textContent = q.question;

    let optionsToShow = q.options;
    
    // If this is the tie-breaker question and there are tied categories, filter options
    if (q.isTieBreaker && currentQuestion === questions.length - 1) {
        const tiedCategories = getTiedCategories();
        if (tiedCategories.length > 1) {
            optionsToShow = q.options.filter(opt => tiedCategories.includes(opt.value));
        }
    }

    optionsToShow.forEach(opt => {
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = "quiz-option";
        btn.textContent = opt.text;

        btn.onclick = () => {
            answers.push(opt.value);
            categoryScores[opt.value]++;
            currentQuestion++;

            if (currentQuestion < questions.length) {
                loadQuestion();
            } else {
                submitQuiz();
            }
        };

        optionsEl.appendChild(btn);
    });
}

function submitQuiz() {
    answers.forEach((ans, i) => {
        const input = document.createElement("input");
        input.type = "hidden";
        input.name = `q${i}`;
        input.value = ans;
        formEl.appendChild(input);
    });

    formEl.submit();
}

loadQuestion();


