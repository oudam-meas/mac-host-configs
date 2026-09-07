# Trigger index — what to look for in code that puts each rule in play

The same 366 rules keyed by **trigger**: what you can observe in code, or in a request, that puts the rule in play. This is the file to scan when reviewing code — it maps observations to rules, where `42-rules-index.md` maps rules to statements.


## POODR Ch1 — Object-Oriented Design  `notes/poodr-ch1.md`

- **POODR-1.1 Design for change, because change is certain** — Any decision framed as "we'll only ever need X" or "this is a one-off script"; any code being written that will outlive its first delivery.
- **POODR-1.2 Treat OOD as dependency management** — Adding a call from one module to another; a class naming a concrete collaborator, its constructor signature, its argument order, or its internal data shape.
- **POODR-1.3 Do not design for anticipated specific requirements** — Words like "we might later want", "for extensibility", "so we can swap it out"; an abstraction, interface, config flag, or plugin point with exactly one current implementation and no current second caller.
- **POODR-1.4 Do not do Big Up Front Design** — A request to produce a complete architecture/spec for an unbuilt system; a schedule that treats "design phase complete" as a gate before implementation starts.
- **POODR-1.5 Keep design attached to programming** — A design decision arriving with no accompanying working code; a large refactor plan written before any of the affected code has been touched or tested.
- **POODR-1.6 Avoid overdesign** — A pattern chosen by name before the problem was articulated; layers, factories, or strategy objects with a single implementation; a structure that must be modified in several coordinated places to admit an obviously reasonable new case.
- **POODR-1.7 Use principles and patterns as tools, not as goals** — A review comment that cites a principle's name without naming the change it would make cheaper.
- **POODR-1.8 Trust the principles; they are empirically supported** — A "that's just your opinion" objection to a design principle.
- **POODR-1.9 Read metrics asymmetrically** — A quality gate, lint score, or complexity report being used as the sole evidence that a design is sound; conversely, a high-scoring module that nobody can extend.
- **POODR-1.10 Never judge by volume of code** — A diff being praised or criticized for its size alone; a target expressed as amount of code produced.
- **POODR-1.11 Judge design by cost per feature over the timeframe that matters** — A choice between shipping now and restructuring first; estimating a refactor.
- **POODR-1.12 Do not let design prevent delivery** — A refactor expanding to block a committed release; "we can't ship until the architecture is right."
- **POODR-1.13 Take technical debt knowingly, and expect to repay it** — A time-critical requirement where the clean design is not achievable in the window.
- **POODR-1.14 Encapsulate: let each object control access to its own data** — A record/struct being passed around and mutated by unrelated functions; a "data" module and a separate "logic" module operating on it.
- **POODR-1.15 Design in terms of messages, not procedures** — A class whose methods are the ordered steps of one workflow; a "manager"/"processor" that orchestrates other objects' data rather than asking them for behavior.

## POODR Ch2 — Designing Classes with a Single Responsibility  `notes/poodr-ch2.md`

- **POODR-2.1 Insist on simplicity while you are ignorant** — A design discussion where every option seems both permanent and perilous; a first implementation of a domain you have not modelled before.
- **POODR-2.2 Satisfy two separate criteria: works now, changeable forever** — "It works" offered as the justification for a structure; a passing test suite used as evidence of good design.
- **POODR-2.3 Write TRUE code** — Any evaluation of a design; use the four qualities as the scoring dimensions.
- **POODR-2.4 Give each class a single responsibility** — A class whose constructor arguments belong to more than one concept; a class that changes for reasons unrelated to the caller that depends on it; the impulse to copy a method out of a class rather than call it.
- **POODR-2.5 Interrogate the class** — Any class you suspect of doing too much; run it over the full public method list, including accessors.
- **POODR-2.6 Apply the one-sentence "and/or" test** — Naming a new class or module; reviewing a class whose name is vague (`Manager`, `Helper`, `Service`, `Util`).
- **POODR-2.7 Treat everything the class responds to as a message someone will send** — An accessor or helper exposed publicly "just for convenience"; a public method added to satisfy one test.
- **POODR-2.8 Postpone a design decision when doing nothing costs no more later** — Two or more plausible decompositions with no requirement distinguishing them; the urge to create a class because the current one "feels wrong."
- **POODR-2.9 Do not let the code tell a lie** — A class you have privately decided is wrong but left in place; a pattern in the codebase you would not want copied.
- **POODR-2.10 Depend on behavior, not on data** — The same field read directly in several methods or several files; a shape being destructured identically at many call sites.
- **POODR-2.11 Hide instance variables, even from the class that owns them** — `@var` (TS: `this.field`) appearing inside a method body other than the constructor/initializer.
- **POODR-2.12 Restrict accessor visibility when the value is not part of the interface** — An accessor generated purely so internal methods can avoid touching the raw field; a getter with no external caller.
- **POODR-2.13 Hide data structures behind objects that respond to messages** — `cell[0]`, `row[1]`, positional array/tuple access, nested map/dictionary lookups by literal key, or `data.map(x => ...x[0]...)` appearing in more than one method; a comment explaining what an index means (`// 0 is rim, 1 is tire`).
- **POODR-2.14 Prefer fixing the input over wrapping it** — A constructor or function taking a raw array-of-arrays / untyped record whose producer is code you own.
- **POODR-2.15 Give each method a single responsibility** — A method whose name uses "and"; a method with a blank-line-separated second half; a method that both decides and acts.
- **POODR-2.16 Separate iteration from the action performed on each element** — A non-trivial expression inline inside a `map`/`filter`/`reduce`/`forEach` callback.
- **POODR-2.17 Treat message sends as free during design** — A refactoring rejected on the grounds of an added call, allocation, or level of indirection, with no measurement.
- **POODR-2.18 Replace explanatory comments with extracted, well-named methods** — An inline comment describing *what* a following expression computes (e.g. the note that the tire goes around the rim twice).
- **POODR-2.19 Extract methods to *find* the design, not only to express it** — "We should wait until we understand the domain before refactoring" — this rule inverts that.
- **POODR-2.20 Isolate extra responsibilities you cannot yet remove** — A cohesive cluster of methods and fields inside a class that has nothing to do with the class's one-sentence description, where you are unsure whether a public abstraction is warranted; a design restriction preventing new public classes; fear that others will start depending on a class you may change your mind about.
- **POODR-2.21 Defend the primary class's responsibility fiercely** — A change request that would add a field or method outside the class's one-sentence description; the argument "it's only one more method."
- **POODR-2.22 Let the next feature request supply the missing design information** — A new requirement that needs an isolated inner behavior *outside* its current host; the second caller of something previously private.
- **POODR-2.23 Aim for good enough, not perfect** — A refactor continuing after the responsibilities are clean.
- **POODR-2.24 Do not change a method's required arguments casually** — Adding a required parameter to a constructor or exported function; reordering parameters.

## POODR Ch3 — Managing Dependencies  `notes/poodr-ch3.md`

- **POODR-3.1 Count a dependency whenever an object knows one of the four things** — In a method body, any of: a constructor call or static/class reference to a type other than the enclosing one; a method call on any receiver other than `this`/`self`; a call site that supplies a positional argument list; knowledge of what those positions mean. Mechanically: for each collaborating call, tick off which of the four the code knows.
- **POODR-3.2 Give each class the fewest dependencies it can have** — A class that references several other concrete types, or whose imports/constructor calls exceed what its stated responsibility needs. Also: any knowledge in a class that you cannot justify by pointing at the behavior it enables.
- **POODR-3.3 Watch for coupling that makes separate objects into one thing** — Observable symptoms — you cannot instantiate class A in a test without constructing B, C, D; a change request to B produces a diff touching A; A cannot be extracted to another module/package without dragging its neighbors.
- **POODR-3.4 Inject dependencies rather than hard-coding class names** — A `new`/constructor call, static factory call, or module-level import of a concrete class appearing inside a method that does something else. Also any type annotation that names a concrete class where only one or two of its methods are actually used.
- **POODR-3.5 If you cannot remove a dependency, isolate it** — You have identified an unnecessary dependency but changing all callers is out of scope for the current task (legacy code, external constraints, large blast radius).
- **POODR-3.6 Isolate instance creation** — A constructor call buried inside a method that computes or does something else, especially inside a loop or a long method.
- **POODR-3.7 Isolate vulnerable external messages** — A `foo.bar()` call on an external object appearing in the middle of a long or math-heavy method; or the same external call appearing more than once in a class.
- **POODR-3.8 Prefer keyword arguments over positional arguments** — A call site passing two or more positional arguments, especially of the same or coercible types; a signature you expect to churn; any function whose arguments a reader cannot name from the call site alone.
- **POODR-3.9 Declare defaults explicitly, and send a message when a default needs computing** — Defaulting logic inside a constructor/function body (`x = x ?? …`, `if (!opts.foo) opts.foo = …`); magic values assigned by every caller; a "config object" whose fields are conditionally patched after construction.
- **POODR-3.10 Wrap external multiparameter construction in a factory you own** — More than one call site constructing a third-party/framework type; any construction of a type from a package you cannot edit; positional constructor arguments coming from a dependency's public API.
- **POODR-3.11 Choose the direction of every dependency deliberately** — Any new collaboration between two objects; any time you find yourself writing "A needs something from B" — ask whether B should instead be told what it needs by A, or vice versa.
- **POODR-3.12 Depend on things that change less often than you do** — For each outgoing dependency, compare change-likelihood of self vs. target. Concrete signals that a target changes *more* often than you: it is a recent, still-churning module; it is application-specific business logic; its git history shows frequent edits; it is a fast-moving framework.
- **POODR-3.13 Rank everything you depend on by likelihood of change, including code you did not write** — Introducing a dependency on a new library or framework; depending on a pre-1.0 or rapidly-versioning package; depending on another team's actively-developed internal module.
- **POODR-3.14 Depend on abstractions, not concretions** — A parameter or field typed as a concrete class when only a subset of its methods is used; construction details (argument lists, order) appearing in a consumer; a consumer that would break if handed a different-but-equivalent implementation.
- **POODR-3.15 Avoid dependent-laden classes** — Count inbound references. A module imported by a large fraction of the codebase; a "god" utility or shared types file; a class whose change requests are routinely deferred or worked around because "too much depends on it."
- **POODR-3.16 Treat a concrete class with many dependents as a Danger Zone alarm** — A class that is both (a) concrete/business-specific/frequently edited and (b) widely imported. Detectable mechanically: high inbound-reference count combined with high commit frequency.
- **POODR-3.17 Do not let message chains reach through intermediaries** — More than one dot / chained property access reaching behavior on a distant object.
- **POODR-3.18 Do not over-couple tests to code** — A refactoring with no behavior change that breaks tests; tests asserting on private methods, internal call sequences, or construction details.

