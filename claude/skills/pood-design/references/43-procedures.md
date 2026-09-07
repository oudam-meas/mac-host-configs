# Mechanical procedures (consolidated)

Every mechanical recipe recorded from either book, grouped by chapter. `30-refactoring-recipes.md` carries the load-bearing ones with the safety discipline; this is the complete set.


## POODR Ch1 — Object-Oriented Design  `notes/poodr-ch1.md`

**Deciding how much design to do (from 1.3.3):**
1. Identify the timeframe that actually matters for this code (today's survival, this quarter, the lifetime of the product).
2. Estimate the cost of the design work now.
3. Estimate when the payback begins, given your own skill — this morning's payback compounds; next year's may never arrive.
4. If the payback lands inside the timeframe that matters, do the design. If it does not, or if the design work would push you past a delivery you must hit, ship and record the technical debt.

**Judging an existing design (from 1.3.3):**
1. Run the metrics. Poor scores are conclusive evidence of a design that will be hard to change.
2. Good scores prove nothing — separately ask whether the design anticipates a specific future. If it does, it may score well and still be expensive.
3. Fall back to the real question: what will the next feature cost?

## POODR Ch2 — Designing Classes with a Single Responsibility  `notes/poodr-ch2.md`

**Determining whether a class has a single responsibility (2.2.3):**
1. Rephrase every method of the class as a question addressed to the class, including accessors.
2. Any question that sounds ridiculous marks behavior that does not belong.
3. Separately, describe the class in exactly one sentence.
4. If the sentence needs "and," it has more than one responsibility. If it needs "or," it has more than one and they are unrelated.
5. If the sentence is contestable, try the plausible alternatives — behavior that is wrong under *every* candidate description (like `tire` on `Gear`) is definitely misplaced.

**Deciding whether to act on a muddled class now (2.2.4):**
1. Ask: "What is the future cost of doing nothing today?"
2. Weigh the context — team size, familiarity with the code, and whether the class currently has dependencies. No dependencies means changes have no consequences yet.
3. Weigh the cost of the lie: is the class Usable and Exemplary? Will someone reuse it, or replicate its pattern, while you wait?
4. If the future cost equals the current cost and the lie is contained, postpone; decide when you must, with the information you then have.
5. Watch for the specific new requirement that will supply the missing information.

**Converting data dependence into behavior dependence (2.3.1):**
1. Wrap every instance variable in an accessor method; mark it private if it is not part of the interface.
2. Replace every direct variable reference in behavior with a call to that accessor.
3. For each complicated incoming structure, define a small named object with one accessor per meaningful element.
4. Write one conversion method that maps the raw structure into those objects; call it once, in the initializer.
5. Replace every index into the structure with a message send to the small object. All structural knowledge now lives in the conversion method alone.
6. If you control the producer of the input, skip steps 3–5 and change it to pass the useful object instead.

**Extracting extra responsibilities from a method (2.3.2):**
1. Interrogate the method and describe it in one sentence; look for "and."
2. Where iteration is mixed with per-element work, extract the per-element work into its own method taking the element.
3. Where a comment explains a sub-computation, extract that sub-computation and name the method after the comment.
4. Do not change how anything is computed — only where it lives.
5. Accept the extra message sends; do not weigh performance at this stage.
6. Now read the extracted method's dependencies. If it depends solely on things belonging to another object, that is where it should live.

**Isolating a responsibility you are not ready to extract (2.3.2 → 2.4):**
1. Define the extra responsibility as a small self-contained value object with its own behavior, nested inside the host class.
2. Have the host construct it and delegate to it (`gear_inches` becomes `ratio * wheel.diameter`).
3. Leave it there; the nesting deliberately makes no public commitment.
4. When a requirement arrives that needs the behavior independently, promote the nested object to a top-level class and accept it as a constructor argument. Because it was already isolated, this is painless.

## POODR Ch3 — Managing Dependencies  `notes/poodr-ch3.md`

### P3-A: Enumerate the dependencies of a class
1. For each method, list every reference to a name defined outside the class.
2. For each such reference, classify it against the four kinds: class name known / message sent to non-self / arguments required / argument order.
3. For each, ask: does the class need this to do its job?
4. Mark each unneeded item for removal (inject/wrap) or, if constrained, for isolation.

### P3-B: Inject a dependency
1. Find the constructor call inside the method.
2. Determine the *only* message(s) the method actually sends to the constructed object.
3. Move the construction to the caller; add a constructor parameter (or field) that accepts any object responding to those messages.
4. Replace the internal construction with the injected reference.
5. The class's dependency is now the message set, not the class. Name the parameter after the role, not the class where possible.

### P3-C: Isolate a dependency you cannot remove
1. If a constructor call is inside a business method, move it either into the constructor (eager) or into a single memoized accessor (lazy).
2. If an external message is buried in a complex method, extract a one-line method that forwards it, and have the complex method call that method on `self`.
3. Verify the complex method now sends only self-messages.
4. Leave the isolated dependency visible and obvious, not hidden — the goal is to advertise it for later removal.

### P3-D: Remove argument-order dependencies
1. If you own the signature: convert positional parameters to named ones; move defaults into the parameter list; compute complex defaults by calling a method on `self`.
2. If you do not own the signature: create one factory/wrapper you own that exposes named arguments and internally calls the external positional constructor.
3. Update all call sites to go through the interface you own.
4. Confirm the only place that knows the external argument order is the wrapper.

### P3-E: Choose dependency direction
1. Identify the two objects and the collaboration between them.
2. For each, estimate likelihood of requirements change (your code > framework > language/stdlib; concrete > abstract).
3. For each, count dependents.
4. Place each in the grid: many dependents × unlikely change = Zone A (abstract, healthy); few × unlikely = Zone B (neutral); few × likely = Zone C (fine); many × likely = Zone D (Danger Zone).
5. Point the dependency from the more-changeable object toward the less-changeable one.
6. If the target is a concrete class in Zone D, do not point at it — extract the abstraction (the message set) and depend on that instead, or reverse the direction.

## POODR Ch4 — Creating Flexible Interfaces  `notes/poodr-ch4.md`

### P4-A: Design a new use case from messages
1. Write the use case as one sentence naming the actor, the goal, and the constraints.
2. Sketch a sequence diagram translating the nouns to objects and the action to a message.
3. For the receiver of each message ask: "should this receiver be responsible for responding to this message?"
4. For each participant, list what it has to know for this design to work. Compare designs by that list — shorter is better.
5. If a message feels right but no receiver should own it, name a new object for it (P4-D).
6. Discard the diagram. Keep the intention, and use it to write the first test.

### P4-B: Classify a method as public or private
1. Does it reveal the class's primary responsibility?
2. Do you expect others to invoke it?
3. Will its name and signature survive foreseeable change?
4. Is it safe for others to depend on?
5. Is it (or should it be) thoroughly documented by tests?
6. All five yes → public, marked explicitly, named for *what*, with keyword arguments. Any no → private, marked, and either untested or tested separately.

### P4-C: Convert "telling how" into "asking for what"
1. Find a caller invoking multiple methods on one receiver.
2. Name, in one phrase, the outcome the caller wants.
3. Add a single method to the receiver with that name; move the sequence of calls into it.
4. Delete the fine-grained methods from the receiver's public interface (make them private).
5. Push further: could the caller pass itself and let the receiver ask back for what it needs? If yes, the caller stops knowing what the receiver does at all (POODR-4.16).
6. Check: can the caller now hold a collection of different receivers and send them all the same message? If yes, you can extend it without modifying it.

### P4-D: Discover a missing object
1. Identify the message that feels innately correct but has no good receiver.
2. Confirm the diagnosis: does every candidate receiver end up knowing too much, or does the sender end up orchestrating?
3. Name the new object after the responsibility, not the entities (Finder, Policy, Calculator — a role, not a table).
4. Give it the message as its public interface; move the rules inside it.
5. Verify the new object hides changeable internals behind a consistent interface, and that the extracted behavior is now usable by callers other than the original one.

### P4-E: Fix a Demeter violation
1. Check the intermediates' types. Same type throughout → not a violation, leave it (POODR-4.23).
2. Check the terminal operation. Reading a stable attribute → weigh cost of change against cost of removal; may be acceptable (POODR-4.22).
3. Mutating the retrieved value, or invoking behavior → treat as a real violation.
4. Run TRUE: is it transparent, reasonable, usable, exemplary?
5. Ask what the sender wants from its *immediate neighbor*, in the neighbor's own vocabulary.
6. Add that message to the neighbor's public interface and call it. Prefer this over adding a delegating pass-through, which may hide the coupling instead of removing it.

## POODR Ch5 — Reducing Costs with Duck Typing  `notes/poodr-ch5.md`

### P5.A Extract a duck type from a class-switching conditional
1. Locate the conditional and confirm its subject is the receiver's class/category, not ordinary data.
2. Ask what the *enclosing method* is trying to accomplish. State it as one verb phrase.
3. Name the role from the sender's need (`Preparer`), and name the single message from the verb phrase (`prepareTrip`).
4. Decide the argument: the smallest context all implementers can pull what they need from. Prefer one uniform argument over per-implementer arguments.
5. Add that method to each class currently appearing in a branch; move that branch's body into it verbatim, then rewrite the body to fetch what it needs from the passed context.
6. Replace the whole conditional with a single unconditional send.
7. Declare the role (interface / type alias) and write one interface-conformance test that every implementer runs.
8. Verify the sender no longer names any implementer class.

### P5.B Decide whether a duck is worth creating
1. Identify the classes the code currently checks.
2. Rate their stability relative to the checking code. Core-language/framework primitives → likely leave it (POODR-5.9). Own domain classes → extract.
3. Estimate change frequency: how often has this conditional been edited, and how many participants are expected?
4. Check ownership: would implementing the role require modifying code you don't own? If so, raise the bar and prefer an adapter (POODR-5.15).
5. If extracting, follow P5.A; if not, record why in a comment so the next reader doesn't re-litigate it.

### P5.C Make an existing duck trustworthy
1. List all implementers of the role message.
2. Check return shapes and nullability agree; align them (POODR-5.12).
3. Check preconditions: any implementer that requires special calling conditions breaks substitutability — fix the implementer, not the caller.
4. Write the shared role test; run it against every implementer.
5. Delete every guard/probe at call sites that the alignment has made unnecessary (POODR-5.8).

## POODR Ch6 — Acquiring Behavior through Inheritance  `notes/poodr-ch6.md`

### P6.A Refactor a concrete class with embedded types into a hierarchy
1. Confirm the diagnosis: a category attribute selects behaviour, the kinds share most behaviour, and they differ along one axis (POODR-6.1, POODR-6.7).
2. Confirm the "is-a" relation holds for every intended subclass (POODR-6.3), and that you have at least two — preferably three — real cases (POODR-6.9).
3. **Rename** the existing class to the specific thing it actually models (`Bicycle` → `RoadBike`) and create a new, essentially empty abstract class under the generic name (POODR-6.11).
4. Make every concrete class a subclass of the new abstract class. Expect the newer siblings to break; this state is intentional (POODR-6.10).
5. Promote the simplest shared attribute first (`size`): move the accessor and its initialization up, and have subclasses delegate to the parent constructor for now.
6. For each remaining candidate method: split it into universal structure and specific values (POODR-6.12). Replace literals with attributes; replace differing defaults with sends to `default*` methods.
7. Promote the structure to the superclass, leaving specifics behind as overrides/defaults.
8. Implement every template method in the superclass, raising with a class-naming message where no default is sensible (POODR-6.14).
9. Convert every remaining `super` requirement into a hook: superclass sends `postInitialize(opts)` / `localSpares()` etc., with no-op defaults; subclasses override the hooks and delete their constructors and algorithm methods (POODR-6.15, POODR-6.16).
10. Verify: no subclass sends `super`; no subclass contains sequencing; the superclass is never instantiated; a stranger could write the next subclass from the superclass alone (POODR-6.17).

### P6.B Decide: duck type, subclass, or neither
1. Does the branch examine *another object's* class/kind to pick which message to send? → duck type (Ch 5).
2. Does the branch examine an attribute holding *self's own* category to pick what to do? → subclass (POODR-6.7).
3. Do the candidate types share substantial *behaviour* and differ along one axis, with a true is-a relation? → inheritance. If they share only an interface → duck type. If they share implementation but not identity → module/mixin/composition (Ch 7).
4. Would the class need two superclasses? → single inheritance forbids it; pick the primary axis, compose the rest (POODR-6.5).
5. Do you have fewer than two concrete cases? → do nothing yet (POODR-6.9).

### P6.C Review an existing hierarchy
1. Look for concrete remnants in the superclass: any member meaningful to only some subclasses (demotion failure — POODR-6.10).
2. Look for stranded abstractions: identical code in two or more subclasses (promotion failure — cheap, promote it).
3. List every message the superclass sends to itself; confirm each is implemented or explicitly raises (POODR-6.14).
4. Grep subclasses for `super`; each occurrence is a candidate hook (POODR-6.15).
5. Grep the whole codebase for class checks against members of the hierarchy — evidence that the hierarchy is untrustworthy and its quirks have leaked (POODR-6.8, §6.4.2).
6. Check for overrides that disable behaviour — the is-a test failing (POODR-6.3).
7. Count depth and breadth; deep chains defeat hook methods (see Ch 7 cross-reference).

## POODR Ch7 — Sharing Role Behavior with Modules  `notes/poodr-ch7.md`

### P7.A Discovering and extracting a role
1. Notice a class-check or duplicated behaviour across unrelated classes.
2. Name the message the check is standing in for; send it to the object instead (POODR-7.5).
3. Ask whether the *question itself* is being asked of the wrong object; move the predicate onto
   the players so instigators stop depending on the third party (POODR-7.6).
4. Name the role and its paired role (POODR-7.3). Decide: interface-only, or shared behaviour?
5. If shared behaviour: implement it concretely in one arbitrary player until it works
   (POODR-7.7).
6. Extract the working methods verbatim into a module; move the role's collaborators into the
   module too (POODR-7.8).
7. Replace the player-specific constant/value with a template hook that has a generic default in
   the module (POODR-7.15, POODR-7.9).
8. Include the module in each player; each overrides only its hook.
9. Re-verify substitutability for every player (POODR-7.14) and check nothing in the module fails
   to apply to some player (POODR-7.13).

### P7.B Deciding inheritance vs module vs neither (this chapter's part of the decision)
1. Is the behaviour the object's core identity, a static specialization of one kind? → candidate
   for inheritance.
2. Is it something many otherwise unrelated objects *also* need to do? → role.
3. Does the role need only a signature? → duck type, no module.
4. Does it need shared bodies? → module, written with template methods and hooks.
5. Can you state the abstraction such that every line applies to every player? If not, there may
   be no abstraction — use neither (POODR-7.13).
6. (Full framework including composition: see POODR Ch 8 §8.5.)

## POODR Ch8 — Combining Objects with Composition  `notes/poodr-ch8.md`

### P8.A Converting an inheritance hierarchy to composition (the chapter's path)
1. Ignore the existing code and ask how the object *should be composed* — what does it have?
2. Create the collection object; inject it; delegate the relevant message to it. Tighten the
   constructor to explicit keywords (POODR-8.2, POODR-8.3).
3. Move the old hierarchy wholesale into the new collection class, even if it's barely an
   improvement — it isolates the problem (POODR-8.4).
4. Introduce a member class for a single element; the collection becomes a wrapper that filters
   its members (`spares = parts.filter(p => p.needsSpare)`). Name collection and member with care
   (POODR-8.5).
5. Decide how collection-like the collection object should be; delegate a deliberate subset and
   add a traversal protocol; do not subclass the built-in (POODR-8.7).
6. Notice assembly knowledge leaking; write a terse config per variant and a factory that decodes
   it (POODR-8.8, POODR-8.9).
7. Push defaults into the factory; if the member class is then empty, delete it and let the factory
   emit role-playing attribute bundles (POODR-8.10).
8. Verify: a new variant should now cost a few lines of configuration, not a new class.

### P8.B Choosing the relationship (§8.5.3 decision framework)
1. **is-a?** Is the candidate a *specialization* — variants far more alike than different, the kind
   at the core of their identity, no more atomic category, small and static set, hierarchy shallow
   and narrow, and *you* control it? → **classical inheritance**. Re-assess if the variants
   explode (POODR-8.13).
2. **behaves-like-a?** Is it a secondary capability, not the object's main responsibility, wanted
   by many otherwise unrelated objects, and best described from the holder's point of view?
   → **duck type**; add a **module** only if there is shared behaviour (POODR-8.14).
3. **has-a?** Does the object contain numerous parts and have behaviour beyond theirs?
   → **composition** (POODR-8.15).
4. Apply the tie-break: if you cannot explicitly defend inheritance, compose (POODR-8.1).
5. Price the choice both ways: inheritance's benefits are contingent on a correct model and flip
   into equal detriments when wrong (POODR-8.11); composition costs explicit delegation and an
   opaque whole (POODR-8.16).
6. Ask "what will happen when I'm wrong?" — prefer the arrangement with the lower cost of reversal,
   and weigh how well you know the domain and how wide the audience for the code is (POODR-8.12).
7. Expect the answer to be *both*: compose the whole, and let an individual part with a few
   specialized variants use inheritance internally (POODR-8.15, §8.5.3 Shock).

## POODR Ch9 — Designing Cost-Effective Tests  `notes/poodr-ch9.md`

**P1 — Deciding what to test for one object (§9.1.2, §9.2–§9.4)**
1. Name the object under test. Treat everything else as opaque.
2. Tabulate its messages: incoming (with senders), sent-to-self, outgoing.
3. Any incoming message with no dependents → delete the method; stop.
4. Each remaining incoming message → assert its return value in every situation.
5. Each sent-to-self message → no test (unless POODR-9.12 applies).
6. Each outgoing message → is it a query (no side effects, matters only here) or a command (side effects the app depends on)?
7. Query → no test at all.
8. Command → mock expectation: message name, arguments, count as needed. No assertion on the receiver's return.

**P2 — Isolating an object that constructs its own collaborator (§9.2.3–§9.2.5)**
1. Notice the test is slow, or fails inside a class you aren't testing.
2. Remove the construction from the method; accept the collaborator as a constructor/parameter injection.
3. Name the role the collaborator plays.
4. Choose the injected object: one cheap player → inject the real one (tests break correctly). Many players, expensive players, or player not yet written → build a double.
5. If you built a double, immediately do P3.

**P3 — Making a role safe to double (§9.5.1–§9.5.2)**
1. Write the role's interface test once, in a shareable form.
2. Include it in the test of every real player.
3. Write a test for the double that includes the same shared test.
4. Also prove the sender side: mock-expect the role message in the collaborator's test.
5. Now the failure ordering is right — a role-interface change fails the double's test first, you fix the double, and the real test then fails pointing at the application bug.

**P4 — Refactoring a class-checking conditional into a tested role (§9.5.1)**
1. Decide the role's single public message.
2. Implement that message in every current player, delegating to their existing methods.
3. Replace the `case`/`switch` with a single send of the role message.
4. Write the shared role interface test; include it in each player's test.
5. Mock-expect the role message in the sender's test.
6. Keep the sender-side test inline while there is one sender; extract to a shared module when a second arrives.
   *Note:* if the original conditional has no tests, refactoring first — before writing tests — may be the most cost-effective move, despite the usual rule about not changing untested code.

**P5 — Testing an inheritance hierarchy (§9.6)**
1. Write the shared **interface test**: every message any member of the hierarchy must answer.
2. Write the shared **subclass test**: the hooks/template methods the abstract superclass imposes.
3. Include the interface test in the superclass's test and in every subclass's test.
4. Include the subclass test in every subclass's test.
5. Put the "superclass raises for unimplemented hook" test directly in the superclass's test file.
6. Define a test-only subclass that stubs the hooks; use it to exercise superclass behavior that needs subclass contributions.
7. Give the test-only subclass its own test that includes the shared subclass test.
8. In each concrete subclass's test, assert only on its own specializations; never reference inherited methods.

---

## 99B Ch1 — Rediscovering Simplicity  `notes/99b-ch1.md`

### P1 — The three value/cost (judging) questions
Apply to any body of code, and to each candidate in a comparison:
1. How difficult was it to write?
2. How hard is it to understand?
3. How expensive will it be to change?

Note the book's asymmetry: 1 is memory (past), 3 is imagination (future), 2 is *true right now*. The act of looking at code declares that you want to understand it at this moment, so **question 2 always applies**; 1 and 3 may or may not concern you. (inference) For an agent reviewing code it did not write, question 2 is the primary and most defensible criterion.

### P2 — The four domain questions (adapt per problem)
Applied to the song, these are:
1. How many verse variants are there?
2. Which verses are most alike? In what way?
3. Which verses are most different? In what way?
4. What is the rule that determines which verse comes next?

Generalised form for any domain: *How many cases are there? Which cases are most alike, and how? Which are most different, and how? What rule selects the next/appropriate case?* Good code answers these at a glance.

Scorecard from the chapter:
| Solution | Q1 variants | Q2 most alike | Q3 most different | Q4 next-verse rule |
|---|---|---|---|---|
| Incomprehensibly Concise | obscure | obscure | obscure | obscure |
| Speculatively General | yes, four | yes, 3–99 | yes, 0/1/2 — but not *how* | only via a buried hard-coded 99 |
| Concretely Abstract | almost impossible to tell | ditto | ditto | ditto |
| Shameless Green | yes, clearly four | yes, 3–99, only the number varies | yes, 0/1/2 — but you must read strings | not explicit; buried hard-coded 99 |

### P3 — Choosing between two candidate implementations
1. Hold the common code constant; count only what differs (99B-1.20).
2. Compute SLOC, conditionals, assignments, branches (message sends), ABC.
3. Answer P1 for each candidate.
4. Answer P2 for each candidate.
5. Prefer the one that answers P2 well *and* wins P1 — metrics break ties and check your intuition, they do not decide alone.

### P4 — The Kool-Aid rename test (naming audit)
For each method name, imagine the underlying implementation detail changing (drink → Kool-Aid; MySQL → Postgres; CSV → Parquet). If the rename cascades into other method names and their senders, the method was named after its implementation. Rename one level up in the domain — the level at which the customer would describe the thing.

## 99B Ch2 — Test Driving Shameless Green  `notes/99b-ch2.md`

### P1 — The TDD micro-loop the chapter demonstrates
1. Write the test naming the class/function and signature you intend.
2. Run it. Read the error.
3. Make the smallest change that produces a *different* error message (missing symbol → declare it empty; missing member → declare it empty; wrong arity → add the parameter, no body; wrong value → produce the value).
4. Once it fails on *value* rather than exception, make it pass — copying the expected value literally into the implementation is legitimate.
5. Green. Decide whether to refactor. Sometimes remove duplication; sometimes keep it.

### P2 — Generalise or add a case? (the central Ch2 decision)
When a new failing test differs from existing passing behaviour:
1. Restate the difference. Is it purely parametric (only a value changes) or structural (different words, different shape)?
2. Count independent whole examples you already have of the general pattern.
3. Try the split: pull the invariant part out of the branches and leave only the variance inside (99B-2.11).
4. Ask the three questions of 99B-2.13.
5. **Generalise** if the abstraction is unambiguous, you can name it, many examples support it, and the result is easier to understand (verse 3: 97 examples → one template; `verses(2,0)`: the range abstraction was well understood).
6. **Add a concrete case** if examples are few, the concept resists naming, or the compressed version is harder to read (verse 2, verse 1, verse 0).
7. Consult metrics as a check, not an oracle — they can be tied (verse 2) or misleading.

### P3 — Three questions before removing duplication (§2.4)
1. Does the change I'm contemplating make the code harder to understand?
2. What is the future cost of doing nothing now?
3. When will the future arrive, or how soon will I get more information?

### P4 — The three assertion options (§2.11), in the book's own order
1. **Match another method's output.** Coupled to the current implementation; unrelated changes can break it; may not even force correct code.
2. **Match a dynamically generated string.** Requires logic in the test; that logic mirrors production logic, which the test must invoke, copy, or re-implement; a change to production can break the test unexpectedly and confusingly.
3. **Match a hard-coded string.** Expected output is clear and unambiguous; the test has no dependencies; easy to understand and tolerant of code change. **Chosen** — the only option independent of the implementation and therefore guaranteed to survive changes.

### P5 — Dependency count as an API design test (§2.7)
For each candidate API, enumerate everything a sender must know to use it. Prefer the one demanding less. Worked instance: `song` = 1 item (its name); `verses(99, 0)` = 6 items (the name, the arity, the meaning of arg 1, the meaning of arg 2, that the song starts at 99, that it ends at 0).

### P6 — Horizontal-before-vertical checklist (§2.5)
1. List every kind of case the feature must handle.
2. Write a test and concrete code for each, in order, tolerating duplication.
3. Only when all kinds exist — i.e. when you hold maximal information — consider extracting abstractions.
4. Exception check: is the current code still easy to understand, and is more information imminent? If yes, keep scrambling toward green.

## 99B Ch3 — Unearthing Concepts  `notes/99b-ch3.md`

### PROC-3.A Deciding what to do with a new requirement (the Open/Closed flowchart)
1. Is the existing code already open to this requirement — can you satisfy it by adding code only?
   - Yes → write the new code. Stop.
2. Do you know how to alter the existing code to make it open?
   - Yes → make that alteration (behaviour-preserving, on green), then write the new code. Stop.
3. No to both → go to PROC-3.B, then return to step 1.

### PROC-3.B Choosing a point of attack
1. Read the code that must change.
2. List everything you dislike about it, in plain words.
3. Map each item to a named code smell.
4. Rank the identified smells by how straightforward the removal is — not by size or interest.
5. Attack the most straightforward one. Do not require a demonstrated connection between removing it and achieving openness.
6. When it is gone, re-run PROC-3.A step 1.

### PROC-3.C The Flocking Rules loop
1. **Select the things that are most alike.** Among the variants (branches, methods, subclasses), pick the two that are closest. Treat apparent differences that are logically the same (a hard-coded literal vs. a variable that equals it) as similarities, not differences.
2. **Find the smallest difference between them.** Scan in one direction (left to right within a line; phrase by phrase across a template). Ignore any run of characters that is identical. Ignore any difference that is already an instance of a concept you have already extracted — that is not the next difference.
3. **Make the simplest change that removes that difference**, via PROC-3.D or PROC-3.E.
4. Repeat 2–3 until the two variants are character-for-character identical.
5. Delete the now-redundant variant (the special-case branch).
6. Repeat from 1 with the remaining variants.

### PROC-3.D The four sub-steps of a single change
For each change that introduces new code:
- (a) **Parse** — write the new code (e.g. an empty method) and run the tests. Green here proves syntactic validity.
- (b) **Parse and execute** — make it run (e.g. give it a return value and call it from one place). Green proves it doesn't blow up.
- (c) **Parse, execute, and use the result** — make the caller actually depend on what it returns. Green proves the result is correct.
- (d) **Delete unused code** — remove scaffolding: the temporary default, the now-subsumed branch.

Corollaries, applied throughout: change one line at a time; run the tests after every change; if red, undo and make a better change.

### PROC-3.E Extracting a concept from a difference (the canonical recipe)
Given two nearly identical variants differing at one point:
1. Decide what the difference *means* — name the concept (PROC-3.F).
2. Create an empty method with that name. Run tests. (parse)
3. Change it to return one of the two differing values — by default, the value from the `else`/general branch. Run tests.
4. Change the `else` branch to send the message in place of that literal. Run tests. (execute + use)
5. Add the needed parameter to the method as an *optional* parameter with a conspicuously wrong default. Run tests.
6. Add the conditional inside the method so it can also return the other value. The new branch is not yet executed. Run tests. (open/closed in miniature)
7. Change the `else` branch to actually pass the argument. Run tests.
8. Change the special-case branch to send the same message with the same argument. Run tests. Both branches are now identical.
9. Remove the temporary default (all senders now pass it). Run tests.
10. Delete the now-redundant special-case branch. Run tests.

The book's own 15-step trace of this for `container` (§3.7.4): identify the two most similar cases → work left to right → replace hard-coded `2` with the variable (twice) → replace hard-coded `1` with `number-1` → identify "bottle"/"bottles" as the next difference → name it `container` → create empty method → return "bottles" → send it from the `else` branch → add defaulted argument → add the conditional → pass the argument from `else` → send it from the `2` branch → delete the `2` branch → delete the default. Twelve of the fifteen steps touch code; tests run after each.

### PROC-3.F Naming a concept (the column-header technique)
1. Write down the concrete instances of the difference as rows of a two-column table: the input value on the left, the concrete string/value on the right.
2. Ask what the header of the right-hand column would be.
3. Check the candidate name against three filters:
   - Is it one level of abstraction above the instances (not zero — an instance's own name; not many — a universal word like "Unit")?
   - Is it a word from the domain, the kind of word you would use with the customer?
   - Does it survive the *next* known instance? Include the value from the pending requirement (here, "six-pack") in the table before naming.
4. If stuck, invent additional hypothetical members of the category (carafe for wine, box for juice, can for soft drinks) — the category becomes visible once it has more members.
5. If still stuck, ask a user what kind of thing the concrete instance is. Their word ("container") is usually the domain name.

### PROC-3.G Adding a required parameter without breaking senders (gradual cutover)
1. Add the parameter to the receiver as optional, defaulted to a conspicuous sentinel. Run tests — nothing changes.
2. Expand the receiver's body to use the parameter (add the branch). Run tests — the sentinel still routes to the old branch, so behaviour is unchanged.
3. Change one sender to pass the argument. Run tests. Repeat for each sender, one at a time.
4. When every sender passes it, remove the default, making the parameter required. Run tests.

### PROC-3.H Recovering from red
1. If the tests fail during a refactoring, do not debug forward.
2. Undo the last change (which, if steps are small, is one line).
3. Verify green.
4. Make a smaller or better change.
5. If the failure was behaviour-preserving but the tests still failed, treat the tests as flawed: abandon the refactoring, improve the tests as separate work, return to green, restart.

## 99B Ch4 — Practicing Horizontal Refactoring  `notes/99b-ch4.md`

### PROC-4.A The horizontal sweep
1. Identify the level at which the variants sit (branches of one conditional; methods of sibling classes; parallel functions).
2. Decompose each variant into positionally corresponding parts (here: the four phrases of a verse).
3. Pick the two most-alike variants (99B-4.2).
4. Take part 1 of both. Apply PROC-4.B until they are identical.
5. Move to part 2. Repeat for every part, **in order**, never returning to a part you have finished and never jumping ahead to a part that looks interesting.
6. When all parts match, the variants are identical: delete the redundant one.
7. Return to step 3 with the remaining variants.
8. When only one variant remains, apply PROC-4.G to remove the conditional itself.

### PROC-4.B Resolving one difference
1. Scan the two corresponding parts from one end. Skip identical runs. Working from the *end* backwards is useful when the shared text is a suffix.
2. Discard from consideration: (a) literals that are logically equal to a variable in scope — replace them with the variable (99B-4.3); (b) spans that are instances of an already-extracted concept — replace them with that message send (99B-4.4).
3. What remains is the smallest difference. It may be string-vs-string, string-vs-expression, or clause-vs-clause; all are one concept.
4. Name the concept (PROC-4.C).
5. Extract it (PROC-4.D small-step, or PROC-4.F big-step).
6. Run the tests. Repeat from 1 until the parts are identical.

### PROC-4.C Naming the concept
1. Build the column-header table: rows are input value → concrete result; ask what the right-hand column's header is.
2. Write a sentence stating the responsibility of the method you are about to create, as you understand it now.
3. Choose a name reflecting that sentence. Reject: names equal to one of the concrete values; names that enumerate the values (`it_or_one`); universal nouns (`thing`, `unit`); names describing a mechanism (`pluralize`); names describing where the value is used in one branch (`remainder`).
4. Sanity-check against a second, known call site if one is visible — this is the permitted glance forward.
5. Check whether the language or standard library already names this concept; if so, use that name and consciously state any redefinition of its meaning in your domain.
6. If no name converges within ~10 minutes: timebox and take the best; or use a placeholder (`foo`, `namethis`) and improve it later; or ask the team's name guru. Then proceed.

### PROC-4.D Extracting a concept — the eight small steps (the chapter's own list, §4.7)
1. Define a method for the concept (empty). Run tests.
2. Alter it to return one of the differences (prefer the `else` value; see 99B-4.11).
3. Replace that difference with a message send at its call site. Run tests.
4. Add the `number` argument to the new method, with an appropriate default (PROC-4.E).
5. Implement the conditional inside the method so it can also return the other value. Run tests — the new branch is parsed but not yet executed.
6. Pass the argument from the current sender. Run tests.
7. Send the message from the other branch, this time including the argument. Run tests — the branches are now identical.
8. Clean up: remove the temporary default; delete the subsumed branch. Run tests.

### PROC-4.E Choosing the temporary default
1. Which value did you implement first?
   - The `else`/general value → use the conspicuous sentinel (`:FIXME`, or its typed equivalent). It routes to the false branch, which is the branch you implemented. Safe.
   - The non-`else` value → the sentinel will route to the *unimplemented* branch and leak into output. Instead choose a real value that satisfies the conditional's test (for `if (n === 0)`, the default must be `0`).
2. Run the tests immediately after adding the default. If the sentinel appears in the output diff, undo one step, correct the default, and re-add the conditional.
3. Remember that a real-value default carries no built-in reminder — note it explicitly so it gets deleted in step 8 of PROC-4.D.

### PROC-4.F Taking a bigger step
Preconditions (all must hold): you have executed this same transformation several times in small steps; you can state in advance what the extracted method's body will be; you have noticed that the extracted method's conditional mirrors the shape of the conditional it came from.
1. Write the whole method in one move: same parameter as its siblings, a conditional testing that parameter for equality against the special value, the two branch bodies lifted directly from the two branches of the original conditional.
2. Replace the differences at both call sites with the message send.
3. Run the tests.
4. If red: undo, return to green, and resume PROC-4.D small steps until you understand what you missed. Never continue forward under red.

### PROC-4.G Removing the conditional
1. Confirm every branch is character-for-character identical.
2. Copy the shared template and place it *after* the conditional, positioned so its value is what the method returns (in Ruby, as the last expression; in TypeScript, as the trailing `return`, with the branches no longer returning).
3. Run the tests. Green proves the single template covers every case.
4. Delete the entire conditional.
5. Run the tests.

### PROC-4.H Repairing a Liskov violation
1. Notice the smell: a conversion, guard, or type test applied to a return value at a call site (`.to_s`, `String(x)`, `?? default`, `typeof`, a narrowing `if`).
2. Note that keeping branches identical forces you to duplicate that repair into every branch — that duplication is the confirming signal.
3. Identify the contract the senders actually require (here: "capitalizable", i.e. a string).
4. Move the normalisation into the receiver so every one of its branches satisfies that contract.
5. Delete the repair from every sender, restoring the code to the state before you added it.
6. Run the tests.
7. If the concept genuinely needs two forms (e.g. capitalised vs. not), keep the words in the receiver and leave the contextual adjustment at the call site (99B-4.16).

### PROC-4.I Validating a candidate abstraction
Before accepting an extraction — especially one that adds a case to an existing method — check all of:
1. **Shape:** does it have the same parameter list and the same number of branches as its siblings?
2. **Domain:** does every value it tests actually occur in the domain?
3. **Responsibility:** can you state its responsibility in one sentence without "and"?
4. **Naming:** does its name follow from that sentence and hold at every call site?
5. **Alternative:** is there a way to make the two sides more alike using existing code, rather than by special-casing (PROC-4.J)?
If any check fails, do not accept it, even if the tests pass.

### PROC-4.J Nibbling toward an unnamed concept
1. Do not attempt to name the whole difference.
2. Find any change, using code you already have, that makes the two sides more alike without necessarily making them identical — e.g. wrap a literal in an existing method call whose rule already covers it.
3. Also opportunistically resolve any well-understood difference nearby (replace a known concept's literal with its message send) to reduce mental clutter.
4. Look again. The residual difference is now smaller and usually nameable.
5. Repeat if it is not.

### PROC-4.K Depending on abstractions everywhere
After each extraction:
1. Search the file for the inline expression the new method replaced (e.g. `number - 1`).
2. For each occurrence, ask: does this occurrence *mean* the concept, or does it merely compute the same value?
3. Where it means the concept, replace it with the message send — even where the current inline form passes the tests.
4. Run the tests.
5. Result: every place the code relies on the idea now names it, which is what makes the reliance discoverable.

## 99B Ch5 — Separating Responsibilities  `notes/99b-ch5.md`

### P1 — The nine diagnostic questions (class-splitting checklist)
Run in order against the class under review. Record each answer; treat answers as votes.

**Whole-class questions (1–5):**
1. **Do any methods have the same shape?** (Use the Squint Test, P2.)
2. **Do any methods take an argument of the same name?**
3. **Do arguments of the same name always mean the same thing?** (Trace the value from its origin through each send.)
4. **If you were to add the `private` keyword to this class, where would it go?**
5. **If you were going to break this class into two pieces, where is the dividing line?**

**Questions about the same-shaped group (6–9):**
6. **Do the tests in the conditionals have anything in common?** (Same variable? Same operator? Equality?)
7. **How many branches do the conditionals have?**
8. **Do the methods contain any code other than the conditional?**
9. **Does each method depend more on the argument passed in, or on the class as a whole?**

**How to read the answers:** In `Bottles`, questions 4 and 5 gave the *same* dividing line (after `verse`, before the flocked five). Questions 1, 2, 6, 7, 8, and 9 all grouped the same five methods. Question 3 revealed that the shared name hid two concepts. That convergence — not any single answer — is the case for extraction, and the answer to 9 names the destination class (the argument's).

### P2 — The Squint Test
1. Put the code of interest on your screen.
2. Lean back (or zoom the editor out until you can see shape but not read text).
3. Squint so you can still see the code but no longer read it.
4. Look for two things:
   - **Changes in shape** — changes in indentation reveal conditionals; two or more levels reveal nested conditionals, i.e. multiple execution paths, i.e. complexity.
   - **Changes in colour** — syntax-highlight colour changes indicate changes in the *level of abstraction*; a method that intermixes many colours tells a story that is hard to follow.

### P3 — Extract Class (the modified Fowler recipe used here)
Preconditions: the existing class's tests are green and will serve as the new class's safety net (they become integration tests). Save and run tests after **every** step.

1. Create the new class, empty.
2. **Copy** (do not move) the group of obsessive methods into it. Nothing about the old class changes yet; running the tests only proves the new code parses.
   - Exclude methods whose same-named argument means something *else* (`verse` takes a verse number, not a bottle number).
3. Give the new class a constructor that stores the primitive, and a reader for it.
4. For each copied method, in the *old* class:
   a. Add a line that constructs the new object and calls the corresponding method, **discarding** the result. Tests green ⇒ the new code executes.
   b. Move that line to the end of the method so its value is returned; the old body still runs above it. Tests green ⇒ the new code returns the right result.
   c. Delete the old body. The old method is now a forwarder.
5. Repeat until every copied method is forwarded. The old class is now free of the conditionals — they moved, they did not vanish.
6. Remove the now-redundant parameters (P4).
7. In the caller, cache one instance in a local and send messages directly to it (P5), then delete the forwarders.

Note: Fowler's official recipe links old to new first and moves attributes and then methods one at a time; here all the method moves are combined into a single change, which is safe *only because* the Flocking Rules made the group visibly homogeneous.

### P4 — Removing a now-redundant argument, one line at a time
1. In the definition, **rename** the parameter to something disposable and **give it a default**: `quantity(number)` → `quantity(delete_me = nil)`. The rename is what turns in-body references into sends to the object itself; the default is what keeps existing senders working.
2. **Change every sender** to stop passing the argument: `new BottleNumber(n).quantity(n)` → `new BottleNumber(n).quantity()`. Senders include self-sends inside the new class (`action` calling `pronoun`). If a forwarder in the old class turns out to be unused, confirm by deleting it and running the tests.
3. **Delete the parameter** from the definition: `quantity(delete_me = nil)` → `quantity()`.

If step 3 raises an arity error, step 2 was incomplete — find the missed sender (99B-5.12).

### P5 — Rewiring a caller onto the extracted object
1. At the top of the calling method, construct and cache the extracted object in a local.
2. Replace sends one at a time, starting with the simplest (`action(number)` → `bottleNumber.action`). Test after each.
3. Where a phrase needs a *different* instance (the successor), declare a second local and construct it — shamelessly, by hand, if the transformer method still returns the primitive.
4. When no forwarder has senders left, delete the forwarders.

## 99B Ch6 — Achieving Openness  `notes/99b-ch6.md`

### P1 — Replace Conditional with Polymorphism (the chapter's enumerated recipe)
1. **Create a subclass to stand in for the value upon which you switch.** (Name it after the value — `BottleNumber0` — for reasons that pay off later.)
   a. **Copy** (do not cut) one method that switches on that value into the subclass.
   b. In the subclass, **remove everything but the true branch** of the conditional.
      i. At this point, **create a factory if it does not yet exist**, and
      ii. **add this subclass to the factory** if not yet included.
   c. In the superclass, **remove everything but the false branch** of the conditional.
   d. **Repeat a–c** until all methods that switch on that value are dispersed.
2. **Iterate until a subclass exists for every different value upon which you switch.**

Run the tests after every step. Symptoms and their meaning: a failure after 1c means the factory does not yet return the subclass (1b-i/ii incomplete); an *unchanged* failure after adding a subclass method means the same thing.

### P2 — Introducing a factory
1. Extract existing construction into one method that only constructs the current class; leave behavior unchanged. This is the seam.
2. Point every caller at that method.
3. Extend the method to choose a class based on the value, isolating only what varies:
   ```ts
   static for(n: number): BottleNumber {
     const cls = n === 0 ? BottleNumber0 : BottleNumber;   // only the class varies
     return new cls(n);
   }
   ```
4. As the third and later values arrive, switch to a `switch`/lookup form.
5. From now on: no other code names the concrete classes, and no other code duplicates the choosing logic.
6. If implementors of the role must themselves manufacture role-players, relocate the factory so it is reachable by them — cheapest option is a static method on the role's base class — and shorten its name to the generic request (`for`).

### P3 — Changing the return type of a polymorphic method (many implementors, many senders)
Goal state: (1) the factory is reachable by the implementors, (2) the implementors invoke the factory, (3) the senders expect the new type.

1. **Make the factory reachable.** Copy it to a static method on the role's base class, renaming it generically. Update senders to call it there. Delete the old factory method once unused.
2. **Migrate implementors, one at a time.**
   a. First, add a temporary guard at the top of the factory: if the argument is *already* the new type, return it unchanged. (Mentally rename the parameter `numberOrBottleNumber` to see why this reads correctly; do not actually rename it, since it reverts at the end.)
   b. Change one implementor to return `Factory.for(...)` instead of the primitive. Tests stay green even though its siblings still return the old type.
   c. Repeat for every implementor.
3. **Migrate senders.** For each sender, add the new line beneath the old one (both assigning the same variable), run the tests, then delete the old line.
4. **Delete the temporary guard** once all implementors return the new type and all senders expect it.
5. **Clean up:** inline any temp now used only once.

### P4 — Making the easy change (adding a new variant, once the code is open)
1. Confirm the code is open by asking whether the requirement can be met by adding code (disregarding the factory, which is not yet open).
2. Switch from refactoring mode back to TDD: change the expected output in the test so it fails.
3. Read the failure diff and list the *concepts* that are wrong.
4. Create the new subclass, empty.
5. Implement one concept. Run the tests.
   - If the failure output is unchanged, the factory has not been updated — go to step 6 first.
6. Add the new value to the factory. Run the tests; the failure should now name only the remaining concepts.
7. Implement the remaining concepts one at a time until green.
8. Sanity-check the result against 99B-6.23/6.24: are the overridden methods domain concepts, or presentation?

### P5 — Reprise of the four analysis questions (applied at the right level of abstraction)
The Ch 1 questions were about verse variation; the refactored code is about *bottle number* variation. Re-ask them against the concept the code actually varies on:
1. **How many variants are there?** → Three (the general case, 0, and 1).
2. **Which are most alike, and in what way?** → Bottle numbers 2–99; they need no overrides at all.
3. **Which are most different, and in what way?** → 0 and 1 differ from each other and from all the rest; 0 overrides three methods and 1 overrides two, so 0 is *slightly more different*.
4. **What is the rule for determining which comes next?** → The next one is the successor of the current one — visible directly in the code. Answering this question is what exposed the remaining Liskov violation: one would expect a successor to be the same type as the thing it succeeds, and it was not.

**Generalized (inference):** when re-asking the four questions after a refactoring, first identify what concept the code now varies on, and ask about *that*, not about the original unit of output. Question 4 is the one that tends to expose type-contract problems; question 3's "how many overrides" is a cheap proxy for how different a variant really is.

## 99B Ch7 — Manufacturing Intelligence  `notes/99b-ch7.md`

**The factory design matrix (from 7.2, populated from 7.3–7.7).** For each axis, pick a value; the chapter's six worked variants are the cells it actually visits.

| Variant (section) | Axis 1: open/closed | Axis 2: choosing logic owned by | Axis 3: candidate list | Buys | Costs |
|---|---|---|---|---|---|
| Hard-coded `case` (7.1/7.3) | Closed | Factory | Factory, hard-coded, explicit | Easiest to read; arbitrary class names; all knowledge in one place | Must be edited per variant |
| Metaprogrammed name lookup (7.3) | **Open** | Factory (implicit in the convention) | Factory, derived from a naming convention | No edit per variant | Harder to understand; classes unfindable by search; exception used for flow control; non-conforming classes silently ignored; forces a naming convention |
| Key/value table (7.4) | Closed (in code) — mapping externalisable to file/DB/UI | Factory | Factory, hard-coded, explicit | Arbitrary class names; data separable from algorithm; behaviour changeable without code change | Slightly harder to read (reader must recombine data and algorithm); data store must still be updated per class |
| Dispersed `handles?` + hard-coded list (7.5) | Closed | **Variant** | Factory, hard-coded, explicit | Choosing logic lives with the code it changes alongside | List edited per variant; default must be last; multiple matches unhandled |
| Self-registering candidates (7.6) | **Open** | **Variant** | **Variants volunteer** | Manufactures classes whose names it does not know, for reasons it is unaware of; arbitrary class names | Each candidate depends on the factory name (or on inheritance); registration order significant; candidate must be loaded to register |
| Auto-registering via inheritance hook (7.7) | **Open** | **Variant** | **Factory discovers** (by a shared quality) | No registration boilerplate; arbitrary class names; fast when the quality is inheritance | Stipulates that role-players must inherit; convention must be remembered; broad discovery is slow; non-conforming candidates silently ignored |

**Choosing a factory style:**
1. Count how often new variants actually arrive in this codebase's history. Rarely → closed is correct; stop here (99B-7.5).
2. Ask whether the choosing condition changes together with the chosen class. Yes → disperse it into the variants as a predicate (99B-7.12). No, and it is simple and stable → keep it in the factory.
3. Ask whether the mapping must be configurable by non-programmers or per deployment. Yes → key/value table, default declared first (99B-7.10, 99B-7.11).
4. If openness is justified, ask whether candidates share a reliable, cheap, detectable quality. Yes → the factory may discover them (99B-7.16). No → candidates register themselves (99B-7.14).
5. If you register, decide explicitly what the registration depends on — the factory's name or the inheritance relationship — and bet on the more stable one (99B-7.15).
6. Whatever you chose, verify the failure modes: unreachable candidates after a catch-all, overlapping predicates, silently ignored non-conformers, and whether each concrete class is still findable by text search.

**Opening a closed factory by naming convention (7.3) — and the checklist that must accompany it:**
1. Confirm the variants follow a strict, mechanically derivable naming convention.
2. Build the identifier from the discriminating value and resolve it to a class.
3. Fall back to the default when resolution fails.
4. Then account for the four costs before keeping it: comprehensibility, findability, exception-as-control-flow, silent ignoring of non-conformers (99B-7.6). Mitigate at minimum by adding a test per variant that proves it can still be manufactured, since search will no longer find it.

**Converting a `case` factory to a key/value table (7.4):**
1. Create the table with the default stated first.
2. Merge in the specialised key→class pairs.
3. Look the discriminator up; a miss yields the default.
4. Construct the resulting class.
5. Optionally move the pairs out of code into a file or database read at initialization time.

**Dispersing the choosing logic (7.5):**
1. Give every candidate a class-level predicate that answers whether it handles a given value.
2. Give the default candidate a predicate that is unconditionally true.
3. In the factory, search an ordered candidate list for the first predicate that answers true, and construct it.
4. Ensure the default is last in the order.
5. If multiple candidates may legitimately match, replace first-match with collect-all, and have candidates report a priority so the results can be sorted.

**Adding self-registration (7.6):**
1. Give the factory a registry (a list) and a `register(candidate)` entry point that prepends to it.
2. Have each candidate class register itself at definition time.
3. Replace the factory's hard-coded candidate list with the registry.
4. Decide whether the default is registered explicitly by itself or seeded into the registry's initial value — another stability bet (99B-7.15).
5. Decide whether registration names the factory explicitly or relies on finding `register` via inheritance — bet on the more stable dependency.

**Adding auto-registration (7.7):**
1. Identify the quality that all candidates share and that the factory can detect (here: they inherit from the base).
2. Hook the moment that quality is established (here: the subclass-creation hook) and register the candidate from it.
3. Remove the per-candidate registration lines.
4. Ensure the base/default is still in the registry, since the hook will not fire for it — either leave its explicit registration or seed the registry with it.
5. Document the convention, and (99B-7.9) make a non-conforming candidate fail loudly rather than silently vanish.

## 99B Ch8 — Developing a Programming Aesthetic  `notes/99b-ch8.md`

**Extract Class (the recipe, restated in 8.3):**
1. Choose a class name and create the new class.
2. Add a reader and an initializer to encapsulate the primitive data.
3. Copy the methods from the old class to the new — unchanged.
4. Forward messages from the old class to the new.
5. One by one, remove arguments from the new class's methods, and the matching parameters from the old class's message sends.

**Safe wiring order during an Extract Class (8.3), running tests after every step:**
1. Create the empty class; run tests (proves the old code still works and the new file parses).
2. Add the initializer and reader; run tests.
3. Copy the method verbatim into the new class; run tests (syntactic proof only).
4. In the old method, call the new class and *ignore* the result, keeping the old implementation; run tests (proves the new path executes without blowing up).
5. Comment out the old implementation so the new result is actually returned; run tests (proves the extraction is correct).
6. Delete the commented-out code.

**Coding by wishful thinking (8.4) — executable form:**
1. Notice the friction: a clumsy call, a redundant argument, a name that describes mechanism rather than intent.
2. Ask, from the message sender's point of view, what it actually wants from the collaborator. State it as a noun or a request, not as a mechanism.
3. Write that line of code at the call site and comment it out, leaving the working implementation in place beside it.
4. Go to the collaborator and make the wish true — add or rename the method so it answers that message.
5. Run tests. While the wish is commented out, this proves only syntactic correctness.
6. Uncomment the wish, keeping the old implementation below it so the result is still ignored; run tests (proves it executes).
7. Delete the old implementation; run tests (proves it is correct).
8. If tests fail at step 7, undo. Then either drop back to small mechanical steps or TDD the collaborator from scratch.

**Injecting a role / isolating a variant — the five steps (8.5.2):**
1. Identify the code you want to vary.
2. Name the underlying concept.
3. Extract the identified code into its own class.
4. Inject that new role-playing object back into the object it was extracted from.
5. Forward messages from the original class to the injected object.

**Applying that here, in order:** extract `BottleVerse` from `Bottles`; name the *verse template* role; wish for a role-named variable in place of the class name and comment the wish out; add a constructor parameter for the role, defaulted to the concrete class, plus a reader; uncomment the wish; delete the old line. Result: the original class is composed of role-players and can produce a new song for every template injected, without itself changing.

**Curing a Demeter violation (8.6.2):**
1. Add a forwarding method to each intermediate object so each hop is supplied by the object that owns it, and the original sender messages only its direct collaborator.
2. Check the resulting name. If it concatenates the traversal (`xOfYOfZ`), it still encodes the structure — go on to step 3.
3. Ask why the sender wanted the value. Name that reason.
4. Rename the message on the sender *and* on the direct collaborator to that reason-name; the intermediate objects need not change.
5. Verify the improvement by imagining a differently-structured collaborator: if it can satisfy the same message without the sender changing, the abstraction is right.

**Curing a Demeter violation you cannot fix by injecting an instance (8.7):**
1. Recognise that a class is just an object that responds to a construction message, so construction counts as a hop.
2. Check whether an instance could be injected. If the discriminating value is computed *inside* the injecting object, outsiders cannot build the instance and the class must be passed instead.
3. Wish for the single message you want to send to the object you actually hold, taking the discriminator as an argument. Comment it out.
4. Add that message to the collaborator as a class-side forwarder: construct an instance and delegate to it. Name it for the sender's want, never for the chain.
5. Uncomment the wish; delete the old chain.
6. Note what you have gained beyond the Demeter fix: this message is now the API definition of the role. The collaborator's instance methods become private implementation details.

**Pushing object creation to the edge (8.8):**
1. Find the instance method that names a concrete class, and check for converging symptoms — a blank line, and a parameter used only to be converted.
2. Identify a point higher in the stack where the conversion could happen — often the entry point created while fixing a Demeter violation.
3. Wish: perform the conversion at that outer point and pass the resulting object in. Comment the wish out.
4. Make the receiving code tolerate both the old and the new type (99B-8.26).
5. Activate the wish beside the old line so both run; run tests. Then delete the old line; run tests.
6. Remove the temporary type tolerance.
7. Rename the now-misnamed field: add a second reader and assign both fields from the injected value; delete the local conversion and its blank line; introduce an alternate initializer taking the new name; once tests prove it parses, delete the old initializer and the obsolete reader.
8. Optionally, split creation from use entirely by adding a named-constructor entry point that builds the object and a separate entry point that builds-and-asks. The chapter offers this and then defers it — it may be more abstract and indirect than the aesthetic requires, and can wait until someone needs direct access to the object rather than to its result.

**When you are stuck with a new variant requirement (8.2):**
1. Consult the Open-Closed flowchart: is the code open to this? Do you know how to make it open? What is the best-understood smell?
2. If all three answers fail, write the conditional you would otherwise have to add, as commented-out pseudocode.
3. Read the smells it creates.
4. Discard smells that are consequences of other smells (Long Function caused by a Switch Statement).
5. Choose the remaining smell and apply its recipe. Here: unrelated branches ⇒ Extract Class.
6. Delete the pseudocode. Treat the existing implementation as one branch of the imaginary conditional and extract it.

## 99B Ch9 — Reaping the Benefits of Design  `notes/99b-ch9.md`

**P1 — Decide whether a class gets its own unit test (9.1)**
1. Default: yes. Write the test.
2. Consider skipping only if you can assert all four: small, simple, invisible from outside its enclosing object, used in no other context.
3. Check visibility specifically: does anything outside the wrapper name this class, import it, or receive it as an injected dependency? If yes, it is public — it gets its own test.
4. If skipping, confirm empirically that the wrapper's tests execute the code: break a method, run, see failures.
5. Write down the justification.
6. Exception inside the exception: if the class family includes a factory, unit test the factory anyway — for class selection only.
7. Set a revisit condition: any growth in complexity, or any second usage context, restores the requirement for its own test.

**P2 — Move a test to its rightful owner (9.2.1)**
1. Baseline: full suite green; note the test count.
2. Copy one test verbatim into the target test file. Run — count +1, all green.
3. Change only the assertion's subject to the new class's API. Run — count unchanged, all green.
4. Delete the original. Run — count back to baseline, all green.
5. Repeat for the remaining tests; batch the copies only after the process is proven on one.
6. Re-audit the source class's public API for methods now uncovered, and add tests for them.

**P3 — Rename a class safely (9.3.1)**
1. Duplicate the class under the new name; leave the old one in place. Run green.
2. Rename the test class. Run green.
3. Repoint the test's references to the new class name, one at a time. Run green after each.
4. Delete the old class. Run green.
(Five discrete changes, ordered so each is individually revertible.)

**P4 — Purify a test with a Fake (9.3.2)**
1. Write down the story you *wish* the test told, ignoring what real collaborators produce.
2. Create a minimal real object that plays the collaborator's role and produces output matching that wish.
3. Write an alternate version of the test alongside the old one, injecting the fake. Run — proves the new version is syntactically valid.
4. Delete the old version. Run green.
5. Broaden the expectation if the fake's brevity now allows a clearer demonstration (e.g. three verses instead of two, to show it is a range).
6. Note that the test's name may now be stale; defer renaming until the sibling tests are done and a naming pattern emerges.
7. Add a role test for the fake (P6).

**P5 — Extract and inject a context-binding value (9.3.4)**
1. Identify the literal that dictates the test's size or shape.
2. Name the concept it represents; if a nearby method takes the same kind of value under a different meaning, use a *different* name for each.
3. Add readers/fields for the new names.
4. Accept them as constructor parameters, with temporary defaults equal to the current literals (keeps existing tests green).
5. Replace the literals in the method bodies with the new names. Run green.
6. Rewrite the tests to pass explicit values, choosing signalling data (primes, or an outsized number).
7. Once every caller passes a value, delete the relic defaults; keep or generalize only defaults the object can genuinely justify.

**P6 — Install role verification (9.4.2)**
1. Name the role and its API (message name, arity, argument types, return type — as far up the ladder as you need).
2. Write one shared, reusable test that asserts a subject responds to that API.
3. Include it in the test of every production class that plays the role.
4. Include it in a test for every fake that plays the role.
5. When the role's API changes, the shared test and every player must change together — that lockstep failure is the point.

**P7 — Final cleanup pass (9.4.3)**
1. Re-read every class name: does it describe what the class is now?
2. Re-read every default: is it a relic of an obsolete context? Require it, or replace it with a signalling value.
3. Re-read every test name: does it match the pattern its siblings established?
4. Re-read every literal in a test: would a reader wonder whether it matters? Signal if so.
5. Confirm the test shape is uniform.
