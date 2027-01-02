/**
 * OAE news posts. To add one, copy a { } block, paste it at the top and change the words.
 * - id: a new number        - date: YYYY-MM-DD
 * - category: "JAMB", "Post-UTME", "Cut-Off" or "General"
 * - content: the post (you can use <br> or <strong>)
 * - link: a page on our site, or "" if none     - linkText: the words on the link
 * The newest date shows first. Posts older than 8 months go to "Older news" by themselves.
 */
const oaeNewsDatabase = [
    {
        id: 10,
        title: "Wounds to Wings: free notes on all 11 chapters",
        date: "2027-01-02",
        category: "JAMB",
        content: "Our guide to the 2027 JAMB novel is ready. Each chapter has a summary, the characters, exact details to remember and 30 questions. You can also take a random test from our bank of 1,500+ questions on the whole novel. Choose Easy, Medium or Hard.",
        link: "/quizzes/study-notes/english/wounds-to-wings/",
        linkText: "Open the novel guide"
    },
    {
        id: 9,
        title: "JAMB 2027 registration closes on 17 January",
        date: "2027-01-01",
        category: "JAMB",
        content: "Get your e-PIN by 15 January, then finish at an approved CBT centre by 17 January. The centres get crowded in the last days, so go early.",
        link: "/jamb/registration/",
        linkText: "See how to register"
    },
    {
        id: 8,
        title: "The JAMB novel for 2027 is Wounds to Wings",
        date: "2026-12-07",
        category: "JAMB",
        content: "It is by Samuel Adekoya, and it replaces The Lekki Headmaster. Every candidate will get questions on it in Use of English.",
        link: "/jamb/syllabus/english/",
        linkText: "Open the Use of English syllabus"
    },
    {
        id: 7,
        title: "The 2027 UTME is from 15 to 25 March",
        date: "2026-11-30",
        category: "JAMB",
        content: "This is about a month earlier than last year, so start your practice now. The mock is on 20 February, for those who chose it when they registered.",
        link: "/quizzes/practice/?exam=jamb",
        linkText: "Take a full mock"
    },
    {
        id: 6,
        title: "Direct Entry forms are out from 18 January to 10 March 2027",
        date: "2026-11-30",
        category: "JAMB",
        content: "Direct Entry is for students who already have A-Level, IJMB, JUPEB, NCE, OND or a similar result. It is not the same form as the UTME.",
        link: ""
    },
    {
        id: 5,
        title: "The lowest JAMB score for university in 2026/2027 is 150",
        date: "2026-05-11",
        category: "Cut-Off",
        content: "JAMB and the schools agreed on 150 for universities and colleges of nursing, and 100 for polytechnics. A school can ask for more than this, but not less.",
        link: "/admission/cut-off-marks/",
        linkText: "See cut-off marks by school"
    },
    {
        id: 2,
        title: "Federal Polytechnic Nekede ND screening, 2025/2026",
        date: "2025-08-01",
        category: "Post-UTME",
        content: "The school opened its 2025/2026 ND full-time screening for candidates who scored 120 and above and made it their first choice.",
        link: "/admission/schools/nekedepoly.html",
        linkText: "Read the school guide"
    },
    {
        id: 4,
        title: "UNILAG Post-UTME form, 2025/2026",
        date: "2025-07-15",
        category: "Post-UTME",
        content: "Registration was from 4 to 29 August 2025, for candidates who chose UNILAG first and scored 200 and above.",
        link: "/admission/schools/unilag.html",
        linkText: "Read the UNILAG guide"
    },
    {
        id: 3,
        title: "The lowest JAMB scores for 2025/2026",
        date: "2025-07-08",
        category: "Cut-Off",
        content: "JAMB and the schools agreed on 150 for universities, 140 for colleges of nursing, and 100 for polytechnics and colleges of education.",
        link: ""
    },
    {
        id: 1,
        title: "How to work out your aggregate",
        date: "2025-05-10",
        category: "General",
        content: "Your aggregate joins your JAMB score with your Post-UTME, your O'Level grades, or both. Each school does it in its own way, so choose your school first.",
        link: "/admission/aggregate-calculator/",
        linkText: "Work out my aggregate"
    }
];
