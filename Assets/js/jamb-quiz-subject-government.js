 function startQuiz(subject, difficulty) {
      // Redirect to quiz page with parameters
      const quizUrl = `/quizzes/practice/?exam=jamb&subject=${subject}&difficulty=${difficulty}`;
      window.location.href = quizUrl;
    }