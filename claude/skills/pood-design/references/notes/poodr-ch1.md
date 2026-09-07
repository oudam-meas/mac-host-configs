# POODR Ch1 — Object-Oriented Design
Source: chapters/poodr-ch1.txt

## Thesis
Software that succeeds will be changed, and change is what makes design matter. Change is hard because objects must know things about each other to send messages, and that knowledge is a dependency that propagates change outward. Object-oriented design is therefore the practice of arranging code — principally, of managing dependencies — so that objects can tolerate change. The goal is not a perfect prediction of the future but the preservation of options: design now so that you can still design later, at the lowest cost per feature.

## Section map
- 1.1 In Praise of Design — argues the moral and economic case: the techniques that make code pleasant are the same ones that make it cheap.
- 1.1.1 The Problem Design Solves — design is only necessary because requirements change; without change, design would be irrelevant.
- 1.1.2 Why Change Is Hard — messages require senders to know about receivers; that knowledge is a dependency, and unmanaged dependencies make change cascade.
- 1.1.3 A Practical Definition of Design — design is the arrangement of code; its purpose is to preserve future options and reduce the cost of change, not to anticipate specific requirements.
- 1.2 The Tools of Design — principles and patterns are the designer's tools, not the design itself.
- 1.2.1 Design Principles — SOLID, DRY, Law of Demeter; empirical metrics research (Chidamber & Kemerer, Basili, Laing & Coleman) supports them.
- 1.2.2 Design Patterns — patterns name and solve recurring problems; misapplication, not the pattern, produces bad code.
- 1.3 The Act of Design — knowing the tools does not build the furniture; skill in applying them determines the result.
- 1.3.1 How Design Fails — three failure modes: no design, overdesign, and design divorced from programming.
- 1.3.2 When to Design — Agile requires design (small, continuous, feedback-driven), and forbids Big Up Front Design.
- 1.3.3 Judging Design — SLOC and OOD metrics are proxies; the real metric is cost per feature over the timeframe that matters, and technical debt is a deliberate loan.
- 1.4 A Brief Introduction to Object-Oriented Programming — defines the vocabulary (object, message, class, method, attribute, instance, type, encapsulation) by contrast with procedural languages.
- 1.4.1 Procedural Languages — fixed data types and a chasm between data and behavior.
- 1.4.2 Object-Oriented Languages — objects unite data and behavior, encapsulate their own data, and respond to messages; the type system is open-ended.
- 1.5 Summary — principles and patterns are visible but insufficient; the skill is applying theory at the right time in the right amount.

## Rules

### POODR-1.1 Design for change, because change is certain
- **Rule:** Assume every application that survives will need to change, and arrange code today so that change is cheap tomorrow.
- **Rationale:** Requirements always change — customers didn't know what they wanted, you learned something, or success bred demand. Applications that resist change make each change more expensive than the last.
- **Trigger:** Any decision framed as "we'll only ever need X" or "this is a one-off script"; any code being written that will outlive its first delivery.
- **Counter-indication:** If an application genuinely will never change, design does not matter (the book grants this as a hypothetical, then denies it ever occurs in practice).
- **Locator:** 1.1.1 The Problem Design Solves

### POODR-1.2 Treat OOD as dependency management
- **Rule:** Frame every design question as "what does this object have to know about that object, and can it know less?"
- **Rationale:** A message sender must know things about its receiver; that knowledge is a dependency, and dependencies are the channel through which change propagates. Objects that know too much are picky about their context, hard to reuse, painful to test, and get duplicated instead of reused.
- **Trigger:** Adding a call from one module to another; a class naming a concrete collaborator, its constructor signature, its argument order, or its internal data shape.
- **Counter-indication:** None stated (Ch3 develops the technique; here it is only the framing).
- **Locator:** 1.1.2 Why Change Is Hard

