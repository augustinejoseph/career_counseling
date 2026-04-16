"""
Career questionnaire — 40 items in order.

- **Q21–Q40** match the wording from the project brief (four stems each for choice
  questions; the loader adds a fifth \"Other (please describe)\" option).
- **Q1–Q20** are **Section 1–2** prompts in the same style. The brief text started at
  question 21; if you have canonical wording for 1–20, replace those dicts here.

Each multiple-choice row lists **four** option strings; `load_career_questionnaire`
appends the fifth \"Other\" option.
"""

from questionnaire.models import QuestionKind

EXPECTED_COUNT = 40

# Single ordered list: index order == display order (num 1 … 40).
CAREER_QUESTIONNAIRE: list[dict] = [
    # --- Section 1 — How you think and learn (Questions 1–10) ---
    {
        "num": 1,
        "category_slug": "career-section-1-learning",
        "category_name": "Section 1 — How you think (Q1–10)",
        "text": "1. When you're learning something new, what works best for you?",
        "kind": QuestionKind.CHOICE,
        "options": [
            "Reading and structuring notes on my own",
            "Watching someone demonstrate step by step",
            "Trying it hands-on until it clicks",
            "Talking it through with another person",
        ],
    },
    {
        "num": 2,
        "category_slug": "career-section-1-learning",
        "category_name": "Section 1 — How you think (Q1–10)",
        "text": "2. You stay most motivated when:",
        "kind": QuestionKind.CHOICE,
        "options": [
            "There's a clear deadline or grade",
            "I can see measurable progress",
            "The work visibly helps someone",
            "I have freedom to choose my approach",
        ],
    },
    {
        "num": 3,
        "category_slug": "career-section-1-learning",
        "category_name": "Section 1 — How you think (Q1–10)",
        "text": "3. Under real pressure, you tend to:",
        "kind": QuestionKind.CHOICE,
        "options": [
            "Make a careful plan and follow it",
            "Generate options and compare them quickly",
            "Talk to someone I trust before acting",
            "Move fast and adjust as I go",
        ],
    },
    {
        "num": 4,
        "category_slug": "career-section-1-learning",
        "category_name": "Section 1 — How you think (Q1–10)",
        "text": '4. When you judge whether an idea is "good," you lean on:',
        "kind": QuestionKind.CHOICE,
        "options": [
            "Logic, data, and evidence",
            "Whether it will work in the real world",
            "How creative or original it is",
            "How people will feel about it",
        ],
    },
    {
        "num": 5,
        "category_slug": "career-section-1-learning",
        "category_name": "Section 1 — How you think (Q1–10)",
        "text": "5. The feedback you find most useful is:",
        "kind": QuestionKind.CHOICE,
        "options": [
            "Specific, actionable corrections",
            "Encouragement that builds confidence",
            "Honest pushback in a debate",
            "Time to reflect on my own first",
        ],
    },
    {
        "num": 6,
        "category_slug": "career-section-1-learning",
        "category_name": "Section 1 — How you think (Q1–10)",
        "text": "6. When you're in a disagreement, you're most likely to:",
        "kind": QuestionKind.CHOICE,
        "options": [
            "Look for a workable compromise",
            "Hold firm if the facts are on my side",
            "Step away until emotions settle",
            "Address it directly and head-on",
        ],
    },
    {
        "num": 7,
        "category_slug": "career-section-1-learning",
        "category_name": "Section 1 — How you think (Q1–10)",
        "text": "7. For big life decisions, you trust most:",
        "kind": QuestionKind.CHOICE,
        "options": [
            "Research, pros/cons lists, and patience",
            "Instinct and lived experience",
            "Advice from people who know me well",
            "Trying things and learning by doing",
        ],
    },
    {
        "num": 8,
        "category_slug": "career-section-1-learning",
        "category_name": "Section 1 — How you think (Q1–10)",
        "text": "8. You get to know yourself best by:",
        "kind": QuestionKind.CHOICE,
        "options": [
            "Writing, journaling, or tracking patterns",
            "Long conversations with others",
            "Taking on challenges and seeing how I respond",
            "Quizzes, data, or structured reflection tools",
        ],
    },
    {
        "num": 9,
        "category_slug": "career-section-1-learning",
        "category_name": "Section 1 — How you think (Q1–10)",
        "text": "9. You feel bored at work fastest when:",
        "kind": QuestionKind.CHOICE,
        "options": [
            "The same tasks repeat without variation",
            "The goal or purpose is unclear",
            "I'm isolated from teammates or clients",
            "There's no room to experiment or create",
        ],
    },
    {
        "num": 10,
        "category_slug": "career-section-1-learning",
        "category_name": "Section 1 — How you think (Q1–10)",
        "text": "10. You're most quietly proud when:",
        "kind": QuestionKind.CHOICE,
        "options": [
            "I cracked a hard puzzle or problem",
            "Someone else's day got easier because of me",
            "I made something beautiful or memorable",
            "I delivered under pressure without drama",
        ],
    },
    # --- Section 2 — Interests and everyday energy (Questions 11–20) ---
    {
        "num": 11,
        "category_slug": "career-section-2-interests",
        "category_name": "Section 2 — Interests & energy (Q11–20)",
        "text": "11. The part of school or training you liked most was usually:",
        "kind": QuestionKind.CHOICE,
        "options": [
            "STEM — numbers, proofs, or how things work",
            "Words, languages, debate, or storytelling",
            "People, psychology, or community projects",
            "Making, designing, or fixing tangible things",
        ],
    },
    {
        "num": 12,
        "category_slug": "career-section-2-interests",
        "category_name": "Section 2 — Interests & energy (Q11–20)",
        "text": "12. After a draining week, you'd rather recharge by:",
        "kind": QuestionKind.CHOICE,
        "options": [
            "Quiet time alone with a book or hobby",
            "Talking or laughing with friends or family",
            "Practising a skill I care about",
            "Getting outside and moving my body",
        ],
    },
    {
        "num": 13,
        "category_slug": "career-section-2-interests",
        "category_name": "Section 2 — Interests & energy (Q11–20)",
        "text": "13. If you had a free Saturday for a side project, you'd pick:",
        "kind": QuestionKind.CHOICE,
        "options": [
            "Building something digital or technical",
            "Volunteering or mentoring",
            "Arts, performance, or writing",
            "Sports, outdoors, or hands-on craft",
        ],
    },
    {
        "num": 14,
        "category_slug": "career-section-2-interests",
        "category_name": "Section 2 — Interests & energy (Q11–20)",
        "text": "14. Extra responsibility (lead, captain, organiser) sounds:",
        "kind": QuestionKind.CHOICE,
        "options": [
            "Worth it if people respect the role",
            "Good only if I'll learn something useful",
            "Good for the next step on my CV or path",
            "Mostly stressful — I'd think carefully",
        ],
    },
    {
        "num": 15,
        "category_slug": "career-section-2-interests",
        "category_name": "Section 2 — Interests & energy (Q11–20)",
        "text": "15. In group work, you usually aim to be:",
        "kind": QuestionKind.CHOICE,
        "options": [
            "The coordinator who keeps things on track",
            "The specialist who owns the hardest piece",
            "An equal partner, splitting work fairly",
            "A solo contributor even inside a team",
        ],
    },
    {
        "num": 16,
        "category_slug": "career-section-2-interests",
        "category_name": "Section 2 — Interests & energy (Q11–20)",
        "text": "16. Recognition that would mean the most is:",
        "kind": QuestionKind.CHOICE,
        "options": [
            "Public praise or an award moment",
            "Private thanks from someone who matters",
            "More trust, scope, or better opportunities",
            "Letting the quality of the work speak for itself",
        ],
    },
    {
        "num": 17,
        "category_slug": "career-section-2-interests",
        "category_name": "Section 2 — Interests & energy (Q11–20)",
        "text": "17. When something doesn't go your way, you first:",
        "kind": QuestionKind.CHOICE,
        "options": [
            "Analyse what went wrong and adjust",
            "Sit with the feelings before deciding next steps",
            "Reach out to someone for perspective",
            "Try again quickly with a small tweak",
        ],
    },
    {
        "num": 18,
        "category_slug": "career-section-2-interests",
        "category_name": "Section 2 — Interests & energy (Q11–20)",
        "text": "18. Your ideal workplace vibe is closer to:",
        "kind": QuestionKind.CHOICE,
        "options": [
            "Calm, structured, and quiet",
            "Buzzing, collaborative, and social",
            "Flexible — a mix of solo focus and teamwork",
            "Highly autonomous — judge me on output",
        ],
    },
    {
        "num": 19,
        "category_slug": "career-section-2-interests",
        "category_name": "Section 2 — Interests & energy (Q11–20)",
        "text": "19. For the next few years of your career, you'd lean toward:",
        "kind": QuestionKind.CHOICE,
        "options": [
            "Meaning first, even if pay is modest",
            "A balance of meaning and security",
            "Income stability matters most right now",
            "It depends on life stage — I trade off consciously",
        ],
    },
    {
        "num": 20,
        "category_slug": "career-section-2-interests",
        "category_name": "Section 2 — Interests & energy (Q11–20)",
        "text": "20. The career advice you're most likely to ignore is:",
        "kind": QuestionKind.CHOICE,
        "options": [
            "Follow your passion — with no real plan behind it",
            "Pick the most prestigious name or brand",
            "Optimise only for salary",
            "Do what your family expects of you",
        ],
    },
    # --- Section 3 (Questions 21–22) — from brief ---
    {
        "num": 21,
        "category_slug": "career-section-3",
        "category_name": "Section 3 (Q21–22)",
        "text": "21. You're better at:",
        "kind": QuestionKind.CHOICE,
        "options": [
            "One deep conversation with one person",
            "Engaging a room full of people",
            "Working independently without conversation",
            "Short, efficient exchanges with many people",
        ],
    },
    {
        "num": 22,
        "category_slug": "career-section-3",
        "category_name": "Section 3 (Q21–22)",
        "text": "22. Your relationship with authority or rules is:",
        "kind": QuestionKind.CHOICE,
        "options": [
            "I respect structure and follow it",
            "I follow rules that make sense to me",
            "I prefer making my own rules",
            "I often want to change the rules entirely",
        ],
    },
    # --- Section 4 — Impact (Questions 23–28) — from brief ---
    {
        "num": 23,
        "category_slug": "career-section-4-impact",
        "category_name": "Section 4 — Impact (Q23–28)",
        "text": "23. After a long day of work, what makes you feel it was worth it?",
        "kind": QuestionKind.CHOICE,
        "options": [
            "I solved something difficult",
            "I helped someone directly",
            "I created something",
            "I moved something forward",
        ],
    },
    {
        "num": 24,
        "category_slug": "career-section-4-impact",
        "category_name": "Section 4 — Impact (Q23–28)",
        "text": "24. The legacy you'd want to leave is:",
        "kind": QuestionKind.CHOICE,
        "options": [
            "Something I built that still exists",
            "People whose lives I changed",
            "Ideas that changed how people think",
            "A system or institution that outlasted me",
        ],
    },
    {
        "num": 25,
        "category_slug": "career-section-4-impact",
        "category_name": "Section 4 — Impact (Q23–28)",
        "text": "25. You want your work to be known for:",
        "kind": QuestionKind.CHOICE,
        "options": [
            "Precision and quality",
            "Creativity and originality",
            "Impact on real people",
            "Scale and reach",
        ],
    },
    {
        "num": 26,
        "category_slug": "career-section-4-impact",
        "category_name": "Section 4 — Impact (Q23–28)",
        "text": "26. Which of these matters more to you at work:",
        "kind": QuestionKind.CHOICE,
        "options": [
            "Doing the right thing, even if costly",
            "Doing the efficient thing",
            "Doing the beautiful thing",
            "Doing the impactful thing",
        ],
    },
    {
        "num": 27,
        "category_slug": "career-section-4-impact",
        "category_name": "Section 4 — Impact (Q23–28)",
        "text": "27. The kind of problem you most want to work on:",
        "kind": QuestionKind.CHOICE,
        "options": [
            "Scientific or technical",
            "Social or human",
            "Creative or cultural",
            "Economic or systemic",
        ],
    },
    {
        "num": 28,
        "category_slug": "career-section-4-impact",
        "category_name": "Section 4 — Impact (Q23–28)",
        "text": "28. Which future version of yourself feels most true?",
        "kind": QuestionKind.CHOICE,
        "options": [
            "An expert people come to for knowledge",
            "A leader who builds and grows things",
            "A creator who makes things people feel",
            "A helper who improves people's lives directly",
        ],
    },
    # --- Section 5 — Risk & money (Questions 29–34) — from brief ---
    {
        "num": 29,
        "category_slug": "career-section-5-risk-money",
        "category_name": "Section 5 — Risk & money (Q29–34)",
        "text": "29. Your honest relationship with financial risk:",
        "kind": QuestionKind.CHOICE,
        "options": [
            "I need stability — uncertainty stresses me",
            "I can take risk if the upside is clear",
            "I'm comfortable with uncertainty if I believe in the work",
            "I want to build wealth and I'm willing to take big risks",
        ],
    },
    {
        "num": 30,
        "category_slug": "career-section-5-risk-money",
        "category_name": "Section 5 — Risk & money (Q29–34)",
        "text": "30. What would bother you more?",
        "kind": QuestionKind.CHOICE,
        "options": [
            "Earning less than I deserve",
            "Doing work I don't believe in",
            "Not being recognised for my effort",
            "Having no control over my time",
        ],
    },
    {
        "num": 31,
        "category_slug": "career-section-5-risk-money",
        "category_name": "Section 5 — Risk & money (Q29–34)",
        "text": "31. If a safe career paid well but bored you — you would:",
        "kind": QuestionKind.CHOICE,
        "options": [
            "Take it — security matters most",
            "Take it and build something on the side",
            "Refuse it — boredom is its own cost",
            "Take it short term but plan to leave",
        ],
    },
    {
        "num": 32,
        "category_slug": "career-section-5-risk-money",
        "category_name": "Section 5 — Risk & money (Q29–34)",
        "text": "32. Your ideal work arrangement:",
        "kind": QuestionKind.CHOICE,
        "options": [
            "Fixed salary in a stable organisation",
            "Project-based — different work, different pay",
            "Build my own thing — income tied to my effort",
            "Combination — stable base plus my own ventures",
        ],
    },
    {
        "num": 33,
        "category_slug": "career-section-5-risk-money",
        "category_name": "Section 5 — Risk & money (Q29–34)",
        "text": "33. You're more afraid of:",
        "kind": QuestionKind.CHOICE,
        "options": [
            "Financial failure",
            "Wasting years on the wrong path",
            "Being overlooked or invisible",
            "Losing creative control",
        ],
    },
    {
        "num": 34,
        "category_slug": "career-section-5-risk-money",
        "category_name": "Section 5 — Risk & money (Q29–34)",
        "text": "34. When you imagine success at 40, it looks like:",
        "kind": QuestionKind.CHOICE,
        "options": [
            "Deep expertise and respect in a field",
            "Leading a team or organisation",
            "Known for something I created",
            "Financial freedom and independence",
        ],
    },
    # --- Section 6 — Who you are (Questions 35–40) — from brief ---
    {
        "num": 35,
        "category_slug": "career-section-6-identity",
        "category_name": "Section 6 — Who you are (Q35–40)",
        "text": "35. People who know you well would say you are:",
        "kind": QuestionKind.CHOICE,
        "options": [
            "Reliable and thorough",
            "Creative and full of ideas",
            "Warm and easy to talk to",
            "Driven and hard to slow down",
        ],
    },
    {
        "num": 36,
        "category_slug": "career-section-6-identity",
        "category_name": "Section 6 — Who you are (Q35–40)",
        "text": (
            "36. The thing you've done that you're most quietly proud of: "
            "(write your own answer)"
        ),
        "kind": QuestionKind.TEXT,
        "options": [],
    },
    {
        "num": 37,
        "category_slug": "career-section-6-identity",
        "category_name": "Section 6 — Who you are (Q35–40)",
        "text": "37. What do you avoid doing even if it would help you?",
        "kind": QuestionKind.CHOICE,
        "options": [
            "Asking for help",
            "Taking risks without full information",
            "Doing repetitive or routine work",
            "Being in the spotlight",
        ],
    },
    {
        "num": 38,
        "category_slug": "career-section-6-identity",
        "category_name": "Section 6 — Who you are (Q35–40)",
        "text": (
            "38. When you were a child, what did you love doing that adults didn't "
            "take seriously? (write your own answer)"
        ),
        "kind": QuestionKind.TEXT,
        "options": [],
    },
    {
        "num": 39,
        "category_slug": "career-section-6-identity",
        "category_name": "Section 6 — Who you are (Q35–40)",
        "text": "39. The one thing holding you back from your real path right now is:",
        "kind": QuestionKind.CHOICE,
        "options": [
            "I don't know what my real path is",
            "I know it but I'm afraid to pursue it",
            "People around me don't support it",
            "I don't think I'm good enough yet",
        ],
    },
    {
        "num": 40,
        "category_slug": "career-section-6-identity",
        "category_name": "Section 6 — Who you are (Q35–40)",
        "text": (
            "40. If you had to describe yourself in one sentence — not who you want to be, "
            "but who you actually are today: (write your own answer)"
        ),
        "kind": QuestionKind.TEXT,
        "options": [],
    },
]


def all_question_rows() -> list[dict]:
    return CAREER_QUESTIONNAIRE
