---
name: pood-design
description: Apply Sandi Metz's object-oriented design method (Practical Object-Oriented Design in Ruby, and 99 Bottles of OOP) when architecting, reviewing, refactoring, or testing object-oriented code. Use when deciding where behaviour belongs, choosing between inheritance / duck types / composition, deciding which way a dependency should point, naming a code smell, planning a safe refactoring sequence, or deciding what to test.
---

# POOD — object-oriented design, the Metz method

Distilled from POODR (Metz, 2019) and 99 Bottles of OOP (Metz/Owen/Stankus, 2020). Rule IDs like `POODR-3.12` / `99B-6.9` index the full knowledge base; if `references/` is present alongside this file, load the named file for the full argument, the counter-indications, and the book locators.

## The stance

1. **Design is dependency management.** Every design question reduces to: what must this object know about that one, and can it know less? (`POODR-1.2`)
2. **You cannot predict the future.** Design preserves options; it does not guess which one you will need. Never add structure whose only justification is a requirement nobody has asked for. The answer to "we'll probably need X" is to keep the code cheap to change, not to build X. (`POODR-1.3`, `99B-8.29`)
3. **Abstraction is a purchase, not a gift.** Every extraction costs comprehension now and buys changeability later. Name both sides before buying. If a layer exists, a reader must be able to discover *why*. (`99B-1.1`, `99B-1.21`)
4. **A wrong abstraction costs more than duplication.** Extracting commits you to the claim *these things are the same*. Make it only with evidence. (`99B-1.13`, `99B-2.12`)
5. **A smell is not a mandate.** Do not restructure working code on aesthetic grounds. A change nobody asked for is a bet against everything else on the backlog. Diagnose freely; act when a requirement authorises it. (`99B-3.1`, `99B-8.3`)

**Default to concrete.** Write Shameless Green — the cheapest correct code that is easy to understand, duplicative if necessary — and let the next requirement tell you what to abstract. (`99B-1.16`)

## When a requirement arrives

```
Is the code already open to this requirement?
  ├─ YES → write the new code. Done.
  └─ NO  → Do I know how to make it open?
       ├─ YES → make it open (refactor, green at every step), then write the new code.
       └─ NO  → remove ONE code smell, then ask again from the top.
```