### POODR-1.3 Do not design for anticipated specific requirements
- **Rule:** Never add structure whose only justification is a future requirement nobody has asked for.
- **Rationale:** Programmers are not psychics; designs that anticipate specific future requirements almost always end badly. Practical design accepts that *something* will change without guessing *what*, so it preserves options rather than choosing among imagined futures.
- **Trigger:** Words like "we might later want", "for extensibility", "so we can swap it out"; an abstraction, interface, config flag, or plugin point with exactly one current implementation and no current second caller.
- **Counter-indication:** This is not a licence to write undesigned code — the same chapter says design is required, just not anticipatory design.
- **Locator:** 1.1.3 A Practical Definition of Design

### POODR-1.4 Do not do Big Up Front Design
- **Rule:** Do not fully specify and document the anticipated inner workings of all features before writing the software.
- **Rationale:** Any big design created in advance of working software cannot be correct, so building to that spec guarantees software that misses the real need. BUFD then turns customers and programmers adversarial, and the design documents become material for assigning blame rather than roadmaps.
- **Trigger:** A request to produce a complete architecture/spec for an unbuilt system; a schedule that treats "design phase complete" as a gate before implementation starts.
- **Counter-indication:** "No BUFD" does not mean "no design." OOD's narrow domain — arranging the code you have so it is easy to change — is still required, and Agile needs it more, not less.
- **Locator:** 1.3.2 When to Design

### POODR-1.5 Keep design attached to programming
- **Rule:** Let design emerge from the feedback loop of writing code in small increments; do not accept designs handed down by people who are not writing the code.
- **Rationale:** Design is a process of progressive discovery that depends on a timely, incremental feedback loop. When design is dictated from afar, early misunderstandings get cemented into the code and no adjustment is possible.
- **Trigger:** A design decision arriving with no accompanying working code; a large refactor plan written before any of the affected code has been touched or tested.
- **Counter-indication:** None stated.
- **Locator:** 1.3.1 How Design Fails / 1.3.2 When to Design

### POODR-1.6 Avoid overdesign
- **Rule:** Apply a principle or pattern only when the problem it solves is actually present in the code in front of you.
- **Rationale:** Partially informed designers apply principles inappropriately and see patterns where none exist, building elaborate structures that then hem them in. The diagnostic phrase is the refusal "it wasn't designed to do that."
- **Trigger:** A pattern chosen by name before the problem was articulated; layers, factories, or strategy objects with a single implementation; a structure that must be modified in several coordinated places to admit an obviously reasonable new case.
- **Counter-indication:** The fault is misapplication, not the pattern — do not conclude that patterns are bad; master the tool.
- **Locator:** 1.3.1 How Design Fails / 1.2.2 Design Patterns

### POODR-1.7 Use principles and patterns as tools, not as goals
- **Rule:** Treat SOLID, DRY, LoD, and the GoF patterns as instruments to be selected for a problem, not as a checklist the code must satisfy.
- **Rationale:** Knowing how finished software should look does not cause it to build itself; the result reflects the programmer's skill with the tools. Patterns are near-perfect solutions *for the problems they solve*.
- **Trigger:** A review comment that cites a principle's name without naming the change it would make cheaper.
- **Counter-indication:** None stated; the principles are empirically supported (see POODR-1.8), so they are not merely opinion to be discounted.
- **Locator:** 1.2 The Tools of Design / 1.3 The Act of Design

### POODR-1.8 Trust the principles; they are empirically supported
- **Rule:** Do not dismiss the design principles as taste — accept that following them measurably improves code.
- **Rationale:** Chidamber & Kemerer (1994) and Basili (1995) correlated metrics (class size, class entanglement, inheritance depth and breadth, methods invoked per message) with quality; Laing & Coleman (2001) reproduced the result on NASA Goddard applications, one of 1,617 classes and over 500,000 lines.
- **Trigger:** A "that's just your opinion" objection to a design principle.
- **Counter-indication:** The early studies used very small student applications; the NASA replication is what makes the conclusion safe.
- **Locator:** 1.2.1 Design Principles

