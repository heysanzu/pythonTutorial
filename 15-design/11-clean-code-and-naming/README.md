# Clean Code and Naming

Code is read far more often than it is written.

## Naming
- Use names that say what a thing is: `student_marks`, not `sm`.
- Functions are verbs (`calculate_total`), classes are nouns (`Invoice`).
- Booleans read like questions: `is_valid`, `has_access`.
- Avoid single letters, except short loop counters like `i`.

## Functions
- Do one thing.
- Keep them short enough to read without scrolling.
- Prefer few parameters.
- Return early to avoid deep nesting.

## Comments
Explain **why**, not what. If a comment explains what the code does, rename things until the comment is not needed.

Compare the two versions in the code tab.
