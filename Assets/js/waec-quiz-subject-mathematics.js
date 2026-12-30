function startQuiz(subject, difficulty) {
      // Redirect to quiz page with parameters
      const quizUrl = `/quizzes/papers/?exam=waec&subject=${subject}&difficulty=${difficulty}`;
      window.location.href = quizUrl;
    }
