# Real past papers (WAEC, NECO, GCE, NABTEB)

1. Make a file here named `exam/subject-year.json`, for example `waec/biology-2024.json`.
2. Copy this shape. `answer` counts from 0, so 0 is A, 1 is B, 2 is C and 3 is D.

```json
{
  "objective": [
    { "question": "Which organelle releases energy?", "options": ["Nucleus", "Mitochondrion", "Ribosome", "Vacuole"], "answer": 1, "explanation": "Respiration takes place in the mitochondrion.", "topic": "Cell biology" }
  ],
  "theory": [
    { "question": "(a) Define a cell.\n(b) List three organelles.", "answer": "(a) The basic unit of life.\n(b) Nucleus, mitochondrion, ribosome.", "marks": 10, "topic": "Cell biology" }
  ]
}
```

3. Run `python3 tools/build_questions.py`. It checks every question and tells you what is wrong.

The paper then shows on the website with its real year.

The JAMB novel works the same way: put a list of objective questions in `quizzes/data/extra/novel.json`. Once there are 10 or more, the JAMB mock uses them.
