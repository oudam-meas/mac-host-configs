# POODR Ch2 — Designing Classes with a Single Responsibility
Source: chapters/poodr-ch2.txt

## Thesis
You know how to write the code; the problem is knowing where to put it. This chapter answers that with one organizing rule: a class should do the smallest possible useful thing, so that every class has a single, well-defined responsibility. Single responsibility is what makes classes reusable and what keeps change local, and it is the first step toward code that is Transparent, Reasonable, Usable, and Exemplary (TRUE). The chapter also teaches how to keep that responsibility intact while you are still ignorant — by depending on behavior rather than data, by giving methods single responsibilities too, and by isolating extra responsibilities instead of prematurely committing to new classes.

## Section map
- Chapter opening — the class is the most visible structure even though the message is the foundation; the goal is code that works now *and* is easy to change forever.
- 2.1 Deciding What Belongs in a Class — the organization problem, not the technical one.
- 2.1.1 Grouping Methods into Classes — your classes constrain everyone's imagination downstream, and you will never know less than you know today.
- 2.1.2 Organizing Code to Allow for Easy Changes — defines "easy to change" concretely and derives the four TRUE qualities.
- 2.2 Creating Classes That Have a Single Responsibility — states the rule: smallest possible useful thing.
- 2.2.1 An Example Application: Bicycles and Gears — a `Gear` class grows `rim` and `tire` to compute gear inches, and in doing so acquires a second responsibility and breaks its own callers.
- 2.2.2 Why Single Responsibility Matters — multi-responsibility classes can neither be partially reused nor safely depended upon.
- 2.2.3 Determining If a Class Has a Single Responsibility — two tests: interrogate the class, and describe it in one sentence.
- 2.2.4 Determining When to Make Design Decisions — weigh the future cost of doing nothing against the cost of a wrong guess and against the lie the code tells.
- 2.3 Writing Code That Embraces Change — techniques that pay off now and later.
- 2.3.1 Depend on Behavior, Not Data — hide instance variables; hide data structures.
- 2.3.2 Enforce Single Responsibility Everywhere — single-responsibility methods; isolate extra responsibilities in classes.
- 2.4 Finally, the Real Wheel — the feature request (circumference) arrives and supplies the information needed to extract `Wheel`; because the behavior was already isolated, the change is painless.
- 2.5 Summary — classes that do one thing isolate that thing, allowing change without consequence and reuse without duplication.

## Rules

### POODR-2.1 Insist on simplicity while you are ignorant
- **Rule:** When you cannot yet see the right structure, choose the simplest arrangement that works today and is cheap to rearrange.
- **Rationale:** At the start of a project you cannot possibly group methods into classes correctly; you will never know less than you know right now. Design is more about preserving changeability than achieving perfection.
- **Trigger:** A design discussion where every option seems both permanent and perilous; a first implementation of a domain you have not modelled before.
- **Counter-indication:** Simplicity is not a licence to skip the mechanical refactorings in 2.3 — those apply even when the design is unclear (POODR-2.20).
- **Locator:** Chapter opening / 2.1.1 Grouping Methods into Classes

### POODR-2.2 Satisfy two separate criteria: works now, changeable forever
- **Rule:** Evaluate every class against both "does it do what it is supposed to do right now" and "can it be changed later" — these are different criteria and passing one says nothing about the other.
- **Rationale:** Today's application is a standing target at a known range and can be beaten into submission by force of will. It only has to work once; it has to be easy to change forever.
- **Trigger:** "It works" offered as the justification for a structure; a passing test suite used as evidence of good design.
- **Counter-indication:** None stated.
- **Locator:** Chapter opening