### POODR-1.9 Read metrics asymmetrically
- **Rule:** Treat bad OOD metrics as proof of bad design, but never treat good metrics as proof of good design.
- **Rationale:** Code that scores poorly will be hard to change. But it is possible to build a beautiful design that over-anticipates the future: it scores well and is still expensive when the real future arrives. Metrics cannot identify a design that does the wrong thing in the right way.
- **Trigger:** A quality gate, lint score, or complexity report being used as the sole evidence that a design is sound; conversely, a high-scoring module that nobody can extend.
- **Counter-indication:** Metrics remain useful because they are unbiased — don't discard them, just don't mistake the proxy for the measurement.
- **Locator:** 1.3.3 Judging Design

### POODR-1.10 Never judge by volume of code
- **Rule:** Do not use lines of code (or any output-volume measure) as a proxy for productivity or quality.
- **Rationale:** SLOC says nothing about quality: it penalizes the efficient programmer, rewards the verbose, is trivially gamed, and alters the reward structure in ways that harm the code.
- **Trigger:** A diff being praised or criticized for its size alone; a target expressed as amount of code produced.
- **Counter-indication:** None stated.
- **Locator:** 1.3.3 Judging Design

### POODR-1.11 Judge design by cost per feature over the timeframe that matters
- **Rule:** Decide how much design to do by asking what it costs per feature across the interval you actually care about, given your skill and your deadline.
- **Rationale:** Design costs time now and pays back later; the break-even point depends on the programmer and the horizon. Design that pays back this afternoon compounds forever; design that starts paying in a year may never be worth it.
- **Trigger:** A choice between shipping now and restructuring first; estimating a refactor.
- **Counter-indication:** Cost, feature, and time are each individually hard to define, track, and measure — this is the ideal metric, not an available one.
- **Locator:** 1.3.3 Judging Design

### POODR-1.12 Do not let design prevent delivery
- **Rule:** Stop designing and ship when continued design would cause you to miss the delivery the business needs.
- **Rationale:** Delivering half of a well-designed application may be worth exactly as much as delivering nothing. When design prevents on-time delivery, you have lost.
- **Trigger:** A refactor expanding to block a committed release; "we can't ship until the architecture is right."
- **Counter-indication:** This is not permission to skip design routinely — it is the boundary condition on POODR-1.11.
- **Locator:** 1.3.3 Judging Design

### POODR-1.13 Take technical debt knowingly, and expect to repay it
- **Rule:** When the present value of a feature outweighs any future cost, deliberately compromise the design — and record that you have borrowed against the future.
- **Rationale:** Sometimes lack of a feature today would end the business, in which case tomorrow's code cost is irrelevant. Such a compromise is a loan that will be repaid, quite likely with interest.
- **Trigger:** A time-critical requirement where the clean design is not achievable in the window.
- **Counter-indication:** Debt taken unknowingly or habitually is not the same move; the rule requires that the tradeoff be informed and time-bounded.
- **Locator:** 1.3.3 Judging Design

### POODR-1.14 Encapsulate: let each object control access to its own data
- **Rule:** Give objects behavior and let each decide how much of its data to expose; reach other objects only by sending them messages.
- **Rationale:** Procedural code separates data from behavior, so data is passed around to code that could do anything to it — influences are unpredictable and untraceable. Objects close that gap by hiding their data behind the messages they answer.
- **Trigger:** A record/struct being passed around and mutated by unrelated functions; a "data" module and a separate "logic" module operating on it.
- **Counter-indication:** None stated in Ch1 (Ch2 sharpens this into concrete rules).
- **Locator:** 1.4.2 Object-Oriented Languages

### POODR-1.15 Design in terms of messages, not procedures
- **Rule:** Model the domain as objects sending messages rather than as a predefined sequence of steps.
- **Rationale:** Failures of OOD look like coding failures but are failures of perspective. In a world of objects, new arrangements of behavior emerge without being explicitly coded — you need only objects with behavior, not a scripted interaction.
- **Trigger:** A class whose methods are the ordered steps of one workflow; a "manager"/"processor" that orchestrates other objects' data rather than asking them for behavior.
- **Counter-indication:** None stated. The book notes messages will turn out to be more important than objects, but gives them equal weight this early.
- **Locator:** Chapter opening / 1.4 A Brief Introduction to Object-Oriented Programming

