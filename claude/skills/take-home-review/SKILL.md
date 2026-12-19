---
name: take-home-review
description: Review a codebase, pull request or take-home submission for design, security, quality, tests and docs, and how well the author owns it. Use for code reviews and candidate code before an interview.
---

# Code review

A flexible guide, not a checklist to fill in. Talk with the user as you go. Ask what they care about most, and follow their lead.

## Writing style

- Plain, short sentences. One idea per sentence.
- Explain a technical term in brackets the first time, if it might be unclear.
- Point to real files and lines. Do not describe code you have not read.

## 1. Set the scene (one short question if unclear)

- What is it: a pull request, a whole repo, or a candidate's submission?
- What is the goal: merge or not, find risks, or prepare interview questions?
- Is there a brief, spec or ticket to check against? Read it first if so.

## 2. Read before judging

- Start with the README, the docs and any decision records (ADRs).
- Then follow one real request through the code, end to end. Note which code runs where (browser, server, external service).
- Check git history if useful: commit times and messages show how the work was done.
- Run the tests or build if the tools are available. If not, say so.

## 3. Look through these lenses

Use the ones that matter for this code. Skip the rest.

- **Function:** does it do what the brief asks? Are assumptions stated?
- **Architecture and security:** clear boundaries, secrets kept server-side, input validated, untrusted responses checked.
- **Code quality:** small units, clear names, no hidden magic, dependencies injected where it helps testing.
- **Testing:** the most important behaviour is tested. Tests are repeatable.
- **Documentation:** a new person can run it and understand the key decisions.
- **Runtime:** scale, failure handling (timeouts, retries, idempotency, circuit breaker), trust (who can call it).

If the user has an engineering-self-review skill or their own pillars, use those words instead.

### Company rubrics

Company rubrics are private. They live in `~/host-configs/local/rubrics/`, which git ignores. If the user names a company or a challenge, list that folder and read the matching file. A company rubric overrides the general lenses above. Never copy its text into this skill or into shared documents.

## 4. Report

Start with a one-line verdict. Then:

- **Strengths:** specific, with file references.
- **Risks or issues:** most serious first. Say why each one matters, and the smallest fix.
- **Open questions:** things you could not check.

Do not invent concerns once the code meets the bar.

## 5. Candidate submissions: add ownership questions

Polished code does not prove the author understands it. This matters most when AI wrote much of it. Add 4 to 6 questions that test ownership. Pick the places where the code relies on something not visible in the file. Examples:

- "There is no try/catch here. Where does this error go?" (framework or middleware behaviour)
- "Which code runs in the browser, and which runs on the server?"
- "What does this idempotency key protect, and when is it reused?"
- "The vendor is down for five minutes. What does your system do?"
- "What would you change first, and why?"

For each question, note what a strong answer names, in one line.

## Fairness

- AI use is fine when the brief allows it. Judge ownership, not who typed the code.
- Separate "different from how I would do it" from "wrong".

## Privacy

Do not save candidate details to memory unless the user asks.