### POODR-2.3 Write TRUE code
- **Rule:** Make code Transparent, Reasonable, Usable, and Exemplary.
- **Rationale:** "Easy to change" is too broad to act on, so it is defined as: changes have no unexpected side effects; small requirement changes require correspondingly small code changes; existing code is easy to reuse; and the easiest way to make a change is to add code that is itself easy to change. Code with the four TRUE qualities meets both today's and the future's needs.
- **Trigger:** Any evaluation of a design; use the four qualities as the scoring dimensions.
- **Counter-indication:** Code can be Transparent and Reasonable merely because it has no dependencies yet (as `Gear` initially is) — that is not evidence of good design, only of isolation. Re-check when dependencies arrive.
- **Locator:** 2.1.2 Organizing Code to Allow for Easy Changes
  - **Transparent** — the consequences of a change are obvious both in the code being changed and in distant code that depends on it.
  - **Reasonable** — the cost of a change is proportional to the benefit that change achieves.
  - **Usable** — existing code can be used in new and unexpected contexts.
  - **Exemplary** — the code encourages whoever changes it next to preserve these same qualities.

### POODR-2.4 Give each class a single responsibility
- **Rule:** A class should do the smallest possible useful thing.
- **Rationale:** Reusable classes are pluggable units of well-defined behavior with few entanglements; an application of them is a box of building blocks. A class with several responsibilities has them thoroughly entangled, so you can neither extract the part you want (forcing duplication, which raises maintenance cost and bugs) nor safely reuse the whole (because it has many reasons to change, and each change may break every dependent).
- **Trigger:** A class whose constructor arguments belong to more than one concept; a class that changes for reasons unrelated to the caller that depends on it; the impulse to copy a method out of a class rather than call it.
- **Counter-indication:** SRP does not require that a class do only one very narrow thing, nor that it change for only a single nitpicky reason. It requires cohesion — that everything the class does be highly related to its purpose.
- **Locator:** 2.2 Creating Classes That Have a Single Responsibility / 2.2.2 Why Single Responsibility Matters / 2.2.3

### POODR-2.5 Interrogate the class
- **Rule:** Rephrase each of the class's methods as a question addressed to the class; every question must make sense.
- **Rationale:** "Please, Mr. Gear, what is your ratio?" is reasonable; "what is your tire?" is ridiculous. A question that sounds absurd marks behavior that belongs elsewhere.
- **Trigger:** Any class you suspect of doing too much; run it over the full public method list, including accessors.
- **Counter-indication:** Do not dismiss a nonsense question on the grounds that the member "is just data." From the point of view of every other object, anything the class responds to is just another message — and if it responds, someone will send it.
- **Locator:** 2.2.3 Determining If a Class Has a Single Responsibility

### POODR-2.6 Apply the one-sentence "and/or" test
- **Rule:** Describe the class in one sentence. If the description needs "and," it has more than one responsibility; if it needs "or," it has more than one and they are not even related.
- **Rationale:** A class that does the smallest useful thing is simple to describe; difficulty describing it is evidence of low cohesion.
- **Trigger:** Naming a new class or module; reviewing a class whose name is vague (`Manager`, `Helper`, `Service`, `Util`).
- **Counter-indication:** The sentence itself may need refining before the verdict is trustworthy — "calculate the ratio between two toothed sprockets" and "calculate the effect a gear has on a bicycle" give different verdicts about `gear_inches`, though both agree `tire` is wrong.
- **Locator:** 2.2.3 Determining If a Class Has a Single Responsibility

### POODR-2.7 Treat everything the class responds to as a message someone will send
- **Rule:** Assume every method a class exposes will be called by someone, and that changing or removing it will surprise them.
- **Rationale:** From outside, there is no distinction between "real behavior" and "just an attribute" — it is all messages. If `Gear` responds to `tire`, someone will send `tire`, and that sender is in for a rude surprise when `Gear` changes.
- **Trigger:** An accessor or helper exposed publicly "just for convenience"; a public method added to satisfy one test.
- **Counter-indication:** None stated — though 2.3.1 offers `private` as the mitigation when a method is needed internally only.
- **Locator:** 2.2.3 Determining If a Class Has a Single Responsibility

### POODR-2.8 Postpone a design decision when doing nothing costs no more later
- **Rule:** Ask "what is the future cost of doing nothing today?" When that cost equals the current cost, postpone; make the decision only when you must, with the information you have then.
- **Rationale:** The future is uncertain and you will never know less than now. Being torn between equally plausible alternatives wastes time and often ends in the wrong choice. Waiting is often the most cost-effective course, especially in a small, single-developer, well-understood piece of code.
- **Trigger:** Two or more plausible decompositions with no requirement distinguishing them; the urge to create a class because the current one "feels wrong."
- **Counter-indication:** Postponement is only safe while the code has no dependencies. `Gear` was Transparent and Reasonable solely because nothing depended on it; once it acquires dependencies it violates both goals and should be reorganized then. Also weigh POODR-2.9.
- **Locator:** 2.2.4 Determining When to Make Design Decisions

