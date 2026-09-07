# POODR Ch3 — Managing Dependencies
Source: chapters/poodr-ch3.txt

## Thesis
Well-designed objects have a single responsibility, so they must collaborate; collaboration requires knowing about other objects, and every piece of that knowledge is a dependency that can force one object to change when another does. Most dependencies an object carries are unnecessary side effects of coding style rather than genuine requirements of the job. The chapter gives mechanical techniques to remove or quarantine unnecessary dependencies (injection, isolation, keyword arguments, wrapper factories) and then a strategic rule for the ones that remain: control their *direction* so that every object depends on things that change less often than it does.

## Section map
- 3.1 Understanding Dependencies — an object depends on another when a change to one may force a change to the other.
- 3.1.1 Recognizing Dependencies — the four enumerated kinds of knowledge that constitute a dependency.
- 3.1.2 Coupling Between Objects (CBO) — coupling makes distinct objects behave as one unit; they change, test, and get reused together.
- 3.1.3 Other Dependencies — message chains (Law of Demeter, Ch4) and test-to-code coupling (Ch9) are dependency problems too.
- 3.2 Writing Loosely Coupled Code — each dependency is glue; remove the glue you don't need.
- 3.2.1 Inject Dependencies — pass in the collaborator instead of naming and constructing its class.
- 3.2.2 Isolate Dependencies — when you can't remove a dependency, quarantine it: isolate instance creation, isolate vulnerable external messages.
- 3.2.3 Remove Argument-Order Dependencies — keyword arguments, explicit defaults, wrapping factories for external interfaces.
- 3.3 Managing Dependency Direction — dependencies have direction and the direction is a design decision.
- 3.3.1 Reversing Dependencies — the same collaboration works either way around, so the choice only matters over time.
- 3.3.2 Choosing Dependency Direction — likelihood of change, abstract vs. concrete, number of dependents; the four-zone grid and the Danger Zone.
- 3.4 Summary — the road to maintainability is classes that depend on things that change less often than they do.

## Rules

### POODR-3.1 Count a dependency whenever an object knows one of the four things
- **Rule:** Treat an object as having a dependency whenever it knows (a) the name of another class, (b) the name of a message it intends to send to someone other than `self`, (c) the arguments that message requires, or (d) the order of those arguments.
- **Rationale:** Each item of knowledge is a separate reason the depending object can be forced to change when the depended-on object changes. The book's Gear/Wheel example has four dependencies on Wheel from a single line of code, and most of them are unnecessary — Gear needs none of them to do its job.
- **Trigger:** In a method body, any of: a constructor call or static/class reference to a type other than the enclosing one; a method call on any receiver other than `this`/`self`; a call site that supplies a positional argument list; knowledge of what those positions mean. Mechanically: for each collaborating call, tick off which of the four the code knows.
- **Counter-indication:** Some coupling is inevitable — collaborators must know *something* about each other. The goal is fewest possible, not zero. Knowing the arguments a message requires is called out as unavoidable for the sender.
- **Locator:** §3.1.1 Recognizing Dependencies

### POODR-3.2 Give each class the fewest dependencies it can have
- **Rule:** Design so that each class knows just enough to do its job and nothing more.
- **Rationale:** Unnecessary dependencies make code less reasonable: they multiply the chance that a small change cascades into many changes elsewhere, turning minor tweaks into major undertakings.
- **Trigger:** A class that references several other concrete types, or whose imports/constructor calls exceed what its stated responsibility needs. Also: any knowledge in a class that you cannot justify by pointing at the behavior it enables.
- **Counter-indication:** None stated (the constraint is practical: some knowledge is required to collaborate at all).
- **Locator:** §3.1.1 Recognizing Dependencies