## Vocabulary
- **Design** — the arrangement of the code in an application; an art, not an assembly line, since two competent programmers will arrange the same solution differently.
- **Object-oriented design (OOD)** — a set of coding techniques for arranging dependencies so that objects tolerate change. Narrower than "design" in BUFD, which means specifying a whole system in advance.
- **Dependency** — the knowledge a message sender must have about its receiver; the thing that stands in the way of change.
- **Message** — what one object sends to another to invoke behavior; the core organizing idea of OO, more fundamental than the object.
- **Object** — a unit combining behavior with data to which it alone controls access.
- **Class** — a blueprint for constructing similar objects; itself an object (an instance of `Class` in Ruby).
- **Method** — a definition of behavior, invoked in response to a message. Ruby finds and invokes the right method on the right object for a sent message.
- **Attribute** — a definition of a variable within a class.
- **Instantiate** — to create a new instance from a class; instances share methods and attribute names but hold their own data.
- **Type** — in a procedural language, a variable's single data type, which tells you which operations are valid. In Ruby an object may have many types, one always from its class; type tells you which messages it responds to.
- **Encapsulation** — an object hiding its data from the world, each object deciding how much to expose.
- **Data type (procedural)** — one of a fixed, built-in set of kinds of data, with operations built into the language syntax rather than into the data.
- **BUFD (Big Up Front Design)** — completely specifying and documenting the anticipated future inner workings of all features before building; possibly including deciding the arrangement of all code in advance.
- **SLOC** — source lines of code; a historical productivity metric that measures effort and complexity but not quality.
- **Technical debt** — a deliberate design compromise made to gain time now, understood as a loan repaid later with interest.
- **Break-even point (for design)** — the moment at which the time spent designing has been repaid by the time it saves; varies by programmer skill and by horizon.

## Smells and diagnostics
- **"Yes, I can add that feature, but it will break everything"** — detect: the phrase itself, or a small requirement whose estimate is dominated by collateral edits — prescribes: this is the *no design* failure mode; the application has unmanaged dependencies and needs design applied, not more features.
- **"No, I can't add that feature; it wasn't designed to do that"** — detect: the phrase, or a reasonable requirement that the existing abstraction structurally forbids — prescribes: this is the *overdesign* failure mode; the anticipated future was wrong. Remove speculative structure rather than adding more.
- **"I can write this, but it's not what you want and you'll be sorry"** — detect: implementers with no authority over the design they're implementing — prescribes: this is the *design separated from programming* failure mode; restore the feedback loop.
- **Change radiating in concentric circles** — detect: a small, seemingly insignificant enhancement forces edits to collaborators, then to their collaborators — prescribes: unmanaged dependencies; objects know too much about one another.
- **Picky objects** — detect: a class that needs its world to be "just so" — hard to instantiate in a test, hard to use in a new context, and therefore copy-pasted rather than reused — prescribes: it knows too much; reduce what it must know.
- **Tests that feel like a hindrance** — detect: tests caught in the crossfire of every change and treated as an obstacle — prescribes: symptom of poor design, not of testing; fix the design.
- **Poorly designed small application** — detect: everything connected to everything, survivable only because one person can hold it in their head — prescribes: fix it now; successful small tar pits grow into big ones.
- **Pattern abuse** — detect: a well-known pattern applied to a problem it does not solve, producing complicated and confusing code — prescribes: fault the application, not the pattern; remove it.