### POODR-2.9 Do not let the code tell a lie
- **Rule:** Remember that the structure of every class is a message to future maintainers about your intentions, and weigh that against postponing.
- **Rationale:** Muddled `Gear` is neither Usable nor Exemplary: it has multiple responsibilities so it should not be reused, and it is not a pattern that should be replicated. Other developers believe your intentions are reflected in the code; while you wait for information, someone may reuse it or copy its pattern, propagating the lie.
- **Trigger:** A class you have privately decided is wrong but left in place; a pattern in the codebase you would not want copied.
- **Counter-indication:** This tension between "improve it now" and "improve it later" always exists and has no fixed answer — a good designer makes informed tradeoffs and accepts that every choice has a price.
- **Locator:** 2.2.4 Determining When to Make Design Decisions

### POODR-2.10 Depend on behavior, not on data
- **Rule:** Access everything — including your own state — by sending messages, so that each piece of behavior is defined in exactly one place.
- **Rationale:** This is what DRY means: when behavior lives in one place, any change to it is a change in one place. Data referenced directly is referenced everywhere; behavior invoked by message is defined once.
- **Trigger:** The same field read directly in several methods or several files; a shape being destructured identically at many call sites.
- **Counter-indication:** None stated; the chapter treats it as unconditional.
- **Locator:** 2.3.1 Depend on Behavior, Not Data

### POODR-2.11 Hide instance variables, even from the class that owns them
- **Rule:** Always wrap instance variables in accessor methods and use the accessor internally; never refer to the raw variable in behavior.
- **Rationale:** A wrapped variable turns data (referenced all over) into behavior (defined once). The accessor becomes the only place in the code that understands what that value means, so you can redefine the meaning — a simple multiplier, or a conditional adjustment — with a single change. Adjusting a value ten times referenced directly is a code-destroying mess; adjusting one accessor is a behavior change.
- **Trigger:** `@var` (TS: `this.field`) appearing inside a method body other than the constructor/initializer.
- **Counter-indication:** The book notes two consequences to manage: the accessor is public by default (see POODR-2.12), and the data/object distinction starts to dissolve — which it treats as a feature, since most things are better thought of as plain old objects.
- **Locator:** 2.3.1 Hide Instance Variables

### POODR-2.12 Restrict accessor visibility when the value is not part of the interface
- **Rule:** If an accessor exists only to serve the class's own behavior, make it private.
- **Rationale:** Wrapping a variable in a method creates a public method by default, which by POODR-2.7 is a promise to the outside world. `private` keeps the one-definition benefit without making the promise.
- **Trigger:** An accessor generated purely so internal methods can avoid touching the raw field; a getter with no external caller.
- **Counter-indication:** None stated.
- **Locator:** 2.3.1 Hide Instance Variables

### POODR-2.13 Hide data structures behind objects that respond to messages
- **Rule:** Never index into a complicated data structure in behavior; convert the structure once, at the boundary, into small objects with named accessors.
- **Rationale:** A direct index means the method knows both its own job and where each value lives in the structure — so a structural change forces a code change. Such references are leaky: they escape encapsulation and spread through the code, and they are not DRY, because "rims are at [0]" gets duplicated. They also obscure what the data actually is. Isolating the knowledge in one conversion method means an input change costs one edit.
- **Trigger:** `cell[0]`, `row[1]`, positional array/tuple access, nested map/dictionary lookups by literal key, or `data.map(x => ...x[0]...)` appearing in more than one method; a comment explaining what an index means (`// 0 is rim, 1 is tire`).
- **Counter-indication:** It costs a few extra lines to define the wrapper and the conversion; the book judges this a minor inconvenience against the permanent cost of repeatedly indexing. No case is given where indexing wins.
- **Locator:** 2.3.1 Hide Data Structures