Separate rearranging from adding. First rearrange until the feature can be added by *only adding* code; then add it. Do not add the feature until the code is open to it. (`99B-3.4`; Beck's phrasing, quoted at 99B §6.5: *make the change easy, then make the easy change*.)

**Emergency signal:** if satisfying the requirement means adding a branch to an existing conditional, stop. That is proof the code is closed, and conditionals breed. (`99B-3.3`)

**Point of attack:** with several smells present, attack the one whose removal is most *obvious and mechanical* — not the biggest or most interesting. You do not need to prove it leads to openness. Nibble; the path reveals itself. (`99B-3.8`, `99B-3.9`)

## Where does this behaviour go?

Decide the **message** first, then find its receiver. Do not pick a class and then work out what it should do. (`POODR-4.1`)

- **Missing-object test** — the message is clearly right but no existing class should own it ⇒ the receiver is an object you have not created yet. Create it. (`POODR-4.18`)
- **Insist upon messages** — a method that inspects its argument and supplies behaviour on its behalf is on the wrong object. Ask: *does this depend more on the argument than on `this`?* If yes, move it and send a message. (`99B-5.5`)
- **One-sentence test** — describe the class, then each method, in one sentence. "And" ⇒ more than one responsibility. "Or" ⇒ more than one, unrelated. (`POODR-2.6`)
- **Counter-pressure** — do not split a short, working method nobody asked you to touch merely because it does two things. Indirection has a cost. (`99B-8.4`)

## Inheritance, duck type, or composition?

| Reads as | Use | Conditions |
|---|---|---|
| **is-a** | Classical inheritance | Small set; static, transparently obvious specialization; variants far more alike than different; the shared kind is core to their identity. Shallow and narrow. (`POODR-8.13`) |
| **behaves-like-a** | Duck type; add a module only if the role carries shared *behaviour* | Behaviour orthogonal to class. If players need only a common signature, stop at the duck type. (`POODR-8.14`, `POODR-7.4`) |
| **has-a** | Composition | Numerous parts plus behaviour of its own. More parts ⇒ more likely composition; drilling into one part is where you find an inheritance candidate. (`POODR-8.15`) |

**Default to composition.** If you cannot *explicitly defend* inheritance, use composition. (`POODR-8.1`)

**Judge by the cost of being wrong, not only of being right.** (`POODR-8.12`) Inheritance's failure mode is expensive and remote: a change near the top of a mis-modelled hierarchy breaks everything below, and a variant that is a *mixture* of types cannot be added at all. Composition's failure mode is local. Composition's price, budgeted up front: explicit delegation in every composed object with **no way to share delegation code**, and a whole that may be opaque even when every part is transparent. (`POODR-8.16`)

If you do build a hierarchy: three concrete cases before abstracting (two workable if duplication is expensive; one almost never) (`POODR-6.9`); never subclass a concrete class not written to be inherited from (`POODR-6.4`); **push everything down, then promote abstractions up — never demote concretions** (`POODR-6.10`); template method, and implement every template message you send, at minimum as an explicit throw (`POODR-6.13`, `POODR-6.14`); **hooks, not required `super`** (`POODR-6.15`); every line in the abstraction must apply to *every* inheritor (`POODR-7.13`); honour Liskov (`POODR-7.14`). Acceptance test: can a stranger write a correct new subclass by implementing the template methods alone? (`POODR-6.17`)

## Which way should this dependency point?

An object depends on another when it knows: **(a)** that class's name, **(b)** the name of a message it will send to something other than itself, **(c)** the arguments that message requires, **(d)** the order of those arguments. (`POODR-3.1`)

**Depend on things that change less often than you do.** (`POODR-3.12`) Rank everything — yours, the stdlib, frameworks — by likelihood of change × number of dependents. A **concrete class with many dependents is an alarm, not proof of stability**: make it abstract, reduce dependents, or reverse the direction. (`POODR-3.16`)

Remedies in order: **inject** (default the parameter to the current concrete class so callers are unaffected) → **name the role and depend on the role** → **isolate what you cannot remove** (creation into the constructor or one dedicated accessor; an external message buried in a complex method into its own small method) → **kill argument-order dependencies** with named arguments and explicit defaults. (`POODR-3.4`–`3.10`, `99B-8.14`, `99B-8.15`)

**Push object creation to the edge.** Convert raw values into objects as early as possible; let inner objects receive already-built collaborators. Be averse to instance methods that name concrete classes. (`99B-8.24`, `99B-8.25`)

**Law of Demeter.** A message sent to the result of a message, where that result has a **different API**, is a violation. A chain whose intermediates all conform to the *same* API (fluent string/collection transforms, builders) is not — judge by types, not dots. (`99B-8.18`) The cure is not a forwarding wrapper by reflex: a train wreck means some object is **missing a public interface**. Ask what the sender actually wants from its immediate neighbour, put that message on the neighbour, and name it from the sender's point of view — never after the chain. (`POODR-4.25`, `99B-8.20`)

## Is this conditional legitimate?

Illegitimate when it **selects behaviour based on identity**:

| Shape | Diagnosis | Cure |
|---|---|---|
| `switch`/`instanceof` on the receiver's class | Missing duck type | Name the role, one message, delete the conditional (`POODR-5.3`) |
| Capability probe (`'foo' in x`) to pick a message | Same defect in disguise | Same (`POODR-5.7`) |
| Object branches on its own `type`/`kind`/`status` | Embedded types | Extract subclasses (`POODR-6.7`) |
| Callers reading that field | Leak already escaped | Fix the model, not the callers (`POODR-6.8`) |
| Same discriminator switched on in >1 module | Variant selection not isolated | Move selection into one factory (`99B-6.9`) |
| Keys on particular *values* (0, 1) of a primitive | Value fixation | A class per value (`99B-6.6`) |

Legitimate: a conditional that **selects which object**, isolated in one factory; one that reads fields of pure data owned in one place; a guard clause.

Two competing cures for a Switch Statement smell: **Replace Conditional with State/Strategy** (composition) and **Replace Conditional with Polymorphism** (inheritance). When intuition is absent, try both speculatively and evaluate. (`99B-6.4`, `99B-6.5`)

## Factories

When a factory exists for a role it has **sole** responsibility for creating players of that role: no other code may name those concrete classes or duplicate the choosing logic. **A factory chooses; it does not behave.** Put it where the objects that need it can reach it. (`99B-6.9`, `99B-7.3`, `99B-6.15`)

Three independent axes (`99B-7.4`): open or closed to new variants; choosing logic owned by the factory or by each variant; factory knows its candidates or they volunteer. **No form is universally right** — do not adopt a house style. (`99B-7.19`)

Before deriving a class from a string or naming convention, check all four objections (`99B-7.6`): harder to understand; the classes are no longer literally referenced so nobody can find them by searching; exception used for flow control; a misnamed new class is silently skipped with no diagnostic. **Favour code where concrete class names appear literally in the source.**

## Refactoring — the safety discipline

Non-negotiable, and the most transferable thing in either book:

- Existing tests pass at **every** step. **Never change tests during a refactoring** — if they obstruct you, stop, improve them as separate work, get green, restart. (`99B-3.10`, `99B-3.11`)
- One line at a time; run the tests after every change. **On red, undo** — do not debug forward, do not refactor under red. (`99B-3.14`)
- **Copy, never cut.** Copy code into the new class, wire it up so existing tests exercise it, and only then edit or delete the original. (`99B-5.9`)
- A failing recipe means you misunderstand the code, not that the recipe is wrong. (`99B-5.12`)
- **Seek stable landing points** — all extracted abstractions the same shape, green, no scaffolding. Everything between is a slippery rock: cross fast, do not leave it there. (`99B-4.12`)
- Green is necessary, not sufficient — validate the abstraction against its responsibility and its siblings' shape. (`99B-4.18`)
- **Expect metrics to worsen** while the design improves. Judge by whether invisible concepts are now revealed and isolated. (`99B-4.26`)

**The four sub-steps inside any single change** (`99B-3.13`), green after each:
1. **Parse** — write the new code (an empty method).
2. **Parse and execute** — make it run; discard the result.
3. **Parse, execute, use** — make the caller depend on what it returns.
4. **Delete** the scaffolding: temporary default, subsumed branch.

**The Flocking Rules** (`99B-3.12`) — for finding an abstraction you cannot see:
1. Select the things that are most alike.
2. Find the smallest difference between them.
3. Make the simplest change that will remove that difference.

Repeat until the two variants are character-for-character identical, then delete the redundant one. Focus on **difference, not sameness** — the difference is where the abstraction hides. Solve the boring differences first. Skip any difference that is already an instance of a concept you extracted; that is sameness now. Before deleting the conditional, copy the identical template *after* it and run the tests — green proves one template works for every case. (`99B-3.15`, `99B-3.17`, `99B-4.4`, `99B-4.25`)

**Extract a concept from a difference** (`99B` ch4): empty method → return the `else`-branch value → send it from that branch → add the parameter as *optional with a conspicuously wrong sentinel default* → add the conditional inside (the new branch is not yet executed — legitimate) → pass the argument → send from the other branch → remove the default, delete the subsumed branch. Prefer implementing the `else` branch first so the sentinel stays safe.

**Remove a redundant argument** in three one-line steps: make it optional and switch the body to read the object's own state → change **every** sender, including self-sends inside the new class → delete the parameter. An arity error means step 2 was incomplete. (`99B-5.11`)

**Change a type across many implementors and senders**: add a temporary guard to the factory that returns the argument unchanged if it is already the new type → migrate implementors one at a time → migrate senders (new line beneath the old, then delete the old) → delete the guard. (`99B-6.17`)

**Wishful thinking** (`99B-8.12`): write the line you wish you had at the call site, comment it out, go make the wish true on the collaborator, uncomment, delete the old implementation — testing at each step.

**Inject a role** (`99B-8.16`): identify the code to vary → name the concept → extract it into its own class → inject it back → forward messages to it.

**Bigger steps** are earned, not assumed: once you have executed a pattern several times by the smallest steps and can predict every intermediate state, collapse them into one. If tests go red, you have found something you do not understand — undo. (`99B-4.17`)

## Testing

**Judge tests by cost.** If a test costs more than it returns, fix or delete it — the remedy for expensive tests is better tests. (`POODR-9.1`) **Write fewer tests: everything once, in the proper place.** (`POODR-9.2`)

### The message-origin grid — classify every message relative to the object under test

| Origin | Test? | Assert |
|---|---|---|
| **Incoming**, has dependents | **Yes — state** | The return value, in every possible situation |
| **Incoming**, no dependents | **No — delete the method** | It anticipates a requirement that does not exist |
| **Sent to self** (private) | **No** | Redundant, unstable, and it advertises a private method |
| **Outgoing query** (no side effects) | **No** | Only the sender cares; the receiver's own tests prove its value |
| **Outgoing command** (side effects others depend on) | **Yes — behaviour** | That the message is sent: name, args, count where it matters. Nothing about what the receiver returns |

A **stub** supplies a canned answer; a **mock** carries a send-expectation and is used **only** for outgoing commands. Asserting the send of a *query* is over-mocking and is how suites become brittle. (`POODR-9.15`, `POODR-9.13`)

### What gets a unit test

Default: one per class and per public method. (`99B-9.1`) To skip a class's own test you need all four, written down: **small, simple, invisible from outside its enclosing object, used in no other context** (`99B-9.3`) — and visibility is the tipping point. Then **break the code deliberately and confirm which tests fail** before relying on the coverage. (`99B-9.6`) Test a factory anyway, for class selection only. (`99B-9.7`)

### Context independence

**When a test is hard to write, fix the code, not the test.** (`99B-9.19`) Painful setup ⇒ the object expects too much context. Testing one object drags in others ⇒ too many dependencies; inject. A wall-of-text expectation ⇒ the test is written in a collaborator's domain; inject a **Fake role player**. A test whose *size* is dictated by a constant in the code ⇒ extract and inject that value — depend on `max`/`min`, not `99`/`0`. **Knowing less lets the object do more.** (`99B-9.17`, `99B-9.20`)

### Writing them

Test what the code does, never how. **Never assert one method's output equals another method's** — the echo-chamber; a badly broken implementation passes it. Assert against **hard-coded** expected values, however long. **Do not DRY tests** — tests are for concretions. (`99B-2.27`–`2.31`)

> Modern equivalents of the echo-chamber: **snapshot tests**, and `test.each` tables whose expectations are computed by the same logic under test. Both are echo-chambers unless a human wrote the expected value.

Name tests after the rule they demonstrate, not the example (`verse general rule, upper bound`). (`99B-9.11`) Encode "this value is arbitrary" in the value — the Prime Number Signal. (`99B-9.27`) Move a test by **copy → repoint → delete**, staying green and watching the count. (`99B-9.10`)

### Roles

A role is real in the design and invisible in the code. Write the role's interface test **once**, in shareable form, and run it against every player — **including every fake**, which is what stops doubles drifting out of sync with the real object. (`POODR-9.16`, `POODR-9.17`)

TypeScript is the top rung of the enforcement ladder (`99B-9.25`), but the compiler's guarantee leaks through `any`, `as`, `Partial<>`, dynamic imports, and serialization boundaries. Where a role player is hand-assembled or comes back from a factory returning a union, write an explicit compile-time `satisfies Role` assertion — that is the cheap equivalent of the shared role test.

## The target — the four properties of open code

Code with all four absorbs new, unanticipated variants **without being changed**. Their absence is the diagnosis. (`99B` ch9)

1. **Variants are isolated.** *Absent when:* a conditional inside a method supplies behaviour for several cases.
2. **Variant selection is isolated.** *Absent when:* the same switch over a discriminator appears in more than one module; callers construct concrete classes by name.
3. **Senders and receivers are loosely coupled.** *Absent when:* a class constructs its own collaborators; a concrete class is imported by something that only sends it messages.
4. **Variants are interchangeable.** *Absent when:* a sender type-checks what it was given; "role" players' signatures or return types differ; a fake no longer matches production.

**The honest trade:** abstraction and indirection *increase* complexity now, and buy a reduction in the future cost of change. That is the whole bargain — which is why it is entered deliberately rather than by reflex. Treat SOLID, DRY, and Demeter as instruments selected for a problem, never as a checklist the code must satisfy. (`POODR-1.6`, `POODR-1.7`)

## Deeper references

If a `references/` directory sits beside this file:

| File | For |
|---|---|
| `10-decision-guide.md` | The full design-time guide, with counter-indications |
| `20-review-guide.md` | Ordered diagnostic procedure; the nine class-splitting questions; the squint test |
| `30-refactoring-recipes.md` | Every recipe, step by step |
| `40-testing-guide.md` | Full testing treatment |
| `41-smells.md` | ~197 named smells: detect → prescribes |
| `42-rules-index.md` | All 414 rules, one line each |
| `43-procedures.md` | All 59 procedures |
| `45-triggers.md` | Rules keyed by what you can *observe* — scan this when reviewing |
| `notes/poodr-chN.md`, `notes/99b-chN.md` | Per-chapter depth: rationale, trigger, counter-indication, book locator |

## How to apply this

State the rule you are invoking and the trade it makes, not just the verdict. A useful finding has four parts: **the named smell**, **the observable that triggered it**, **the consequence** — what change becomes expensive — and **the prescribed cure with its cost**. If you cannot name a consequence, you have found a preference, not a defect. Rank by consequence, not by tidiness.