## Procedures
**Deciding how much design to do (from 1.3.3):**
1. Identify the timeframe that actually matters for this code (today's survival, this quarter, the lifetime of the product).
2. Estimate the cost of the design work now.
3. Estimate when the payback begins, given your own skill — this morning's payback compounds; next year's may never arrive.
4. If the payback lands inside the timeframe that matters, do the design. If it does not, or if the design work would push you past a delivery you must hit, ship and record the technical debt.

**Judging an existing design (from 1.3.3):**
1. Run the metrics. Poor scores are conclusive evidence of a design that will be hard to change.
2. Good scores prove nothing — separately ask whether the design anticipates a specific future. If it does, it may score well and still be expensive.
3. Fall back to the real question: what will the next feature cost?

## TypeScript translation notes
- **Types and messages.** Ruby's "an object may have many types, one from its class; type tells you which messages it responds to" is close to TypeScript's structural typing, but the mechanism differs. In Ruby the set of messages is discovered at runtime; in TS the compiler checks it up front. The practical consequence for later chapters: TS gives you the book's "type = set of messages understood" idea *by default* — an interface literally is a set of messages, and any object with matching members satisfies it, with no `implements` declaration required. Prefer narrow structural interfaces (`{ diameter(): number }`) over nominal base classes when expressing "responds to".
- **Classes as objects.** Ruby's `String` class is an instance of `Class`, which is why OO languages are open-ended. TS classes are values at runtime too (you can pass a constructor as `new () => T`), but there is no metaclass and no reopening of built-ins. Do not translate "the language is built of objects" into monkey-patching `Array.prototype` — the TS analogue of extending the language is defining your own domain types, which is exactly the point the book is making.
- **Encapsulation.** Ruby's `private` is enforced at runtime. TypeScript's `private` is erased at compile time and is bypassable from JavaScript; `#field` (ECMAScript private) is the only genuinely enforced form. When POODR says an object controls access to its own data, prefer `#field` (or a closure) where enforcement matters, and `private` where a compiler-checked convention suffices.
- **Data/behavior chasm.** The procedural style the book contrasts against is the default in much TS: plain `interface` data shapes plus free functions in a `utils`/`service` module. That arrangement is not wrong per se, but it is the pattern this chapter is warning about — the data has no control over what happens to it. (inference) The nearest safe TS compromise is to keep the interface but funnel all mutation through a single module that owns it, so there is still exactly one place that knows the shape.
- **Metrics tooling.** Where the book says "run a Ruby metrics gem", the TS equivalents are ESLint complexity/max-depth rules, `dependency-cruiser` or `madge` for cycles and fan-out, `ts-prune` for dead exports, and type-coverage tools. The asymmetric reading rule (POODR-1.9) applies unchanged.
- **DRY and the Law of Demeter** are language-neutral and carry over directly; SOLID's Dependency Inversion has an additional TS-specific form — depend on an `interface` declared by the consumer rather than on the concrete class's own exported type.

## Quotable
- "Object-oriented design is about managing dependencies." — 1.1.2 Why Change Is Hard
- "Design is thus an art, the art of arranging code." — 1.1.3 A Practical Definition of Design
- "The purpose of design is to allow you to do design later, and its primary goal is to reduce the cost of change." — 1.1.3 A Practical Definition of Design
- "It doesn't guess the future; it preserves your options for accommodating the future." — 1.1.3 A Practical Definition of Design
- "When the act of design prevents software from being delivered on time, you have lost." — 1.3.3 Judging Design

## Cross-references
- **Sets up POODR Ch2** — "reduce the cost of change" is made concrete as the TRUE qualities (Transparent, Reasonable, Usable, Exemplary) and as the Single Responsibility Principle.
- **Sets up POODR Ch3 (Managing Dependencies)** — POODR-1.2 is the thesis Ch3 turns into technique (injection, isolation, argument order).
- **Sets up POODR Ch4–5 (Flexible Interfaces, Duck Typing)** — POODR-1.15's "design in messages" and the Ch1 definition of type as "the messages you respond to."
- **Sets up POODR Ch6 (Inheritance)** — Ch1 explicitly defers inheritance, noting only that `Gear < Object` can be ignored for now.
- **Sets up POODR Ch9 (Designing Cost-Effective Tests)** — "tests caught in the crossfire" and the cost-per-feature framing.
- **99 Bottles Ch1–3** — the same "don't anticipate the future; wait for information" stance appears there as Shameless Green and the Open/Closed workflow; 99 Bottles' "make the change easy, then make the easy change" is the operational form of POODR-1.3.