### POODR-2.14 Prefer fixing the input over wrapping it
- **Rule:** If you control the input, pass in a useful object in the first place; only if you are compelled to accept a messy structure should you wrap it.
- **Rationale:** Wrapping is the fallback, not the goal — but when you cannot change the caller, hide the mess even from yourself.
- **Trigger:** A constructor or function taking a raw array-of-arrays / untyped record whose producer is code you own.
- **Counter-indication:** It is not always possible to control the input; externally owned data structures are exactly the case wrapping protects against.
- **Locator:** 2.3.1 Hide Data Structures

### POODR-2.15 Give each method a single responsibility
- **Rule:** Apply the same single-responsibility rule to methods: interrogate them, describe them in one sentence, and split them when the description needs "and."
- **Rationale:** The same reasons apply as for classes — one responsibility makes a method easy to change and easy to reuse. Beyond that, single-responsibility methods expose previously hidden qualities of the class, remove the need for comments, encourage reuse (others follow the pattern and write small methods in turn), and are easy to move to another class when better design information arrives.
- **Trigger:** A method whose name uses "and"; a method with a blank-line-separated second half; a method that both decides and acts.
- **Counter-indication:** None stated. The book explicitly denies that extracting a method already used internally is overdesign — it merely reorganizes code currently in use.
- **Locator:** 2.3.2 Extract Extra Responsibilities from Methods

### POODR-2.16 Separate iteration from the action performed on each element
- **Rule:** When a method both iterates a collection and computes something per element, split it into an iterating method and a single-element method.
- **Rationale:** This is a common and easy-to-recognize case of multiple responsibility. `diameters` both walked the wheels and computed a diameter; splitting it produced a reusable single-wheel `diameter`, which you already needed.
- **Trigger:** A non-trivial expression inline inside a `map`/`filter`/`reduce`/`forEach` callback.
- **Counter-indication:** None stated.
- **Locator:** 2.3.2 Extract Extra Responsibilities from Methods

### POODR-2.17 Treat message sends as free during design
- **Rule:** While designing, act as if sending a message costs nothing; accept the extra indirection an extraction introduces and address performance later if it turns out to matter.
- **Rationale:** The most important design goal right now is code that is easily changeable; performance can be improved later, if need be.
- **Trigger:** A refactoring rejected on the grounds of an added call, allocation, or level of indirection, with no measurement.
- **Counter-indication:** "if need be" — the book allows for later optimization, it does not forbid it.
- **Locator:** 2.3.2 Extract Extra Responsibilities from Methods

### POODR-2.18 Replace explanatory comments with extracted, well-named methods
- **Rule:** If a bit of code inside a method needs a comment, extract that bit into its own method and let the method name carry the explanation.
- **Rationale:** Comments are not executable and are therefore a form of decaying documentation — out-of-date comments are commonplace. A method name serves the same purpose and cannot rot away from the code.
- **Trigger:** An inline comment describing *what* a following expression computes (e.g. the note that the tire goes around the rim twice).
- **Counter-indication:** None stated.
- **Locator:** 2.3.2 Extract Extra Responsibilities from Methods

### POODR-2.19 Extract methods to *find* the design, not only to express it
- **Rule:** Perform these small refactorings even when you do not know the ultimate design — especially then.
- **Rationale:** They are needed precisely because the design is not clear. Isolating wheel diameter into its own method made it obvious that the method depended solely on things belonging to `Wheel`, which is what revealed that the method belonged there. You do not have to know where you are going to use good design practices to get there; good practices reveal design.
- **Trigger:** "We should wait until we understand the domain before refactoring" — this rule inverts that.
- **Counter-indication:** Refactoring must not alter behavior: the extraction did not change how diameter was calculated, it only isolated it.
- **Locator:** 2.3.2 Extract Extra Responsibilities from Methods