## POODR Ch4 — Creating Flexible Interfaces  `notes/poodr-ch4.md`

- **POODR-4.1 Design in terms of messages, not classes** — You are about to create a new class, or you are asked "where should this code go?" Reframe as: what message does the caller want to send, and what would a good receiver of it look like? Also triggers when a design conversation is entirely about class names and their fields.
- **POODR-4.2 Give every class an explicit public interface and keep the rest private** — A class where every method is exported/public; a module whose `export` list is its whole file; a class with no visibility markers, naming convention, or documentation distinguishing stable from unstable methods.
- **POODR-4.3 Apply the five public-interface criteria** — Deciding the visibility of any method. Test each of the five criteria; failing any one means it is private. Detectable retroactively: a public method that has churned in signature repeatedly was never really public.
- **POODR-4.4 Apply the five private-interface criteria** — A helper method, a computation step, a formatting detail, an internal cache accessor — anything whose existence would change if you reimplemented the class.
- **POODR-4.5 Extend "depend on less changeable things" down to the method level** — Any call into another module that reaches a method not in its documented/exported surface; imports from a package's `dist/`, `lib/internal`, or `src/` deep paths; use of `@ts-ignore` or a cast to reach a non-public member.
- **POODR-4.6 Do not let domain objects drive the design** — A design (or a request) in which every class corresponds to a database table; behavior being added to an entity class because "it's about trips, so it goes on Trip"; a codebase with only model classes plus a controller.
- **POODR-4.7 Use sequence diagrams to form an intention before writing code or tests** — Starting a new feature or a new application; not knowing what the first test should assert; a design argument that cannot be settled in prose.
- **POODR-4.8 Segregate or omit tests of private methods** — A test file that exercises helpers alongside the public API with no visible distinction; tests that force a method to be exported solely so they can call it.
- **POODR-4.9 Create the interface even if it is imperfect** — Hesitating to commit to an API shape; leaving a module with no declared surface "until we know more."
- **POODR-4.10 Public methods should be about *what*, be explicitly marked, have durable names, and prefer keyword arguments** — Writing or reviewing any exported function. Detectable failures: a name containing an implementation detail or algorithm (`sortAndFilterByIndexMap`); a method whose name would have to change if the internals changed; positional argument lists on public functions.
- **POODR-4.11 Treat visibility keywords as communication, not enforcement** — Debating whether to use `private` vs `#private` vs `_underscore` vs a comment. The rule: pick one, apply it consistently, and stop worrying about whether it is enforceable.
- **POODR-4.12 Honor other classes' public/private distinctions** — Reaching into a dependency's internals — deep import paths, undocumented options, monkey-patching, `as any` casts to access non-exported members, relying on a library's internal file layout.
- **POODR-4.13 If you must depend on a private interface, isolate the dependency** — More than one call site reaching into a dependency's internals.
- **POODR-4.14 Ask for what you want; do not tell the receiver how to do it** — Highly mechanical: a caller invoking two or more methods on the *same* receiver in a fixed order; a comment or docstring describing a required call sequence; a receiver whose public methods are all verbs a caller must sequence; a change to the receiver that required editing every caller.
- **POODR-4.15 Minimize the context an object requires** — A test that needs many lines of setup, deep object graphs, or many mocks before it can call the method under test; a class that cannot be constructed without three other classes; a function whose parameters are all "the whole world."
- **POODR-4.16 Trust the receiver: "I know what I want and I trust you to do your part"** — An object that holds a reference typed to a specific collaborator role and knows what that collaborator does; an object that would need editing if the collaborator's procedure changed. Ask: could the receiver be swapped for a different kind of preparer with no change to the sender?
- **POODR-4.17 Exploit trust to extend without modifying** — A conditional dispatching on collaborator type; a method that must be edited every time a new kind of participant is added; a sequence of `if (x) doA(); if (y) doB();` over categories of collaborator.
- **POODR-4.18 Let a needed message reveal a missing object** — Highly mechanical: (a) a caller orchestrating two or more other objects to answer one question; (b) a method whose natural home is disputed between two classes; (c) business rules that sit at the intersection of several entities; (d) a class accumulating behavior that is "about" several other classes. Any of these means a service/policy/finder object is missing.
- **POODR-4.19 Create a public interface for a class that lacks one** — A caller invoking many methods on one third-party or legacy object; a library with a large undifferentiated surface; the situation of POODR-4.14's "before" picture where the receiver offers only fine-grained steps.
- **POODR-4.20 Obey the Law of Demeter: talk only to immediate neighbors** — Two or more dots in an expression where the intermediate values are of different types: `customer.bicycle.wheel.rotate()`, `order.customer.address.zip`.
- **POODR-4.21 Judge a chain against transparent, reasonable, usable, exemplary (TRUE)** — Any chain you are deciding whether to fix. Run the four questions.
- **POODR-4.22 Distinguish reaching for a distant attribute from reaching for distant behavior** — Mechanical test on a chain: is the terminal call a read of a stable value, or does it invoke behavior / feed a mutation? `a.b.c.d` read into a template is one case; `a.b.c.d = x` or `a.b.c.rotate()` is the other.
- **POODR-4.23 Evaluate chains by the types of the intermediates, not by counting dots** — A multi-dot expression where every intermediate is the same abstraction — collection pipelines, string builders, fluent/immutable APIs, promise chains. These are not train wrecks.
- **POODR-4.24 Use delegation to remove train wrecks, but know it can hide rather than fix coupling** — You are about to add a forwarding method purely to make a lint rule or a dot-count pass. Ask whether the caller's knowledge of the object graph actually decreased.
- **POODR-4.25 Listen to Demeter: a train wreck means a public interface is missing** — Any chain reaching distant behavior. Procedure: name what the sender wants in one phrase; that phrase is the message; put it on the immediate neighbor.

## POODR Ch5 — Reducing Costs with Duck Typing  `notes/poodr-ch5.md`

- **POODR-5.1 Define types by the messages an object answers, not by its class** — A parameter, field, or generic bound whose stated type is a concrete class; a sender that could accept any of several unrelated implementations but names one.
- **POODR-5.2 Every message you send is a dependency, even when no class name appears** — Any call on a parameter, injected collaborator, or field of an open/loose type. Ask: which messages does this code require, and are they the *right* messages for the role?
- **POODR-5.3 When a sender must ask "which kind are you?", the duck is missing** — `case`/`switch` over classes; `if x instanceof A ... else if x instanceof B`; a dispatch table keyed by class name or type tag whose values call *differently named* methods.
- **POODR-5.4 Derive the duck's message from what the sender wants, not from what receivers already do** — You are about to define an interface by listing the union of methods that current implementations happen to have.
- **POODR-5.5 Pass the collaborating context to the duck; let it take what it needs** — A polymorphic call site where the arguments differ per implementation — the branch has migrated from the method name into the parameter list.
- **POODR-5.6 Replace `kind_of?` / `is_a?` with a duck — they are `case`-on-class in disguise** — `instanceof`, `x.constructor === C`, `x instanceof C`, `typeof x === 'object' && 'someClassMarker' in x`, class-name string comparisons.
- **POODR-5.7 `responds_to?` is not an improvement — capability probing still encodes class** — `if (typeof x.foo === 'function')`, `'foo' in x`, `x.foo?.()` used to *select* behaviour, optional-method interfaces where the caller feature-detects each optional method.
- **POODR-5.8 Trust your collaborators** — A defensive check immediately before a polymorphic call; a `default:` branch that "handles" an unknown implementer by doing something else.
- **POODR-5.9 Judge duck creation by the stability of what you would otherwise depend on** — Before extracting a duck, ask: are the classes I'm checking core-language/framework primitives, or my own domain objects that change with requirements?
- **POODR-5.10 Document and test the duck's interface explicitly** — You just introduced a second implementation of the same message; there is no shared test, interface declaration, or comment naming the role.
- **POODR-5.11 Accept the abstraction cost knowingly** — A proposed interface with exactly one implementer and no concrete second case in sight — the abstraction cost is being paid with no extension benefit.
- **POODR-5.12 Polymorphic implementations must be genuinely substitutable** — Two implementations of the same role method with different return types, different nullability, or documented "only call this when…" preconditions.
- **POODR-5.13 Do not simulate static typing inside dynamic code** — Hand-written runtime class assertions on internal domain objects; a codebase that guards every polymorphic call site.
- **POODR-5.14 The compiler is not the safety net you think it is; design is** — An architectural argument that leans on "the types will catch it" to justify a class-coupled design.
- **POODR-5.15 Raise the standard of proof for ducks that require changing code you don't own** — The proposed duck's implementers include `Array`, `String`, `null`, or a third-party class.