### POODR-3.3 Watch for coupling that makes separate objects into one thing
- **Rule:** Treat tight coupling as a signal that objects have merged into a single unit, and reduce it before they must be changed, tested, or reused.
- **Rationale:** The more one object knows about another, the more they behave as one entity: change one and you must change the other; reuse one and the other comes along; test one and you test the other. Left unchecked, the application becomes an entangled mess where rewriting is cheaper than changing.
- **Trigger:** Observable symptoms — you cannot instantiate class A in a test without constructing B, C, D; a change request to B produces a diff touching A; A cannot be extracted to another module/package without dragging its neighbors.
- **Counter-indication:** The problem lies dormant while nothing changes and nothing is reused; the cost only appears at change time. (Not a reason to ignore it — the book's point is that the cost is deferred, not absent.)
- **Locator:** §3.1.2 Coupling Between Objects (CBO)

### POODR-3.4 Inject dependencies rather than hard-coding class names
- **Rule:** Instead of naming and constructing a collaborator's class inside a method, accept an already-constructed object that responds to the message you need.
- **Rationale:** Hard-coding `Wheel.new(rim, tire)` inside `gear_inches` declares that Gear will only ever compute gear inches for Wheels, refusing collaboration with disks, cylinders, or anything else that has a diameter. What matters is not the class of the object but the message you plan to send it. Injection collapses four dependencies (class name, constructor arguments, their order, the message) down to one: the `diameter` message. The refactor is a pure rearrangement — the resulting class is smaller and the decoupling is free.
- **Trigger:** A `new`/constructor call, static factory call, or module-level import of a concrete class appearing inside a method that does something else. Also any type annotation that names a concrete class where only one or two of its methods are actually used.
- **Counter-indication:** Injection relocates but does not eliminate the knowledge of the concrete class — something, somewhere, still creates the Wheel. The chapter explicitly defers where that responsibility lands; it only insists it does not belong in Gear. Also: you may be constrained by an existing application and unable to change call sites (see POODR-3.5).
- **Locator:** §3.2.1 Inject Dependencies

### POODR-3.5 If you cannot remove a dependency, isolate it
- **Rule:** When constraints prevent removing an unnecessary dependency, quarantine it in one small, explicit, obvious place inside the class.
- **Rationale:** Isolation exposes dependencies instead of concealing them, lowering the barrier to reuse and making later refactoring cheap when circumstances permit. Dependencies are described as foreign invaders to be quarantined: concise, explicit, and isolated. This mirrors Ch2's advice to isolate extraneous responsibilities so they are easy to recognize and remove later.
- **Trigger:** You have identified an unnecessary dependency but changing all callers is out of scope for the current task (legacy code, external constraints, large blast radius).
- **Counter-indication:** Isolation is a second-best outcome, not the goal; the isolated class still knows too much and still cannot collaborate with other types. Do not treat isolation as completion.
- **Locator:** §3.2.2 Isolate Dependencies

### POODR-3.6 Isolate instance creation
- **Rule:** When you must construct a collaborator internally, move the construction out of the business method — either into the constructor or into a single dedicated, lazily-evaluated accessor method.
- **Rationale:** This cleans the business method, reduces its dependency count, and publicly exposes the class's dependency on the collaborator at a single visible point, so it is easy to spot and easy to inject later. The book shows both variants: construct eagerly in `initialize` (unconditionally creates the collaborator each time), or construct lazily in a `wheel` method memoized with `||=` (deferred until first use).
- **Trigger:** A constructor call buried inside a method that computes or does something else, especially inside a loop or a long method.
- **Counter-indication:** Neither variant removes the dependency: the class still takes the collaborator's constructor arguments and still creates its own instance, and still cannot work with any other type. It is a strict improvement, not a fix.
- **Locator:** §3.2.2 Isolate Dependencies → Isolate Instance Creation

### POODR-3.7 Isolate vulnerable external messages
- **Rule:** Wrap an external message (one sent to something other than `self`) that is embedded inside a complex method in a small dedicated method of its own, so the complex method sends only messages to `self`.
- **Rationale:** A complex method is both more likely to need changing and more likely to be damaged when changed; an external dependency buried inside it is doubly exposed. Wrapping makes the complex method more abstract and confines any fallout from a rename or signature change in the collaborator to one trivial wrapper. This is the same method you would write to DRY out repeated references — the difference is timing: you write it preemptively to remove the dependency, not reactively to remove duplication.
- **Trigger:** A `foo.bar()` call on an external object appearing in the middle of a long or math-heavy method; or the same external call appearing more than once in a class.
- **Counter-indication:** Not every external method deserves this treatment — apply it to references that are *likely to change* (the "most vulnerable" dependencies), not to every call. For a simple one-line method containing the class's only reference, the book says the code is already fine.
- **Locator:** §3.2.2 Isolate Dependencies → Isolate Vulnerable External Messages

### POODR-3.8 Prefer keyword arguments over positional arguments
- **Rule:** Default to naming arguments at the call site rather than depending on their position; fall back to positional only when the list is short, stable, and obvious.
- **Rationale:** Senders of a positional signature depend on argument order, so any reordering forces every caller to change. Worse, the fear of breaking callers deters you from changing a signature even when the design calls for it. Keyword arguments may be passed in any order, and let the receiver add or remove arguments and defaults without side effects on callers. Switching trades a dependency on order for a dependency on names — a healthier, more stable dependency. It also produces explicit documentation at both ends of the message.
- **Trigger:** A call site passing two or more positional arguments, especially of the same or coercible types; a signature you expect to churn; any function whose arguments a reader cannot name from the call site alone.
- **Counter-indication:** Keywords add verbosity, which is a cost paid for future flexibility. Some argument lists are so stable and obvious that keywords are overkill (the book's example: a `Point` taking x and y). Mixed styles within one application are fine — do not proactively retrofit an existing codebase; introduce keywords as you touch code and only when they add clarity or enable a refactoring.
- **Locator:** §3.2.3 Remove Argument-Order Dependencies → Use Keyword Arguments

### POODR-3.9 Declare defaults explicitly, and send a message when a default needs computing
- **Rule:** Put simple defaults directly in the parameter list; when producing the default requires logic, call a method on `self` from the parameter list rather than branching inside the body.
- **Rationale:** Keeping defaults in the signature (rather than hidden in the body or in the caller) keeps the interface self-documenting and makes an argument optional at one visible place. Because initialization runs in the context of the new instance, it is entirely appropriate for it to send messages to itself to compute a default.
- **Trigger:** Defaulting logic inside a constructor/function body (`x = x ?? …`, `if (!opts.foo) opts.foo = …`); magic values assigned by every caller; a "config object" whose fields are conditionally patched after construction.
- **Counter-indication:** Embed *simple* defaults in the parameter list; only reach for a message when computing the default takes real code.
- **Locator:** §3.2.3 Remove Argument-Order Dependencies → Explicitly Define Defaults

### POODR-3.10 Wrap external multiparameter construction in a factory you own
- **Rule:** When you must repeatedly construct instances of a class whose positional signature you do not own, DRY the construction into a single factory method/module that exposes a named-argument interface, and have your application depend on that.
- **Rationale:** The classes in your application should depend on code that you own. The wrapper isolates all knowledge of the external interface in one place and simultaneously provides a better interface for your application. Its sole purpose is to create instances of another class — the book uses the word *factory* for exactly this, with no negative connotation intended. Do not let external dependencies permeate your code; wrap each in a method you own.
- **Trigger:** More than one call site constructing a third-party/framework type; any construction of a type from a package you cannot edit; positional constructor arguments coming from a dependency's public API.
- **Counter-indication:** None stated for the technique itself; the book notes it is "perfect for cases where you are forced to depend on external interfaces that you cannot change," implying that when you *do* control the signature, POODR-3.8 is the direct fix.
- **Locator:** §3.2.3 Remove Argument-Order Dependencies → Isolate Multiparameter Initialization

### POODR-3.11 Choose the direction of every dependency deliberately
- **Rule:** Recognize that any collaboration can be arranged with the dependency pointing either way, and treat which way it points as a deliberate design decision rather than an accident of how you happened to write it.
- **Rationale:** Reversing Gear→Wheel to Wheel→Gear does no apparent harm and yields the same result, so in an application that never changed the choice would not matter. But applications do change, and the direction chosen today has consequences for the life of the application: get it right and the app stays pleasant to maintain; get it wrong and dependencies gradually take over.
- **Trigger:** Any new collaboration between two objects; any time you find yourself writing "A needs something from B" — ask whether B should instead be told what it needs by A, or vice versa.
- **Counter-indication:** None stated. (The book notes the runtime behavior is identical either way, so this decision cannot be validated by tests — only by reasoning about change.)
- **Locator:** §3.3.1 Reversing Dependencies

### POODR-3.12 Depend on things that change less often than you do
- **Rule:** Point every dependency at something whose likelihood of change is lower than that of the depending object.
- **Rationale:** This single heuristic stands in for the whole of §3.3 and rests on three separate truths: (1) some classes are more likely than others to have requirements change; (2) concrete classes are more likely to change than abstract ones; (3) changing a class with many dependents has widespread consequences. Following it at every opportunity causes a healthy design to evolve even when you cannot classify each class confidently.
- **Trigger:** For each outgoing dependency, compare change-likelihood of self vs. target. Concrete signals that a target changes *more* often than you: it is a recent, still-churning module; it is application-specific business logic; its git history shows frequent edits; it is a fast-moving framework.
- **Counter-indication:** In the fog of development it is often not obvious which class goes where; the rule is a heuristic applied opportunistically, not a classification exercise to complete up front.
- **Locator:** §3.3.2 Choosing Dependency Direction

### POODR-3.13 Rank everything you depend on by likelihood of change, including code you did not write
- **Rule:** Assign every class you use — yours, the standard library's, your frameworks' — a relative ranking of how likely it is to change, and use that ranking when choosing dependency direction.
- **Rationale:** Language base classes change far less often than your own code, so depending on them is safe without further thought. Frameworks are generally more stable than your code but not automatically so — a rapidly developing framework can change more often than your application, and only you can assess its maturity.
- **Trigger:** Introducing a dependency on a new library or framework; depending on a pre-1.0 or rapidly-versioning package; depending on another team's actively-developed internal module.
- **Counter-indication:** None stated; the ranking is relative and per-application.
- **Locator:** §3.3.2 → Understanding Likelihood of Change

### POODR-3.14 Depend on abstractions, not concretions
- **Rule:** Arrange dependencies so that what you depend on is an abstraction — a set of messages a category of things responds to — rather than a specific concrete class and its construction details.
- **Rationale:** *Abstract* is used in the dictionary sense: "disassociated from any specific instance." Abstractions represent common, stable qualities and are therefore less likely to change than the concrete classes they were extracted from, so depending on an abstraction is always safer. Injecting Wheel into Gear is exactly this transition: Gear stops depending on `Wheel`, `Wheel.new`, and `Wheel.new(rim, tire)` and starts depending on the far more abstract fact that it holds something responding to `diameter`.
- **Trigger:** A parameter or field typed as a concrete class when only a subset of its methods is used; construction details (argument lists, order) appearing in a consumer; a consumer that would break if handed a different-but-equivalent implementation.
- **Counter-indication:** In a dynamic language the abstraction is implicit and can be created casually or unknowingly; the book notes statically typed languages force you to declare it explicitly, which is a *benefit* — the abstraction is always intentional. For design purposes treat the virtual interface as if it were as real as a class: it has dependents and must be accounted for during design.
- **Locator:** §3.3.2 → Recognizing Concretions and Abstractions

### POODR-3.15 Avoid dependent-laden classes
- **Rule:** Limit the number of dependents any one class accumulates, and if a class has many, ensure it is stable and abstract enough to deserve them.
- **Rationale:** The obvious cost of a dependent-laden class is that changing it ripples through the application. The less obvious cost is that *merely having* such a class is harmful: it comes under enormous pressure to never change under any circumstances, and the application may be permanently handicapped by your reluctance to pay the price of changing it.
- **Trigger:** Count inbound references. A module imported by a large fraction of the codebase; a "god" utility or shared types file; a class whose change requests are routinely deferred or worked around because "too much depends on it."
- **Counter-indication:** Many dependents are fine — even inevitable — when the target is abstract and stable (Zone A); dependencies are *supposed* to cluster around abstractions.
- **Locator:** §3.3.2 → Avoiding Dependent-Laden Classes

### POODR-3.16 Treat a concrete class with many dependents as a Danger Zone alarm
- **Rule:** When a very specific, concrete class has many dependents, do not assume it is stable — assume it is in the Danger Zone and either make it abstract, reduce its dependents, or reverse the dependencies.
- **Rationale:** Zone D (high likelihood of change × many dependents) contains the classes that make an application painful to change: simple requests become nightmares as each change cascades through every dependent, and far-away breakage originates here. Classes do not become abstract by acquiring dependents; they safely acquire dependents *because* they are already abstract. If you believe a concrete, dependent-laden class is unlikely to change, think again — your alarm bells should be ringing.
- **Trigger:** A class that is both (a) concrete/business-specific/frequently edited and (b) widely imported. Detectable mechanically: high inbound-reference count combined with high commit frequency.
- **Counter-indication:** None stated. The book adds the inverse warning: you can guarantee an application becomes unmaintainable by making Zone D classes change *more* often than their dependents, which maximizes the consequences of every change.
- **Locator:** §3.3.2 → Finding the Dependencies That Matter

### POODR-3.17 Do not let message chains reach through intermediaries
- **Rule:** Avoid designs where an object knows another who knows another who knows the behavior it wants.
- **Rationale:** Chaining is the "message sent to someone other than self" dependency, magnified: it creates a dependency between the original object and *every* object and message along the route, so a change to any intermediate object may force the first object to change.
- **Trigger:** More than one dot / chained property access reaching behavior on a distant object.
- **Counter-indication:** Given full treatment in Ch4 (Law of Demeter), where the book qualifies which chains are acceptable. See POODR-4.x.
- **Locator:** §3.1.3 Other Dependencies

### POODR-3.18 Do not over-couple tests to code
- **Rule:** Design tests so they depend on behavior, not on implementation structure.
- **Rationale:** Tests refer to code and therefore depend on it; the natural tendency of new-to-testing programmers is to couple them too tightly, so tests break on every refactoring even when behavior is unchanged. Test-to-code over-coupling has the same consequence as code-to-code over-coupling: changes cascade into the tests.
- **Trigger:** A refactoring with no behavior change that breaks tests; tests asserting on private methods, internal call sequences, or construction details.
- **Counter-indication:** Full treatment deferred to Ch9 "Designing Cost-Effective Tests."
- **Locator:** §3.1.3 Other Dependencies

## Vocabulary
- **Dependency** — the relation where a change to one object may force a change to another; concretely, one of the four kinds of knowledge in §3.1.1.
- **Coupling (CBO, Coupling Between Objects)** — the accumulated dependency between two objects; the more one knows about the other, the more tightly coupled and the more they behave as a single entity.
- **Dependency injection** — supplying a collaborator object from outside instead of naming and constructing its class internally; reduces dependencies on class name, constructor arguments, and their order to a single dependency on a message.
- **Isolating a dependency** — quarantining an unavoidable dependency in one explicit, concise place so it is visible and cheap to change later.
- **External message** — a message sent to something other than `self`.
- **Factory** — an object whose sole purpose is to create instances of some other class. The book uses the term without negative connotation.
- **Wrapping method / wrapper** — a method you own that encapsulates an interface you do not own, so your code depends on your code.
- **Abstract** — "disassociated from any specific instance"; an idea about code, not a technical construct. Abstractions represent common, stable qualities.
- **Concretion** — a specific class plus its construction details (name, constructor arity, argument order).
- **Virtual interface / duck type** — the implicit abstraction defined by a set of messages; for design purposes treat it as real as a class, with its own dependents.
- **Likelihood of requirements change** — a per-class ranking, applicable to your code, base library code, and framework code alike.
- **Zone A** — few/no changes, many dependents. Abstract classes and interfaces. Inevitable and healthy in a well-designed app.
- **Zone B** — few changes, few dependents. Neutral; least design concern.
- **Zone C** — likely to change, few dependents. Concrete classes; fine, because nothing much depends on them.
- **Zone D (Danger Zone)** — guaranteed to change, many dependents. The root of cascading change and baffling far-away breakage.

## Smells and diagnostics
- **Hard-coded class name in a method** — detect: a constructor/static call to another class inside a method that does other work — prescribes: inject the collaborator (POODR-3.4); if impossible, isolate creation in the constructor or a lazy accessor (POODR-3.6).
- **Unjustified attachment to type** — detect: a class refuses to work with an object that has the right behavior because it names a specific class or checks a type — prescribes: depend on the message, not the class; extract the duck type.
- **External message buried in a complex method** — detect: `collaborator.msg()` inside a long/math-heavy method — prescribes: extract a one-line wrapper method so the complex method sends only messages to `self` (POODR-3.7).
- **Positional-argument call sites** — detect: two or more positional arguments at call sites, especially same-typed — prescribes: keyword/named arguments with explicit defaults (POODR-3.8, POODR-3.9).
- **Repeated construction of an external type** — detect: multiple call sites doing `new ThirdPartyThing(a, b, c)` — prescribes: a single factory/wrapper you own, exposing named arguments (POODR-3.10).
- **Message chain / train wreck** — detect: behavior reached through two or more intermediate objects — prescribes: full treatment in Ch4; the dependency spans every object in the chain (POODR-3.17).
- **Concrete class with many dependents** — detect: high inbound-reference count on a business-specific, frequently-changing class — prescribes: alarm bells; suspect Zone D, extract an abstraction or reverse the dependency (POODR-3.16).
- **The frozen class** — detect: change requests to a class are habitually deferred or routed around because "too much depends on it" — prescribes: it is dependent-laden; reduce dependents or make it abstract (POODR-3.15).
- **Tests that break on refactoring** — detect: behavior-preserving change breaks tests — prescribes: reduce test-to-code coupling (POODR-3.18).
- **Woven-mat application** — detect: you cannot construct or reuse any one object without dragging in several others — prescribes: routine injection habit; the alternative is an application where rewriting becomes cheaper than changing.

## Procedures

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

## TypeScript translation notes
- **Keyword arguments**: TS/JS has no keyword-argument syntax. The equivalent is a single destructured options object with an inline-declared type, which gives order-independence, per-field defaults in the signature, and named call sites:
  ```ts
  function makeGear({ chainring = 40, cog = 18, wheel }: GearOpts) { /* ... */ }
  makeGear({ wheel, cog: 11, chainring: 52 });
  ```
  Note one asymmetry: the book's "complex default computed by sending a message to self" works because Ruby's `initialize` runs in instance context. In TS, a default in a destructuring pattern can only call a free function or a value already destructured earlier in the same pattern — not an instance method of the object being constructed. Put the computed default in a module-level function, a static, or the constructor body.
- **Abstractions**: the book notes that statically typed languages force you to declare the interface explicitly, and calls that a benefit. TypeScript gives you both: structural typing means a `interface HasDiameter { diameter(): number }` behaves like a Ruby duck type (any conforming object passes, no `implements` needed), while still making the abstraction a nameable, greppable, dependent-counting design artifact. Declare the interface — the counting of dependents in §3.3.2 depends on the abstraction being a real thing.
- **Depend on the interface, not the class**: in TS this is mechanical — type parameters and fields as the narrow interface, never the implementing class. `constructor(private wheel: HasDiameter)` rather than `constructor(private wheel: Wheel)`. Importing a class only for its *type* also drags the module into the dependency graph unless you use `import type`, which erases at compile time; prefer `import type` for pure-type references so the runtime dependency really disappears.
- **Lazy memoized creation**: Ruby's `@wheel ||= Wheel.new(...)` becomes `this.#wheel ??= new Wheel(...)` (`??=` not `||=`, since `||=` would recompute on falsy-but-valid values like `0` or `""`).
- **Factory as a module**: the book uses a Ruby module (not a class) for `GearWrapper` to signal "you never instantiate this." In TS the direct equivalent is an exported function, or a module of exported functions — do not create a class with only static methods to express this.
- **Counting dependents**: TS/JS gives you better mechanical tooling for §3.3.2 than the book assumes — "find all references" / import-graph analysis gives inbound dependent counts, and `git log --format= --name-only | sort | uniq -c` approximates likelihood-of-change. The Zone A–D grid can be computed, not just estimated. (inference)
- **Barrel files (`index.ts` re-exports)** raise apparent inbound-reference counts and hide the real dependency direction; count references to the concrete module, not the barrel. (inference)
- **Language/stdlib stability**: the book's "Ruby base classes change less often than your own code" maps to the JS standard library and TC39 built-ins, which are effectively frozen. It does *not* map to the npm ecosystem, where a dependency can change far more often than your application — apply POODR-3.13 aggressively to package.json.

## Quotable
- "An object depends on another object if, when one object changes, the other might be forced to change in turn." — §3.1 Understanding Dependencies
- "a class should know just enough to do its job and not one thing more" — §3.1.1 Recognizing Dependencies
- "It is not the class of the object that's important, it's the message you plan to send to it." — §3.2.1 Inject Dependencies
- "Gear is now smarter because it knows less." — §3.2.1 Inject Dependencies
- "Depend on things that change less often than you do" — §3.3.2 Choosing Dependency Direction

## Cross-references
- Ch2 (Single Responsibility) — isolating extraneous *responsibilities* is the same move as isolating unnecessary *dependencies*; single responsibility is what makes collaboration (and hence dependency) necessary in the first place.
- Ch4 (Creating Flexible Interfaces) — §3.1.3 defers message chains / Law of Demeter to Ch4; the public/private interface split extends "depend on things that change less often" down to the method level; §3.2.2's wrapping method reappears as Ch4's "Minimize Context" advice.
- Ch5 (Duck Typing) — the abstraction that injection creates ("something that responds to `diameter`") is a duck type; §3.3.2's "virtual interface" is Ch5's subject.
- Ch6 (Inheritance) — the third route to behavior (inherit it) that this chapter does not cover.
- Ch9 (Designing Cost-Effective Tests) — test-to-code coupling, deferred from §3.1.3.
- POODR-3.4 / POODR-3.14 together are the Dependency Inversion Principle stated without the name. (inference)