### POODR-2.20 Isolate extra responsibilities you cannot yet remove
- **Rule:** When a class holds a responsibility you are not ready to promote into its own public class, isolate it inside the class (a nested/private value object with its own behavior) rather than leaving it smeared through the primary class.
- **Rationale:** Casting the choice as "either the behavior is in `Gear` or it isn't" is shortsighted; the goal is to preserve single responsibility while making the fewest design commitments possible. Any decision made in advance of an explicit requirement is a guess — don't decide, preserve the ability to decide later.
- **Trigger:** A cohesive cluster of methods and fields inside a class that has nothing to do with the class's one-sentence description, where you are unsure whether a public abstraction is warranted; a design restriction preventing new public classes; fear that others will start depending on a class you may change your mind about.
- **Counter-indication:** Nesting signals that the inner thing exists only in the context of the outer one. When real-world common sense says otherwise (a wheel plainly exists without a gear), the nesting is an experiment in code organization, not the long-term goal.
- **Locator:** 2.3.2 Isolate Extra Responsibilities in Classes

### POODR-2.21 Defend the primary class's responsibility fiercely
- **Rule:** Decide what the class is responsible for, enforce that decision, and never let extraneous responsibilities leak in — separate them if you can, isolate them if you cannot.
- **Rationale:** Stated as the summary of the technique for muddled classes: concentrate on the primary class, decide its responsibilities, and enforce the decision.
- **Trigger:** A change request that would add a field or method outside the class's one-sentence description; the argument "it's only one more method."
- **Counter-indication:** None stated.
- **Locator:** 2.3.2 Isolate Extra Responsibilities in Classes

### POODR-2.22 Let the next feature request supply the missing design information
- **Rule:** Wait for a concrete new requirement to tell you whether an isolated responsibility deserves its own class, then promote it.
- **Rationale:** The request for wheel circumference was exactly the information needed: it created an explicit application need for a `Wheel` usable independently of `Gear`. Because the behavior had already been isolated, the promotion was painless.
- **Trigger:** A new requirement that needs an isolated inner behavior *outside* its current host; the second caller of something previously private.
- **Counter-indication:** Do not wait when enough information already exists — the chapter says common sense already supported an independent `Wheel`, and that not every domain is that clear-cut.
- **Locator:** 2.4 Finally, the Real Wheel

### POODR-2.23 Aim for good enough, not perfect
- **Rule:** Stop when both classes have a single responsibility and the code is good enough; do not keep polishing toward perfection.
- **Rationale:** The final code is not perfect, but in some ways it achieves a higher standard: it is good enough.
- **Trigger:** A refactor continuing after the responsibilities are clean.
- **Counter-indication:** None stated.
- **Locator:** 2.4 Finally, the Real Wheel

### POODR-2.24 Do not change a method's required arguments casually
- **Rule:** Treat any change to the number or order of a method's required arguments as breaking every existing caller.
- **Rationale:** Adding `rim` and `tire` to `Gear.initialize` silently broke the two-argument callers; the book calls this something that would normally have to be dealt with instantly, and it was survivable only because the application was tiny and had no other callers.
- **Trigger:** Adding a required parameter to a constructor or exported function; reordering parameters.
- **Counter-indication:** It can be ignored when the method genuinely has no other callers — a judgement about the actual caller set, not about the code's size in the abstract. (Ch3 develops argument-order dependency properly; the resolution here is the optional `wheel=nil` parameter in the final listing.)
- **Locator:** 2.2.1 An Example Application: Bicycles and Gears