## POODR Ch6 — Acquiring Behavior through Inheritance  `notes/poodr-ch6.md`

- **POODR-6.1 Use inheritance only for related types that share behaviour and differ along one dimension** — One class whose instances fall into named kinds that share most behaviour; a `style`/`type`/`kind` field; duplicated classes differing in a few methods.
- **POODR-6.2 Model inheritance as automatic message delegation, not as taxonomy** — A proposed hierarchy justified purely by real-world category language ("a Manager is an Employee") with no shared messages named.
- **POODR-6.3 Require a true generalization–specialization ("is-a") relationship** — A candidate subclass that would need to override an inherited method to do nothing, return null, or raise "not applicable"; a subclass for which some inherited accessor is meaningless.
- **POODR-6.4 Never subclass a concrete class that was not written to be inherited from** — `class B extends A` where `A` is instantiated directly anywhere in the codebase, or where `A`'s name is generic but its behaviour encodes one specific case.
- **POODR-6.5 Respect the single-inheritance constraint** — A design where a class would need to inherit from two hierarchies; a hierarchy being subdivided along a second, orthogonal dimension.
- **POODR-6.6 Do not use classical inheritance to share code among duck types** — A proposed abstract base class whose only content is the role's method, with implementers that are otherwise unrelated.
- **POODR-6.7 A category-holding attribute that selects behaviour means a missing subclass** — A field named `style`, `type`, `category`, `kind`, `mode`, `variant`, `flavor`; `if (this.type === …)` anywhere in a method; two constructor-argument groups that are mutually exclusive.
- **POODR-6.8 Callers checking a category attribute is the same defect one level out** — Grep for the category field's name outside its own class.
- **POODR-6.9 Prefer three concrete cases before committing to a hierarchy; two is workable, one is not** — A proposal to create an abstract base "for future flexibility" with one implementation; a hierarchy planned before the second real requirement exists.
- **POODR-6.10 Push everything down, then promote abstractions up — never demote concretions** — Any "extract base class" refactoring; a superclass containing a method that only some subclasses use.
- **POODR-6.11 Rename before you restructure** — A class whose name is broader than its contents; a new sibling type whose name reads as a specialization of an existing class name.
- **POODR-6.12 Convert hard-coded specifics into messages before promoting them** — A candidate-for-promotion method containing string/number literals, or referencing attributes that only some subclasses have.
- **POODR-6.13 Use the template method pattern to define the algorithm in the superclass** — Two subclasses with near-identical methods differing at a few points; a superclass method with a `switch` on subclass identity; a default value written as a literal inside shared code.
- **POODR-6.14 Implement every template method you send — including as an explicit raise** — A superclass sends `this.someHook()` with no declaration or implementation of `someHook`; an abstract member that exists only in a doc comment.
- **POODR-6.15 Prefer hook methods to requiring subclasses to send `super`** — `super.foo()` in a subclass; a documented requirement that subclasses "must call super"; a subclass overriding a method it does not actually want to replace.
- **POODR-6.16 Subclasses should own *what* they contribute, never *when* it happens** — A subclass whose methods contain sequencing, or that reads state the superclass sets, or that must be called in a particular order relative to the parent.
- **POODR-6.17 Judge a hierarchy by how easily a stranger can add a subclass** — Reviewing a hierarchy — try writing a new subclass from the superclass's public surface alone and see what you have to read to succeed.
- **POODR-6.18 Choose designs by the cost of being wrong, not just the cost of being right** — Any structural decision with two plausible options.
- **POODR-6.19 Enforce abstractness by convention where the language won't** — `new AbstractThing(...)` anywhere; an abstract class with a fully working constructor and no unimplemented template methods.

## POODR Ch7 — Sharing Role Behavior with Modules  `notes/poodr-ch7.md`

- **POODR-7.1 Distinguish is-a from behaves-like-a before choosing a mechanism** — Two or more classes with different superclasses (or no meaningful common ancestor) need the same method bodies; or a requested subclass would have to combine the qualities of two existing sibling subclasses (the recumbent-mountain-bike shape).
- **POODR-7.2 Treat a role as a real relationship with real dependencies** — You are about to introduce a shared method name across unrelated classes, or to add a class to an existing informal role.
- **POODR-7.3 Look for roles in pairs** — You just identified a role by its senders; ask what the receivers must implement.
- **POODR-7.4 Some roles are interface-only; add shared code only when the role needs behaviour** — Two players' implementations of the role method are genuinely different → interface only. Two players' implementations are copy-paste identical → extract behaviour.
- **POODR-7.5 Turn a class check into a message send** — A `switch`/`if` chain (or a lookup keyed on a class name, constructor name, `instanceof`, `typeof`, or a discriminant field) whose branches all assign to *one variable* or all send *one message*. The variable's name is the message's name.
- **POODR-7.6 Let objects speak for themselves — no utility third parties** — A call of the form `Helper.predicateAbout(thing, ...)` / `utils.doXTo(thing)`; a caller importing a service solely to ask a question about a domain object it already holds.
- **POODR-7.7 Write the concrete version first, then extract the abstraction** — You know a role exists but cannot yet see the right shared shape.
- **POODR-7.8 Move the shared dependency into the module, not into each player** — After extracting a role, a collaborator reference (or its default construction) is repeated in every player.
- **POODR-7.9 A module must implement every message it sends** — A mixin/base calls `this.someHook()` with no declaration or default in the mixin itself.
- **POODR-7.10 Know the full response set a mixin creates** — A class already mixes in one or more modules and you are adding another; or a name defined in a module also exists on the class or a superclass.
- **POODR-7.11 Recognize antipattern: a `type`/`category` variable steering self-sends** — A field/param named `type`, `kind`, `category`, `style`, `mode`, `variant` consulted inside the same class to branch behaviour; a constructor storing such a string and several methods switching on it.
- **POODR-7.12 Recognize antipattern: a sender checking the receiver's class** — `instanceof` / `.constructor.name` / `typeof x === ...` / a class-keyed map in the *caller*, followed by different method calls per branch.
- **POODR-7.13 Insist on the abstraction** — **A subclass/includer overrides a method to raise "does not implement" / return a null value / throw `NotSupported`.** Also: a base method whose body begins by asking which subclass it is running in; a module method that only makes sense for half its includers.
- **POODR-7.14 Honour the contract (Liskov Substitution Principle)** — An override that narrows accepted arguments, widens/loosens the return type, throws where the parent returns, or changes the meaning of a return value; any caller code that special-cases one implementation of an interface.
- **POODR-7.15 Use the template method pattern to separate abstract from concrete** — Two implementations differ only in a value or a small step inside an otherwise identical procedure.
- **POODR-7.16 Preemptively decouple: use hook messages instead of requiring `super`** — A base-class comment or convention saying "subclasses must call super first"; a constructor or method whose correctness depends on the inheritor's call order.
- **POODR-7.17 Create shallow, narrow hierarchies** — A proposed third level in a hierarchy; a hook that a middle class must override and `super` through; class names of the form `AbstractBaseXImpl` stacked several deep.
- **POODR-7.18 Modules obey the same discipline as superclasses** — Writing or reviewing any mixin, trait, or shared base-behaviour helper.
- **POODR-7.19 Treat inheritance and mixins as optional, cost-bearing choices** — A design discussion that starts from "which base class should this extend?" rather than "what does this object need to do?".

## POODR Ch8 — Combining Objects with Composition  `notes/poodr-ch8.md`

