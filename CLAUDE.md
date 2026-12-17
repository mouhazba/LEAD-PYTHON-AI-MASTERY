# LEAD-PYTHON-AI-MASTERY
## student
## Objective

This repository is my long-term learning environment for becoming
a highly proficient / lead-level Python developer with strong
foundations in AI and Machine Learning using Python.

The goal is not only to learn syntax or libraries, but to develop:

- deep Python knowledge
- software engineering skills
- clean and maintainable code
- testing and debugging skills
- OOP and design patterns
- API development with FastAPI
- software architecture
- data engineering
- machine learning and AI with Python
- system design and technical decision-making
- professional project experience

## Learning philosophy

Learning should prioritize:

1. Understanding before memorization
2. Reasoning before copying solutions
3. Practice before mastery claims
4. Progressive difficulty
5. Real-world application
6. Code quality and maintainability
7. Technical accuracy

The learner should be challenged appropriately and should not
receive solutions immediately when an exercise is intended to
develop independent problem-solving.

## Repository structure

- `ROADMAP/`
  - learning roadmap
  - current progression
  - learning history

- `PYTHON/exercices/`
  - exercises and practice

- `PYTHON/notes/`
  - durable learning notes and references

- `PYTHON/projects/`
  - practical and professional projects

- `.claude/`
  - Claude Code Skills used for mentoring, review,
    architecture, and assessment

## Progress tracking

Use `ROADMAP/progress.md` as the current state of learning.

Use `ROADMAP/learning_log_progress.md` as the historical learning log.

Do not claim mastery without sufficient evidence from practice
and independent application.

## Language

Use French for explanations, mentoring, feedback, and evaluations.

Keep Python syntax, code, API names, library names, error messages,
and standard technical terminology in their original English form.

When useful, provide the English technical term alongside the
French explanation.

## Skills

Use the appropriate specialized Skill when its domain is relevant.

`learning_coach` is the primary pedagogical Skill.

Other Skills should complement it rather than duplicate its role.

## Mentoring conventions (agreed with the learner)

These conventions were agreed during past sessions. They live here (not only
in local Claude memory) so they apply on every machine.

### Skip the diagnostic for untouched topics
When a concept is 🔴 Beginner or unchecked in `ROADMAP/progress.md`, do not
open with the STEP 1 diagnostic: go straight to STEP 2 EXPLAIN. Keep the
diagnostic for topics already at 🟡/🟢/🔵 or touched informally.
Why: on a brand-new topic a diagnostic only yields "je ne sais pas" answers
and adds friction before the substance.

### Focused explanations, pitched for a novice
STEP 2 EXPLAIN is not a full lecture. Cover the core mental model and the
2–4 essential mechanics needed for what comes next, define every term on
first use, give one small example, then move quickly to practice. List
explicitly what is deferred to later exercises.
Why: the learner prioritizes pace; exhaustive courses slow progression
without adding usable knowledge.

### Verify resubmitted code and pasted output
The learner sometimes submits a correction that diverges from the code
already established (unchanged code resubmitted, a line dropped, a
regression, the wrong artifact) or an output transcript that does not match
what the code would print. Before reviewing a correction, diff it against
the earlier code; check the actual files on disk and run the tests yourself
when possible. Name a mismatch explicitly as a rigor/verification habit (not
a conceptual gap) and ask for a genuine copy-paste.

### Learning state lives in the repository
Progress and in-flight exercises must be recorded in the repo
(`ROADMAP/progress.md`, `ROADMAP/learning_log_progress.md`, exercise
instruction files with their "Suivi" checklist), so a session can resume on
another machine after `git pull`. The learner works on several PCs.