## Vocabulary
- **Responsibility** — the smallest possible useful thing a class does; per Wirfs-Brock and Wilkerson's RDD, "a class has responsibilities that fulfill its purpose."
- **Single Responsibility Principle (SRP)** — the requirement that a class be cohesive, i.e. that everything it does be highly related to its purpose. Explicitly *not* the requirement that it do one narrow thing or change for one nitpicky reason.
- **Cohesion** — the property of everything in a class being related to its central purpose; "highly cohesive" and "has a single responsibility" are used interchangeably.
- **TRUE** — the acronym for the four qualities of changeable code: Transparent, Reasonable, Usable, Exemplary.
- **Transparent** — the consequences of a change are obvious in the changing code *and* in distant code that depends on it.
- **Reasonable** — the cost of a change is proportional to the benefit it achieves.
- **Usable** — existing code can be used in new and unexpected contexts.
- **Exemplary** — the code encourages those who change it to preserve these qualities; a pattern worth replicating.
- **Easy to change** (operational definition) — changes have no unexpected side effects; small requirement changes need correspondingly small code changes; existing code is easy to reuse; the easiest way to make a change is to add code that is itself easy to change.
- **DRY (Don't Repeat Yourself)** — used here specifically as shorthand for "every tiny bit of behavior lives in one and only one place," which is what makes behavior-change cheap.
- **Leaky references** — direct references into a data structure that escape encapsulation and spread through the code.
- **Struct** (Ruby) — a convenient way to bundle attributes together with accessor methods without writing an explicit class; used to turn a raw structure into small objects that answer messages.
- **Wheelify** — the book's name for the boundary method that converts an incoming raw structure into an array of small named objects; the only place that knows the input's shape.
- **Gear ratio / gear inches** — domain terms: ratio = chainring teeth / cog teeth; gear inches = wheel diameter × ratio; wheel diameter = rim diameter + twice tire diameter.

## Smells and diagnostics
- **Absurd interrogation** — detect: rephrasing a method as a question to the object produces nonsense ("what is your tire?") — prescribes: the behavior belongs on a different object; extract or isolate it.
- **"And" in the one-sentence description** — detect: you cannot describe the class without conjoining two things — prescribes: more than one responsibility; split.
- **"Or" in the one-sentence description** — detect: the description offers alternatives — prescribes: more than one responsibility, and they are unrelated; split urgently.
- **Direct instance-variable reference in behavior** — detect: `@var` / `this.field` used outside the initializer — prescribes: wrap it in an accessor and call the accessor.
- **Index-into-structure with an explanatory comment** — detect: `cell[0]` plus `# 0 is rim` — prescribes: convert the structure once at the boundary into named objects; delete the comment.
- **Structural knowledge duplicated across methods** — detect: two or more methods that know the same positional or key layout — prescribes: not DRY; isolate that knowledge in one conversion method.
- **Iteration mixed with per-element computation** — detect: a real expression inside a `collect`/`map` block — prescribes: split into an iterating method and a single-element method.
- **A comment inside a method body** — detect: any explanatory comment about what the next lines compute — prescribes: extract those lines into a method whose name says it.
- **Class with a responsibility that its name does not cover** — detect: `Gear` holding `rim` and `tire` — prescribes: extract to a new class if you have the information; otherwise isolate inside the class.
- **Class that changes for unrelated reasons** — detect: commits to a class driven by requirements from different stakeholders or features — prescribes: multiple responsibilities; every such change risks breaking every dependent.
- **Urge to copy a method out of a class instead of calling it** — detect: duplication as the only way to get at part of a class's behavior — prescribes: the class's responsibilities are entangled; separate them.
- **Transparent and Reasonable only because nothing depends on it** — detect: a class scoring well while having zero dependents — prescribes: this is isolation, not good design; re-evaluate the moment dependencies appear.

## Procedures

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

## TypeScript translation notes
- **`attr_reader` → getter, `readonly` field, or neither.** Ruby has no way to reference a value without either touching `@var` or defining a method, so "always wrap" is a hard rule there. In TS, `private readonly rim: number` accessed as `this.rim` already reads like a message send and can be replaced by a `get rim()` later without changing any call site — the class-internal half of POODR-2.11 is largely satisfied by the language. What does *not* come free is the external half: a public `readonly` field cannot later grow behavior (a computed adjustment) without changing its declaration, and it cannot be made lazy. (inference) The practical TS form of the rule: keep fields `private`/`#`, expose values through `get` accessors, and if a value is read in more than one method, give it a getter even when it looks like plain data.
- **`private` visibility.** Ruby's `private` is runtime-enforced. TS `private` is compile-time only and invisible to JavaScript callers; `#field` and `get #x` (private methods via `#` prefix) are genuinely enforced. Use `private` for POODR-2.12's intent inside a TS-only codebase; use `#` when the module is consumed as JavaScript or published as a package.
- **`Struct.new(:rim, :tire)` → several TS shapes, ranked.** A `class Wheel { constructor(readonly rim: number, readonly tire: number) {} diameter() { … } }` is the closest analogue and is what `Struct.new(...) do ... end` becomes. A plain `interface Wheel { rim: number; tire: number }` plus free functions is *not* equivalent — it reproduces the data/behavior split Ch1 warns about. A `type` + factory function returning an object literal with methods is acceptable where you want structural typing and no `new`.
- **Nested class for isolation.** Ruby nests `Wheel = Struct.new(...)` inside `Gear`. In TS the equivalents are: a class declared in the same module but not exported (best — no public commitment, trivially promoted later by adding `export`), or a `static` nested class if you want the namespacing. Non-exported is the truer translation of POODR-2.20, because "not exported" is exactly "makes no design commitment."
- **Hiding data structures in a structurally typed language.** TS tuple types and destructuring (`const [rim, tire] = cell`) give you *names at one call site*, which Ruby's `cell[0]` cannot. This is genuinely better than the book's bad example — but it does not satisfy POODR-2.13, because the knowledge that position 0 is the rim is still duplicated at every destructuring site. The rule survives unchanged: map at the boundary, once. Labelled tuple types (`[rim: number, tire: number]`) are documentation, not encapsulation.
- **Boundary conversion.** `wheelify` maps onto a parse/adapter function at the edge of the system — hand-written, or a schema parser (zod/valibot) whose `parse` returns the domain object. The design property that matters is not validation but that exactly one function knows the wire shape. (inference) A TS-specific corollary: `JSON.parse(...) as Wheel[]` defeats this entirely, because the assertion spreads shape knowledge without centralising it.
- **Duck typing vs structural typing.** In the book, `diameters` works because each element *responds to* `rim` and `tire`. TS says the same thing at compile time with a structural interface, so the technique is expressible more safely — declare the minimal interface the method needs (`{ rim: number; tire: number }` or `{ diameter(): number }`) rather than importing the `Wheel` class type. This is Ch5's duck typing arriving early and cheaply.
- **Nothing here needs mixins or `method_missing`.** Ch2 uses no Ruby metaprogramming beyond `attr_reader` and `Struct`, both of which are ordinary class syntax in TS. Do not reach for decorators or `Proxy` to reproduce them.
- **DRY and "message sends are free."** In JS, an extra method call is essentially free after JIT warm-up, so POODR-2.17 translates without caveat — with two real exceptions to keep in mind before optimizing anything: allocating a wrapper object *per element* in a hot loop over very large arrays, and getters that hide expensive recomputation. Measure before treating either as a reason not to extract.

## Quotable
- "A class should do the smallest possible useful thing; that is, it should have a single responsibility." — 2.2 Creating Classes That Have a Single Responsibility
- "Design is more the art of preserving changeability than it is the act of achieving perfection." — 2.1.1 Grouping Methods into Classes
- "Always wrap instance variables in accessor methods instead of directly referring to variables." — 2.3.1 Hide Instance Variables
- "If you are compelled to take a messy structure, hide the mess even from yourself." — 2.3.1 Hide Data Structures
- "Good practices reveal design." — 2.3.2 Extract Extra Responsibilities from Methods

## Cross-references
- **Depends on POODR Ch1** — TRUE is the concrete form of Ch1's "reduce the cost of change"; POODR-2.8's postponement is Ch1's "don't anticipate specific future requirements" applied to a single class; POODR-2.9 restates Ch1's overdesign/underdesign tension.
- **Sets up POODR Ch3 (Managing Dependencies)** — POODR-2.24 (argument-count changes break callers) and the final `wheel=nil` parameter are the opening of Ch3's dependency injection and argument-order arguments; POODR-2.8's "postpone until dependencies arrive" is the trigger Ch3 acts on.
- **Sets up POODR Ch4 (Creating Flexible Interfaces)** — POODR-2.7 (anything you respond to is a public promise) and POODR-2.12 (visibility) become the public/private interface distinction.
- **Sets up POODR Ch5 (Duck Typing)** — POODR-2.13's "each enumerated thing responds to `rim` and `tire`" is duck typing in embryo.
- **Sets up POODR Ch9 (Cost-Effective Tests)** — single-responsibility classes and methods are what make the unit under test isolable.
- **99 Bottles Ch1–2** — the same postponement discipline appears as Shameless Green and "wait for information"; 99 Bottles' flocking rules and its treatment of "when is a new class justified" extend POODR-2.20 and POODR-2.22.