- **POODR-8.1 Default to composition; make inheritance justify itself** — Any design decision framed as "should this extend X?"; any proposal to add a subclass; any shared-behaviour need where a collaborator object would also work.
- **POODR-8.2 Model has-a as composition and give the whole a real collaborator object** — A class whose fields and methods are mostly about a set of subordinate things; a superclass that turned out to contain almost nothing about its own subject (§8.1.2's revelation: "how little Bicycle-specific code there was to begin with").
- **POODR-8.3 Tighten the constructor once a class stops being abstract** — A refactor that removes subclasses; a constructor still taking `**opts`/`Partial<>` after the variation moved elsewhere.
- **POODR-8.4 Refactor in stages; a mechanical move can be worth it for what it reveals** — You can see the destination but not a safe single step to it.
- **POODR-8.5 Give the collection and its members distinct, precise names** — Introducing a member class alongside an existing collection class, or vice versa.
- **POODR-8.6 The parts of a composed object are roles, not classes** — Code or types that require a specific concrete class for a part; a factory that hard-codes the member class with no override point.
- **POODR-8.7 Don't half-impersonate a built-in collection** — `class X extends Array`; a wrapper growing one forwarded collection method at a time; a caller doing `wrapper.length` and getting `undefined`.
- **POODR-8.8 Introduce a factory when knowledge of how to assemble valid objects is leaking** — Construction of the same cluster of collaborators repeated in more than one place; call sites that must know both *which* parts and *which order/shape*; test setup duplicating production assembly.
- **POODR-8.9 The factory owns the config's structure — and therefore must be the only maker** — A second construction path for an object whose factory exists; a default value duplicated in both the factory and the member class.
- **POODR-8.10 Let the factory absorb behaviour until the member class can vanish** — A class with only a constructor and readers, whose one policy has moved elsewhere.
- **POODR-8.11 Score inheritance's benefits against Chapter 2's four goals — and remember they are two-sided coins** — Any argument for inheritance that cites its benefits — demand the correctness premise, and ask "what will happen when I'm wrong?"
- **POODR-8.12 Weigh the consequences of being wrong, not just the odds** — A hierarchy proposal in a volatile domain; a domain you do not know intimately; code destined for a wide audience.
- **POODR-8.13 Use inheritance for is-a relationships — small, static, obvious specialization** — Several variants differing "slightly in cost and behavior"; a domain noun that is clearly the leaf category.
- **POODR-8.14 Use duck types for behaves-like-a relationships** — Cross-cutting capability names — schedulable, preparable, printable, persistable; the same secondary capability appearing on classes with nothing else in common.
- **POODR-8.15 Use composition for has-a relationships — and follow part-count as the signal** — A class accumulating heterogeneous collaborators; a hierarchy whose leaves differ by *which things they contain* rather than by *what they are*.
- **POODR-8.16 Accept composition's costs deliberately: explicit delegation, and an opaque whole** — The same forwarding methods appearing in several composed objects; onboarding complaints that no single file explains what the system does; a set of *nearly identical* parts — that is inheritance's problem, not composition's.
- **POODR-8.17 Claim composition's benefits by keeping parts small and interface-addressed** — A composed object reaching past the role interface into a part's concrete type.
- **POODR-8.18 Distinguish delegation, composition, and aggregation — but don't over-invest** — A design conversation stalling on lifecycle ownership; deciding whether deleting the whole should delete the part.
- **POODR-8.19 Reclaim the word "factory"** — A reviewer objecting to a factory on the grounds of "enterprise" style.
- **POODR-8.20 Treat these techniques as tools; refactor mercilessly and stay detached** — Sunk-cost arguments defending an existing arrangement; reluctance to convert a hierarchy that has stopped fitting.

## POODR Ch9 — Designing Cost-Effective Tests  `notes/poodr-ch9.md`

- **POODR-9.1 Judge tests by cost, not by ideology** — Someone proposes a coverage threshold, a "test everything" mandate, or (opposite) abandoning tests because "they slow us down." Also: a suite that exists but nobody runs.
- **POODR-9.2 Write fewer tests: everything once, in the proper place** — The same assertion (or a near-identical one on a returned value) appears in the tests of two different modules. A test of A asserts on the result of a call into B.
- **POODR-9.3 Test the object as a black box; couple only to the public interface** — A test reads a private field, calls a non-exported function, spies on an internal helper, asserts on the shape of an intermediate value, or must be rewritten every time the implementation is refactored.
- **POODR-9.4 Classify every message before deciding whether to test it** — Any "should I test this?" question. Any test-plan or test-review task.
- **POODR-9.5 Assert state only for messages in your own public interface** — A test of A asserts a value that was actually computed by B. A test file for a caller contains assertions describing a collaborator's behavior.
- **POODR-9.6 Delete incoming messages that have no dependents; do not test them** — An exported function with no call sites; a public method only referenced by its own test; a "we might need this later" API.
- **POODR-9.7 Isolate the object under test; hidden instantiation is a design failure** — A unit test transitively boots a database, HTTP client, config loader, clock, or a graph of unrelated objects. A test fails with an error thrown inside a class you weren't testing. Setup is painful or requires large context.
- **POODR-9.8 Think of injected collaborators as role players, not as classes** — Reviewing a constructor parameter or a test's setup; deciding what to pass in.
- **POODR-9.9 Inject the real collaborator when the role has one cheap player** — One implementation exists, construction is fast and side-effect-free, and no BDD-style not-yet-written collaborator is involved.
- **POODR-9.10 Ignore messages sent to self; do not test private methods** — A test imports a non-exported symbol, uses `// @ts-expect-error` or a cast to reach a `private` member, or a test name mentions a helper the outside world can't call.
- **POODR-9.11 Many private methods is a responsibility smell — extract, but don't expect magic** — A class where private methods vastly outnumber public ones; a "helpers" region growing inside a class.
- **POODR-9.12 The licensed exception: test a private method that is deliberately, temporarily ugly** — A private method that is admittedly a hack, changes constantly, is the site of repeated bugs, and whose failures currently surface as confusing public-test errors.
- **POODR-9.13 Never test outgoing query messages** — `expect(mockDep.getX).toHaveBeenCalled()` where `getX` is a pure read and the test already asserts the caller's return value. Over-mocking generally.
- **POODR-9.14 Prove that outgoing command messages get sent — with a mock, and nothing more** — The object notifies an observer, persists something, publishes an event, writes a file, enqueues a job.
- **POODR-9.15 A mock is not a stub, and the distinction is prescriptive** — A single test-double object that both returns canned values *and* carries call assertions on unrelated methods; a test file where every collaborator method is asserted-called.
- **POODR-9.16 Write one shareable role test and run it against every player** — Two or more classes implement the same conceptual interface without a shared declaration; a `switch`/`case` on class or type (which is the antipattern the role refactoring replaces); a new class being added to an existing polymorphic collection.
- **POODR-9.17 Test the double against the same role test as the real players** — Any hand-written fake, stub object, or `vi.fn()`-based fake standing in for an interface with more than one implementation; a green suite alongside a broken app; a mock/stub whose method names haven't changed in a long time while the real collaborator's have.
- **POODR-9.18 Test both sides of a role: receivers implement it, senders send it** — A role test module exists but no test exercises the code that consumes the role.
- **POODR-9.19 Roles need explicit tests because roles are virtual** — Any duck type in a language without compile-time interface checking.
- **POODR-9.20 Prove Liskov with a shared hierarchy-interface test** — Any class hierarchy or abstract base; a new subclass being added; a suspicion that one subclass throws where others return.
- **POODR-9.21 Write a second shared test for subclass responsibilities** — A template-method superclass with hooks; a new subclass; onboarding a developer onto a hierarchy.
- **POODR-9.22 Test superclass enforcement in the superclass's test** — An abstract base method that throws "must implement".
- **POODR-9.23 Make an abstract superclass testable with a stand-in subclass** — Testing behavior in an abstract class, base class, or mixin that only makes sense once a subclass fills in hooks; a test that must awkwardly hand-construct an abstract instance with nonsense arguments.
- **POODR-9.24 Hold the stand-in subclass to the subclass-responsibility test** — Any test-only subclass or fake implementation of an abstract base.
- **POODR-9.25 Test only the subclass's specializations; keep superclass knowledge out** — A subclass test that calls a method defined only on the base class; a subclass test that re-asserts the base class's aggregation logic.
- **POODR-9.26 Write tests first — but calibrate to skill, and never as a substitute for design** — Starting new work; deciding whether to spike; reviewing a codebase whose every refactoring breaks all the tests (a sign of test-first without design).
- **POODR-9.27 Depend on interfaces so you can defer design decisions** — A "pending" decision point: one known concrete case, more expected soon, no clear abstraction yet.
- **POODR-9.28 Read test pain as a design diagnosis** — Any of the three observables above during test writing or review.
- **POODR-9.29 Write tests for a reader with amnesia** — Naming a test; deciding whether the test's story is legible without the implementation open beside it.
- **POODR-9.30 Stay in the testing mainstream** — Framework selection or migration proposals.
- **POODR-9.31 TDD and BDD are a continuum, not a choice of sides** — A "should we do BDD or TDD" debate; deciding where to start a new feature's tests.

## 99B Ch1 — Rediscovering Simplicity  `notes/99b-ch1.md`

- **99B-1.1 Treat every abstraction as a purchase, not a gift** — Any refactor PR/diff that adds a layer: a new interface, a strategy object, a factory, a callback/lambda indirection, a `Base` class, a config-driven dispatch, a new module boundary.
- **99B-1.2 Resist abstractions until they insist** — A request phrased as "make this extensible", "we'll probably need X later", "let's make this pluggable"; or your own impulse to generalize after seeing exactly one or two examples.
- **99B-1.3 Aim for the middle of the concrete/abstract continuum** — A file that is a single 300-line function full of `if`s (too concrete), OR a directory of files each exporting one 3-line function that only one caller uses (too abstract).
- **99B-1.4 Keep conditional style consistent within a body of code** — A single expression/statement mixing `x ? a : b`, a postfix conditional, and a nested ternary; or a module where sibling functions use unlike conditional idioms for the same kind of decision.
- **99B-1.5 Never nest a ternary inside a ternary** — `a ? b : c ? d : e` in any form; regex-ish scan for two `?` and two `:` at one nesting level.
- **99B-1.6 Treat duplicated logic (not just duplicated data) as a signal of an unnamed concept** — Two or more copies of the same predicate/branch, where at least one operand differs (`n` vs `n-1`, `id` vs `parentId`, `now` vs `now-1`); interpolated conditionals inside template literals.
- **99B-1.7 Push embedded logic out of strings and into named messages** — Template literals containing `?:`, `&&`, comparisons, or arithmetic beyond trivial indexing.
- **99B-1.8 Say "send a message", not "call a method"** — Code where a caller's correctness depends on knowing *how* the callee works (reaching into internals, replicating callee logic, asserting on callee-shaped intermediates).
- **99B-1.9 Names are the foundation of clarity; pay for them now** — Any new exported symbol; any name you chose because you couldn't think of a better one; single-letter or `data`/`info`/`handle`/`process`/`manager` names on domain concepts.
- **99B-1.10 Name after meaning, never after current implementation** — A function whose name equals its return value or its literal; names encoding a technology, format, vendor, or algorithm (`getUserFromMySQL`, `csvRow`, `stripeCustomer`, `quickSortItems`, `jsonPayload`) where the domain concept is stable but the mechanism isn't.
- **99B-1.11 DRY only when it lowers total cost** — A proposed extraction whose only justification is "this appears twice"; helper functions with exactly one call site; extractions that make a reader jump more than one hop to learn what a line does.
- **99B-1.12 Reject cleverness for its own sake** — Code you'd describe as "neat", "slick", or "a trick"; code that needs a paragraph of prose to explain its control flow; indirection chains where each hop adds no decision.
- **99B-1.13 Do not name/DRY things that only look alike** — Extraction triggered by textual similarity; a class of tiny single-use accessors that return literals; a refactor where you renamed rather than re-conceived.
- **99B-1.14 Small methods are not automatically good design** — A module where every function is under five lines but no function explains the feature; high fan-out of internal calls; reviewers saying "I read all of it and still don't know what it does."
- **99B-1.15 Prefer code whose shape answers the domain questions** — Reviewing an unfamiliar module: if you cannot enumerate the cases it handles and how they differ without simulating execution, the structure is wrong.
- **99B-1.16 Choose Shameless Green when nothing yet forces a change** — Greenfield feature; a problem you don't yet fully understand; a spike; any moment when you feel embarrassed that the code is "too simple".
- **99B-1.17 Judge with facts, not only opinion** — Two candidate implementations and a disagreement about which is better; a code review stalled on taste.
- **99B-1.18 Know what each metric can and cannot tell you** — Someone citing a single number as proof; a shortest-diff argument; a "we hit our coverage target" claim (cyclomatic complexity gives a floor on test count, not a ceiling on quality).
- **99B-1.19 Prefer low complexity per line over few lines** — An argument that a diff is better because it is shorter.
- **99B-1.20 Compare like for like when measuring** — Benchmarking or metric comparison across variants that share boilerplate.
- **99B-1.21 Complexity must pay its own way** — Indirection whose purpose you cannot state in one sentence; a wrapper object that only forwards; a callback that ignores its own argument (three of the four lambdas never use the `verse` argument they accept).
- **99B-1.22 Unexplained indirection raises the cost of every future change** — Any hook/extension point with a single implementation; abstract base classes with one subclass; event buses used for one synchronous caller.

## 99B Ch2 — Test Driving Shameless Green  `notes/99b-ch2.md`

- **99B-2.1 Follow Red / Green / Refactor, and read each step this way** — Starting any new behaviour.
- **99B-2.2 Get to green quickly; prioritise green over polish** — You are mid-cycle and tempted to redesign before the bar is green.
- **99B-2.3 Don't agonise over the first test** — Stalling before the first test; "big fuzzy amorphous blob" feeling.
- **99B-2.4 Start with the piece you understand best** — Choosing among candidate first tests (whole song / a range / one verse).
- **99B-2.5 Sketch the public API before the first test** — Any new module/class; any test that names a symbol that does not yet exist.
- **99B-2.6 Structure every test as Setup / Do / Verify** — Writing or reviewing any test.
- **99B-2.7 Write only enough code to change the error message** — Any red bar. Read the failure message and ask what the smallest change is that produces a *different* message.
- **99B-2.8 Wear two hats, and don't let them see each other** — The urge to write code the current tests don't demand ("I know it'll need this").
- **99B-2.9 Pick the next test to be the simplest, most useful thing that proves the current code wrong** — Green bar, deciding what to write next.
- **99B-2.10 As tests get more specific, code should get more generic** — A failing test whose expected value differs from an existing case only in the value of a parameter already present.
- **99B-2.11 Separate what changes from what stays the same before deciding** — An `if`/`switch` whose arms are near-duplicates differing in a few tokens.
- **99B-2.12 Tolerate duplication rather than anticipate the wrong abstraction** — A refactor motivated by discomfort at repetition, with fewer than a handful of independent examples.
- **99B-2.13 Before removing duplication, ask the three questions** — Any proposed DRY-ing, extraction, or generalisation.
- **99B-2.14 Abstract freely when you have many unambiguous examples** — Deciding whether an extraction is premature: count your independent, whole examples of the concept.
- **99B-2.15 Brevity that hides misunderstanding is worse than duplication** — A shorter diff whose conciseness comes from an inline conditional inside a string, an expression, or an argument.
- **99B-2.16 Watch for a "sudden" concept — it's probably a red herring** — A helper invented mid-refactor whose name you had to grope for; a utility that handles exactly one call site's edge case; the phrase "I guess you could call this…".
- **99B-2.17 Duplication is useful only when it supplies a new, independent example** — A copy-paste whose source is code you wrote for the same concept in this same codebase.
- **99B-2.18 Expose responsibilities; don't usurp them** — A function that recomputes, re-formats, or re-hardcodes something a collaborator already produces; a caller with a copy of the callee's data or logic.
- **99B-2.19 Complete the horizontal path before taking vertical digressions** — Mid-feature urge to refactor when two or three cases remain unwritten.
- **99B-2.20 Use Beck's Green Bar Patterns deliberately** — You are about to write more code than the current tests require.
- **99B-2.21 Triangulate in code as well as in tests** — You suspect an abstraction but can't name it — write another whole concrete case instead of guessing.
- **99B-2.22 Prefer `switch`/`case` over `if`/`else if` when every arm tests equality against a literal** — An `if`/`else if` chain where every test is `x === <literal>`.
- **99B-2.23 Make explicit API decisions before testing a multi-argument method** — Any new function taking two or more same-typed parameters (two numbers, two strings, two dates) — the order is not self-documenting.
- **99B-2.24 Test the smallest meaningful instance, then the other end of the range** — Testing any range/collection-producing function.
- **99B-2.25 Keep a method that reveals intention even if a general one can produce the same output** — A review comment proposing to delete a one-line delegating method as redundant; a public API that forces callers to supply constants the module already knows.
- **99B-2.26 Separate intention from implementation in your API** — A public API in which every call site must assemble the same argument combination.
- **99B-2.27 Test what the code does, never how it does it** — A test that references a private method, an internal constant, an intermediate data structure, or another method of the same object under test.
- **99B-2.28 Never assert one method's output equals another method's output (the echo-chamber)** — An assertion whose expected side is a call into the system under test; `assert(a.foo(), a.bar())`; snapshot-ish comparisons between two production code paths.
- **99B-2.29 Don't fix an echo-chamber test by echoing code one level deeper** — A test fix that moves the duplicated logic rather than removing it.
- **99B-2.30 Assert against hard-coded expected values** — A test whose `expected` value is computed by a loop, a `map`, a template function, a factory, or a call into production code.
- **99B-2.31 Tests are for concretions; abstractions belong in code** — A helper in a test file that constructs expected values; parameterised tests whose parameters encode the production algorithm; a shared `buildExpected()` used by multiple assertions.
- **99B-2.32 Close test gaps before you walk away** — A method added without a driving test; ranges covered only at the endpoints; ordering never asserted.
- **99B-2.33 Commit to small steps or forfeit TDD's benefit** — Any claim that a suite "has tests" as a proxy for safety.

## 99B Ch3 — Unearthing Concepts  `notes/99b-ch3.md`

- **99B-3.1 Let a requirement, not taste, authorize a refactoring** — A request to "clean up," "make this nicer," or "this feels ugly" with no pending requirement. Conversely: any new feature request landing on code that must be edited to accept it.
- **99B-3.2 Implement only the requirement given** — You are about to write a branch, parameter, or configuration option that no stated requirement demands. You catch yourself saying "they'll probably also want…".
- **99B-3.3 Conditionals breed — treat branch growth as an emergency** — Diff shows `case`/`switch`/`if-else` branch count increasing as part of a feature. One new fact about the domain forces edits to two or more branches.
- **99B-3.4 Make the change easy, then make the easy change** — A commit or working tree that both moves existing code and introduces new behaviour. A requirement that cannot be met without editing an existing conditional, class, or method body.
- **99B-3.5 Use the Open/Closed flowchart to decide where to start** — Any new requirement. Especially: "I know this needs restructuring but I can't see the target design."
- **99B-3.6 Isolate and correct flaws one at a time** — You have been editing for a long stretch without a green test run. You are holding more than one intended improvement in your head at once.
- **99B-3.7 When smells aren't obvious, enumerate what you dislike** — "This code is bad but I can't articulate why."
- **99B-3.8 Attack the most straightforward smell first** — Two or more smells identified in the same unit of code; you are choosing an order.
- **99B-3.9 You need no proven link between the smell removal and openness** — "I don't see how deduplicating this helps with the actual feature." That objection is anticipated and overruled.
- **99B-3.10 Refactoring must not change behaviour, and tests prove it** — Any restructuring work. Any test run that goes red during restructuring.
- **99B-3.11 Never change tests during a refactoring** — A test fails during a pure rearrangement and inspection shows the observable output is unchanged. A test asserts on internal calls, private methods, or intermediate structure.
- **99B-3.12 Follow the Flocking Rules to unearth abstractions** — Two or more branches, methods, subclasses, or objects that are variants of one another and contain duplicated or near-duplicated code.
- **99B-3.13 Rule 3, elaborated: split every change into four sub-steps** — About to introduce a new method or function and immediately wire it up everywhere.
- **99B-3.14 One line at a time, tests after every change, undo on red** — Any refactoring. Red tests mid-refactor.
- **99B-3.15 Focus on difference, not sameness** — You are staring at duplicated blocks trying to decide what to extract.
- **99B-3.16 Stay horizontal; finish the current path** — A refactoring in progress with an unfinished pair, and an urge to improve an unrelated branch/method/name.
- **99B-3.17 Solve the easy difference first** — A cluster of differences where one is conceptually novel and the rest are mechanical substitutions.
- **99B-3.18 Substituting a variable for a literal is an increase in abstraction** — A branch that hard-codes the value that selected it.
- **99B-3.19 Name a concept one level of abstraction above its instances** — You are naming an extracted method. Candidate name is a synonym of one of the concrete values, or is a generic word like `Unit`, `Data`, `Info`, `Manager`, `Helper`.
- **99B-3.20 Use gradual cutover; a defaulted argument is the shim** — A refactoring requires changing a signature and a call site simultaneously; an arity error appears in either direction.
- **99B-3.21 Make the temporary default usefully wrong** — Introducing an optional parameter as part of a refactoring.
- **99B-3.22 Prefer changing the receiver over changing the sender when the receiver ignores the argument** — A gradual-cutover refactoring where you must choose the next single change.
- **99B-3.23 Adding an unexecuted branch is Open/Closed in miniature** — You need a function to serve two callers with different needs and are tempted to switch both at once.

## 99B Ch4 — Practicing Horizontal Refactoring  `notes/99b-ch4.md`

- **99B-4.1 Travel from difference toward sameness** — Any conditional whose branches are variants of one shared idea; any set of sibling classes/functions with parallel bodies.
- **99B-4.2 Choose the next pair by closeness, not by order** — Three or more branches remaining after a first pass.
- **99B-4.3 Replace concrete values with a common variable to raise abstraction** — A branch that hard-codes the value that dispatched to it (`case 1:` whose body contains a literal `1`).
- **99B-4.4 An existing abstraction is not a difference** — Comparing two variants and one of the differing spans contains a word/value your extracted methods already produce.
- **99B-4.5 A difference between a string and an expression is still one concept** — You hesitate because the two sides "aren't the same kind of thing."
- **99B-4.6 Names may be neither too general nor too specific** — A candidate name that is either a universal noun or a concatenation/enumeration of the concrete values.
- **99B-4.7 When the perfect name won't come, use one of three strategies — but keep moving** — More than a few minutes spent on a name with no convergence.
- **99B-4.8 Derive the name from the responsibility, not from the data or the implementation** — Naming any extracted method. Also: a name that only makes sense at one of its call sites.
- **99B-4.9 Stay horizontal; don't design ahead — but common sense is allowed** — You are speculating about how a later branch will work in order to decide the current step.
- **99B-4.10 The temporary default must route execution to the branch you have implemented** — Introducing a defaulted parameter during an extraction. Test output contains the sentinel value.
- **99B-4.11 Prefer implementing the else branch first** — Starting an extraction.
- **99B-4.12 Seek stable landing points; cross unstable states quickly** — End of a work session; a handoff; an interruption; the urge to commit. Ask: is every temporary default removed? Is every sibling abstraction the same shape? Are all branches consistent?
- **99B-4.13 Consistency among sibling abstractions is a design asset, not a coincidence** — Reviewing a set of methods extracted from one conditional.
- **99B-4.14 Liskov: return objects that are what they promise to be** — A call site that converts, coerces, `typeof`-checks, narrows, null-checks, or branches on what a function returned. A function whose return type is a union of unrelated shapes. In TypeScript: a declared return type of `string | number`, `T | null`, or `T | undefined` that every caller must narrow.
- **99B-4.15 Fix a Liskov violation in the receiver, not the sender** — You just added a conversion or guard at a call site to make a returned value usable.
- **99B-4.16 Split knowledge that varies independently across call sites** — A candidate abstraction almost fits a second call site but for a presentation-level detail (case, padding, punctuation, formatting).
- **99B-4.17 Take bigger steps once the pattern is proven — and undo the moment it fails** — You can state, before making it, exactly what the extracted method will look like and which lines will change.
- **99B-4.18 Passing tests do not prove an abstraction is correct** — An extracted method acquiring an extra branch; a branch testing a value outside the domain's valid range; one method's shape diverging from its siblings.
- **99B-4.19 When confused, nibble: make things more alike even if not yet identical** — A difference you cannot name; a pair where the next step is not obvious.
- **99B-4.20 Interrogate a stuck difference with responsibility questions** — You are about to add a special case to an existing abstraction.
- **99B-4.21 Give each concept a single responsibility, even when conflating them would pass** — A method whose conditional tests values from two different domains, or whose name requires "and" to describe.
- **99B-4.22 Prefer an existing, well-understood name — and redefine it explicitly if you must** — Naming a concept for which a conventional term exists; a language keyword collision.
- **99B-4.23 Depend on the abstraction in every place it applies** — An inline expression duplicating what a named method computes; grep for the old expression after every extraction.
- **99B-4.24 Distrust code that is right by accident** — An argument whose value is outside the domain's valid range; a correct result you can only justify by tracing which branch happens to be taken.
- **99B-4.25 Prove the common template before deleting the conditional** — All branches of a conditional are character-for-character identical.
- **99B-4.26 Metrics may worsen while the design improves** — A reviewer or linter objecting to added lines/branches after a Flocking-Rules refactoring.
- **99B-4.27 The rules converge — different people get the same code** — A design disagreement about how to decompose a conditional.

## 99B Ch5 — Separating Responsibilities  `notes/99b-ch5.md`

- **99B-5.1 Run the nine-question class-splitting checklist before deciding to extract** — A class with more than ~4 methods where several take an identically named parameter; any request to "split this class" / "is this class doing too much?"; any class you are about to add a branch to.
- **99B-5.2 Remove non-essential variation before judging shape** — Two or more methods that return one of two values based on one test, written in different syntactic forms.
- **99B-5.3 Distinguish concepts, not names, when spotting "the same argument"** — A parameter name reused across many methods; a method that is invoked twice in one expression with two different values (`container(number)` and `container(successor(number))`) — that proves two concepts.
- **99B-5.4 Prefer equality tests in conditionals** — A conditional using a relational operator where an equality test would be equally correct.
- **99B-5.5 Insist upon messages: a method that examines its argument and supplies behavior for it is missing an object** — The shape `f(x) { if (x === LITERAL) {...} else {...} }` — a conditional on a *parameter's value* whose branches return values or strings.
- **99B-5.6 Cure Primitive Obsession by extracting a class** — The nine-question votes cluster; a primitive parameter threaded through many methods; conditionals keyed to specific literal values of that primitive.
- **99B-5.7 Model ideas, not just things** — Logic about a relationship or an interaction sitting inside one of the participants; a class name that is a physical noun accumulating verbs about other objects.
- **99B-5.8 Name methods for meaning, classes for what they are** — Choosing between a concrete and a generalized class name during Extract Class.
- **99B-5.9 Copy, wire up fully, then edit — never edit copied code mid-extraction** — The urge to clean up an obviously redundant signature (e.g. `new BottleNumber(n).quantity(n)`) while extraction is still in progress.
- **99B-5.10 Advance in four steps: parse, execute, use the result, delete the old** — Any substitution of a new implementation for an existing one.
- **99B-5.11 Remove a parameter in three one-line steps** — An extracted object whose methods still accept the value the object already holds; more generally, any parameter you want to drop from a method with multiple senders.
- **99B-5.12 A failing recipe means you misunderstand the code, not that the recipe is wrong** — A red test immediately after a mechanical refactoring step, especially `ArgumentError`/arity or "not a function" errors.
- **99B-5.13 Search for senders inside the new class too** — Step 2 of the parameter-removal recipe on any method that other extracted methods call.
- **99B-5.14 Prefer immutable objects; replace rather than mutate** — An instance field that is reassigned after construction; a "reset"/"update" method that exists only to avoid allocating.
- **99B-5.15 Assume fast enough; write the simplest code and measure afterwards** — Any argument of the form "but that allocates too much / that would be slow" offered *without* profile data; a cache introduced during design rather than after measurement.
- **99B-5.16 Price a cache at cache-plus-invalidation, and note that caching and mutation are entangled** — A field or variable holding the result of a message whose receiver can change; any memoization added alongside mutable state.
- **99B-5.17 A local, automatically-invalidating cache is a justified exception** — A method that constructs the same value-object several times in one expression.
- **99B-5.18 Forwarding methods are scaffolding; delete them once callers talk to the object directly** — A method whose entire body is `return new X(a).m()` or `return this.x.m()`, with no remaining callers after the caller was rewired.
- **99B-5.19 A method named `successor` (or any transformer) must return its own type** — `x.successor()` / `.next()` / `.plus()` / `.withX()` returning a raw number, string, or plain object where the receiver's type was expected; a caller that immediately wraps the result (`BottleNumber.for(bn.successor)`).
- **99B-5.20 Finish horizontal refactorings before chasing vertical tangents** — "While I'm in here…" during a refactoring that is not yet green-and-complete.

## 99B Ch6 — Achieving Openness  `notes/99b-ch6.md`

- **99B-6.1 Name a pairing that always travels together** — The same two-or-three expressions appearing adjacent in three or more places (`bn.quantity` + `bn.container`, three times in one template).
- **99B-6.2 Do not couple a general-purpose method to one caller's needs** — A `toString`/`valueOf`/`format` implementation whose shape is dictated by one template.
- **99B-6.3 Read a blank line inside a method as evidence of multiple responsibilities** — A blank line separating setup/construction from the body of a method.
- **99B-6.4 Treat pervasive same-shaped conditionals as Switch Statement, and cure by dispersing branches into objects** — Several methods on one class, each a conditional testing the same field for equality against a small set of literals.
- **99B-6.5 When intuition is absent, run the competing recipes as experiments** — More than one plausible refactoring for a recognized smell, with no clear reason to prefer one.
- **99B-6.6 Fixation on specific values of a primitive is still an obsession — extract a class per value** — Line up the conditionals of a class side by side; the literals they test are the list of classes you need. (Equality tests — 99B-5.4 — are what make this list visible.)
- **99B-6.7 Inheritance is not banned; use it where the recipe calls for it** — Conditionals with a clear general case plus a few narrow specializations of it.
- **99B-6.8 Copy, do not cut, when pushing a branch into a subclass** — Any step of P1 below.
- **99B-6.9 When several classes play one role, exactly one place chooses among them — the factory** — A second class starts playing an existing role; a `new ConcreteThing(...)` appearing outside the factory; any `x === value ? ClassA : ClassB` at a call site.
- **99B-6.10 Introduce the factory as a seam first, then extend it** — You are about to need a second class for a role, and construction is currently inline at several call sites.
- **99B-6.11 In a selecting conditional, isolate only what varies** — Two or more branches whose bodies are textually near-identical apart from one token.
- **99B-6.12 Prefer `case`/dispatch over chained `if` once there are three or more values** — A third literal value entering the factory.
- **99B-6.13 Depend on the message, not the class of the receiver** — Any `instanceof` / `typeof` / `.constructor.name` check before deciding what to send; a conditional listing every concrete class you are willing to collaborate with.
- **99B-6.14 A polymorphic transformer must return its own type — fix the Liskov violation rather than living with it** — A caller of the form `Factory.for(x.successor)` — wrapping a transformer's result is the tell.
- **99B-6.15 Put the factory where the objects that need it can reach it** — An implementor of a role needs to produce another role-player, but the factory lives on a collaborator.
- **99B-6.16 Name a factory generically, without the type it produces** — A method name that repeats its owning class's name; a family of parallel methods differing only by an embedded type name.
- **99B-6.17 During a type transition, let the factory temporarily tolerate both types** — "Every remaining change breaks the tests" — the signal that you need a temporary tolerance point, not a bigger commit.
- **99B-6.18 Run old and new side by side when you are unsure** — A "wishful thinking" line you have been carrying as a comment, now ready to try.
- **99B-6.19 Inline a temp used only once** — A local assigned once and read once.
- **99B-6.20 Once the code is open, switch back from refactoring mode to TDD** — The open/closed check finally answers "yes".
- **99B-6.21 Read the failure diff as a list of concepts** — A test failure with more than one difference.
- **99B-6.22 An unchanged error message after a change means the new code is not being used** — Identical diff before and after adding a subclass or implementation.
- **99B-6.23 Override the domain concepts, not the presentation** — A subclass that overrides a formatting/serialization method while inheriting the domain accessors it contradicts; "shorter, so better" reasoning.
- **99B-6.24 Judge a proposed subclass by whether the domain justifies it** — Any "should this be a new subclass?" question; a proposed subclass whose only override is a formatter.

## 99B Ch7 — Manufacturing Intelligence  `notes/99b-ch7.md`

- **99B-7.1 Keep variant names and selection logic out of message senders** — A call site that names two or more sibling classes; a `switch` on a type tag inside a consumer; a consumer importing a concrete implementation module rather than an interface.
- **99B-7.2 Put the class-selecting conditional in a factory** — A conditional whose branches each produce a differently-typed object; a `switch` whose branches all end in construction; a conditional duplicated at more than one call site.
- **99B-7.3 A factory chooses; it does not behave** — A factory branch that does anything besides return/construct a variant — computes a value, formats a string, mutates state, or branches again on behavior.
- **99B-7.4 Decide a factory's shape on three independent axes** — Any decision to build or restructure a factory, registry, plugin loader, dispatcher, or strategy selector.
- **99B-7.5 Justify openness by the rate at which variants actually arrive** — A proposal to make a factory open ("so we never have to touch it again") with zero or one variants added in the code's history; conversely, a closed factory whose git history shows it edited on most feature branches.
- **99B-7.6 Weigh dynamic class lookup against four specific costs** — Any construction of an identifier from a string — `new (registry as any)[\`Handler${kind}\`]()`, dynamic `import()` of a computed path, `globalThis[name]`, name-mangling conventions, string-keyed reflection.
- **99B-7.7 Prefer explicit references where findability matters** — A class or module with no inbound literal references that is nonetheless live; a search for a symbol returning only its own definition.
- **99B-7.8 Do not use exceptions for flow control** — `try { … } catch { return Default }` where the catch is the *common* case, not the exceptional one; a lookup whose miss path is an exception rather than a returned default.
- **99B-7.9 Fail loudly when a candidate does not match the convention** — Discovery code with a filter/`if matches` and no `else`; a plugin loader that skips files that fail to satisfy a shape check.
- **99B-7.10 Separate the choosing data from the choosing algorithm when the data should be configurable** — A request to make dispatch configurable per environment/tenant/customer; a `switch` whose branches are all one-to-one constant mappings.
- **99B-7.11 Declare the default up front when you own the whole lookup** — A dispatch table whose fallback is written after (or far from) the table literal.
- **99B-7.12 Co-locate the choosing logic with the class being chosen when it changes with that class** — A factory branch condition that reads private-ish details of a variant; a factory and a variant that appear together in most commits; a factory condition longer than a line or two.
- **99B-7.13 Guard ordering and multiple matches in a predicate-based factory** — A registry/chain-of-responsibility with a catch-all handler; an ordered candidate list maintained by hand; two handlers whose predicates overlap.
- **99B-7.14 Let candidates register themselves when the factory cannot identify them** — Wanting an open factory over classes with arbitrary names and no shared structural marker.
- **99B-7.15 Choose dependencies by betting on stability, not by counting them** — Two candidate spellings of the same call, one of which appears to have "fewer" dependencies; a choice between naming a module and relying on an ambient/inherited helper.
- **99B-7.16 Auto-register only when candidates share a detectable quality** — A registry with a growing list of boilerplate registration lines; a proposal to "just scan the directory / the module graph / all subclasses."
- **99B-7.17 Prefer a simple procedure only for small, isolated, unchanging features** — A long function with several conditionals in a domain-central module; a feature about to receive its second or third variant.
- **99B-7.18 Read topic-change density as a procedural/OO signal** — Reviewing an unfamiliar function; deciding whether a block is "data" or "logic."
- **99B-7.19 Accept that no factory form is universally correct** — A review comment that rejects a factory because it is "just a switch," or that demands a registry for a two-variant system.

## 99B Ch8 — Developing a Programming Aesthetic  `notes/99b-ch8.md`

- **99B-8.1 Prefer mechanical smell-plus-recipe over taste** — Any impulse to restructure working code. Ask first: which named smell is this, and what is its recipe?
- **99B-8.2 Put words on the feeling before you act on it** — "This feels wrong" in a review with no follow-on reason; a refactor proposal whose justification is "cleaner."
- **99B-8.3 Treat a voluntary change as a bet with an opportunity cost** — A refactor with no requirement behind it; "while I'm in here…"
- **99B-8.4 Do not split a working method merely because it does two things** — A method-extraction proposal justified purely by SRP with no requirement or smell-driven recipe behind it.
- **99B-8.5 Treat a blank line inside a method as a smell** — Any blank line inside a method body, particularly one separating a setup/conversion step from the work.
- **99B-8.6 Suspect any method you must describe using "and"** — Writing a docstring, PR description, or commit message that joins two verbs with "and."
- **99B-8.7 When stuck, write the conditional you intend not to keep** — A new variant requirement with no obvious extension point; the flowchart answering "no / probably not / nothing helps."
- **99B-8.8 Cure a Switch Statement over unrelated behaviors with Extract Class** — A conditional whose branches share no data and no structure — each is a different subject, not a different value.
- **99B-8.9 Name a class for exactly what it is** — Any new class; names ending in -Manager, -Helper, -Util, -Service that describe a job rather than a thing.
- **99B-8.10 Do not modify copied code until it is fully wired in** — The temptation to "clean up while I'm copying"; renaming or simplifying a method in the same commit that extracts it.
- **99B-8.11 An extracted class need not be built test-first** — Starting an Extract Class and reaching for a new spec file first.
- **99B-8.12 Code by wishful thinking** — A call site that repeats an argument the receiver already holds; a message name that describes the receiver's mechanism rather than the sender's need; leftover parameters after an extraction.
- **99B-8.13 Separate the abstraction a class must know from the concretion it need not** — A class that constructs or names a collaborator inline; an import of a concrete implementation in a module that only needs a capability.
- **99B-8.14 Name the role, then depend on the role** — A variable, parameter, or field named after a class; a type annotation naming a concrete class where an interface would do.
- **99B-8.15 Inject the dependency, with a default** — A hard-coded constructor call or class reference inside a method.
- **99B-8.16 Isolate the behavior you want to vary** — Any requirement phrased as "the same thing, but with different X"; a conditional you are tempted to add for a second case.
- **99B-8.17 Depend on abstractions, not concretions (DIP)** — An outer/orchestrating module importing an inner/detail module by name; a policy object naming a mechanism.
- **99B-8.18 Obey the Law of Demeter** — A message sent to the result of a message, where the result conforms to a *different* API than the receiver.
- **99B-8.19 Read a message chain as a missing, unnamed abstraction** — Any chain; also any helper whose name is a concatenation of intermediate types and messages.
- **99B-8.20 Name forwarding messages from the sender's point of view** — A method named like `getXOfYOfZ`, `fetchAccountEmailForOrder`, `durabilityOfPreferredToyOfPet` — a name assembled from a traversal path.
- **99B-8.21 Inject the thing you want to talk to** — An injected class/constructor/factory being immediately constructed and then messaged; `container.get(X).doThing()`; an injected token used only to reach something else.
- **99B-8.22 Ask the object you have for what you want; teach it if it cannot comply** — A two-hop call on an injected collaborator; the phrase "I can't ask it that, it doesn't have that method."
- **99B-8.23 Put domain behavior on instances, always** — A static method holding domain logic; a namespace of functions over a data record; the temptation to collapse a one-line class into a static helper.
- **99B-8.24 Push object creation toward the edges** — A method whose sole reference to a parameter is a conversion; a constructor call in the middle of business logic; a primitive threaded through several layers before becoming a domain object.
- **99B-8.25 Do not let instance methods know the names of constants** — A class name (or imported concrete module) appearing inside a method body rather than at a construction boundary.
- **99B-8.26 Refactor through a type change by tolerating both types temporarily** — Any change to the type of a constructor argument, parameter, or field that has more than one caller or is covered by existing tests.
- **99B-8.27 Refactor in one-undo steps, not strictly one-line steps** — A rename or mechanical substitution that would take many tedious individually-safe steps.
- **99B-8.28 Fix Demeter violations as you meet them** — Writing or reviewing a chain; noticing one while working nearby.
- **99B-8.29 Decouple as leverage, not as prediction** — A design justified by "when we later need to support X"; conversely, a refusal to decouple justified by "YAGNI."

## 99B Ch9 — Reaping the Benefits of Design  `notes/99b-ch9.md`

- **99B-9.1 Default to one unit test per class** — A new class exists with no corresponding test file; a public method with no test that names it.
- **99B-9.2 Do not let unit tests test collaborators** — A test whose assertion text is only satisfiable by knowledge that lives in a class other than the one under test; a test file whose name says class A but whose expectations encode class B's behavior.
- **99B-9.3 Justify foregoing a class's unit test with a four-part argument** — A class instantiated in exactly one place, never injected, never imported anywhere else, whose methods are one-liners.
- **99B-9.4 Delete tests whose assertion duplicates the implementation** — A test of the form `expect(obj.thing()).toBe("thing")` where the method is a bare literal return; a test that would have to be edited by the same keystrokes as the code it covers.
- **99B-9.5 Read "100% coverage" as executed, not as one-test-per-method** — A coverage gate failing on a class deliberately tested through its wrapper; a review comment asking for a test that only restates a literal.
- **99B-9.6 Confirm coverage empirically before relying on it** — Any invocation of 99B-9.3; a claim that "the integration test covers that."
- **99B-9.7 Test a factory's own responsibility, not its products'** — A `for`/`create`/`from` static method containing a switch or conditional over input that selects a class.
- **99B-9.8 Break the one-assertion-per-test rule when it is the most parsimonious expression of a responsibility** — A set of would-be tests that differ only in one input value and whose names would all be near-identical.
- **99B-9.9 Move tests to the object that now owns the behavior** — After any Extract Class / Extract Method-Object refactoring; a test file asserting detail that the class under test now merely delegates.
- **99B-9.10 Move a test by copy → repoint → delete, staying green** — Any test relocation or rename, however small; the temptation to do all the edits in one commit.
- **99B-9.11 Name tests after the rule they demonstrate, not after the example** — Test names like `test_the_first_verse`, `test_another_verse`, `works`, `handles case 2`; two tests whose names give no hint that they bracket one rule.
- **99B-9.12 Give every special case its own test, even if it is already exercised elsewhere** — A set of tests whose names imply exhaustive enumeration but which omit cases; a special case introduced by a later requirement (verses 6 and 7) never back-filled into the test suite.
- **99B-9.13 Delete tests that are logically identical to another test** — Two tests whose assertions differ only in input values while the proposition ("produces the correct list for a given template and range") is identical; a growing family of range/boundary tests with no stated reason for each new member.
- **99B-9.14 Test every method of the public API — including gaps left by moving tests** — Completion of any 99B-9.9 migration; a public method with no test naming it.
- **99B-9.15 Rename a class when its name binds it to a context it has outgrown** — A class whose name mentions a domain noun that appears nowhere in its body; a class you can describe accurately without using its own name; leftover magic values and defaults that "belong" only because of the name.
- **99B-9.16 Never put a pattern name in a production class name** — A class name ending in Decorator, Adapter, Factory, Strategy, Manager, Visitor, Observer; a name that describes the mechanism rather than the concept.
- **99B-9.17 Replace context-laden expectations with a Fake role player** — A test expectation dominated by another class's output format; an expectation so long you cannot see the assertion; a test in which an injected dependency is invisible because the default is always used.
- **99B-9.18 Let test-support code break production-code rules — deliberately** — A lint rule or review comment objecting to the shape or name of a test double.
- **99B-9.19 When a test is hard to write, fix the code, not the test** — A test with a wall-of-text expectation; heavy setup; a test that cannot be written without instantiating half the app; the urge to add a test-only accessor or hook.
- **99B-9.20 Extract and inject the values that bind an object to its context** — A magic number or literal inside a method that the tests must accommodate rather than choose; a test whose size is dictated by a constant in the code; a class that "requires particular things to be true about its environment."
- **99B-9.21 Give distinct concepts distinct names even when they hold the same kind of value** — The same identifier used for a whole-object property and for a method-local range; a parameter renamed for no reason, or not renamed where the meaning shifted.
- **99B-9.22 Remove defaults that encode obsolete context; require what the object cannot guess** — A default parameter value naming a concrete collaborator class; a default that only the legacy tests depend on; a constructor whose defaults reproduce one specific historical use case.
- **99B-9.23 Use a retained default as a signal** — Deciding what to default a retained parameter to; a default that happens to equal the one value the original use case needed.
- **99B-9.24 Verify role players programmatically with a shared role test** — Any duck type / injected-role design; more than one class implementing the same informal interface; a test double standing in for a role.
- **99B-9.25 Escalate role enforcement by ceremony, only as far as needed** — Deciding how to guarantee an informal interface; recurring "undefined is not a function" / NoMethodError failures on injected collaborators.
- **99B-9.26 Commit to one test shape (Arrange-Act-Assert) and follow it even when it is heavy** — A test written in a different shape from its neighbours; a review debate about inlining an expectation; no documented test style.
- **99B-9.27 Encode "this value is arbitrary" in the value itself** — Test data whose choice a reader might over-interpret; boundary-looking numbers used as arbitrary examples.
- **99B-9.28 Prefer code-based signals to comments** — The urge to write an explanatory comment about intent; two interchangeable syntactic forms with no assigned meaning.
- **99B-9.29 Make a final cleanup pass before you walk away** — "Feature complete, about to check in."
- **99B-9.30 Treat every test as an expense that must justify itself** — A slow suite; a test whose failure would never diagnose anything; a test added "for completeness."
- **99B-9.31 Treat tests as the first reuse of your code** — Writing the first test for any new or extracted object.
