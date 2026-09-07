# Vocabulary (consolidated)

Terms as these two books use them — which is often not the generic industry sense. Check here before assuming a word means what it usually means.


## POODR Ch1 — Object-Oriented Design  `notes/poodr-ch1.md`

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

## POODR Ch2 — Designing Classes with a Single Responsibility  `notes/poodr-ch2.md`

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

## POODR Ch3 — Managing Dependencies  `notes/poodr-ch3.md`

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

## POODR Ch4 — Creating Flexible Interfaces  `notes/poodr-ch4.md`

- **Public interface** — the methods of a class intended to be used by others; the class's "menu"; reveals its primary responsibility, expected to be invoked, will not change on a whim, safe to depend on, thoroughly documented in tests.
- **Private interface** — all other methods; implementation details, not expected to be sent by others, may change for any reason, unsafe to depend on, may not appear in tests.
- **Interface (second sense)** — a set of messages that spans classes and is independent of any one of them; almost a virtual class — any class implementing the required methods can act like that kind of thing. Deferred to Ch5 (duck typing).
- **Context** — the things an object knows about other objects; "a coat it wears everywhere," which must be established for any use, including testing.
- **Context independence** — the ideal state in which an object collaborates without knowing who others are or what they do, enabling reuse in unanticipated ways.
- **Domain object** — a noun in the application with both data and behavior, persistent and database-backed; obvious, easy to find, and a trap for the unwary.
- **Sequence diagram** — a UML diagram showing objects and the messages passing between them; a transient, disposable design tool used to form an intention.
- **Intention** — a formed mental map of the objects and messages needed to satisfy a use case, which is what makes it possible to write the first test.
- **What vs. how** — the distinction between a message that states the sender's goal and one that scripts the receiver's procedure.
- **Trust** — the stance in which a sender knows what it wants and relies on the receiver to do its part, without knowing what the receiver is or does; described as a keystone of OO design.
- **Law of Demeter** — a set of coding rules for loose coupling; prohibits routing a message to a third object via a second object of a different type; "only talk to your immediate neighbors," "use only one dot."
- **Train wreck** — a message chain of several dots, where each method name is a train car and each dot a coupling between cars.
- **Delegation** — passing a message on to another object, often via a wrapper method that encapsulates knowledge the chain would otherwise embody.
- **TRUE** — Ch2's criteria (transparent, reasonable, usable, exemplary) used here to judge Demeter violations.
- **`protected` (Ruby)** — an unstable method that permits an explicit receiver as long as the receiver is `self` or an instance of the same class or a subclass. (Ruby-specific; no direct TS equivalent — see translation notes.)

## POODR Ch5 — Reducing Costs with Duck Typing  `notes/poodr-ch5.md`

- **Type** — the category of a variable's contents; operationally, the sender's expectations about which messages the contents will answer.
- **Duck type** — a public interface not tied to any specific class; an across-class type; a role. Named for "quacks like a duck."
- **Role / Preparer** — the chapter's worked duck: an abstraction with no class, defined solely by `prepare_trip`.
- **Across-class interface / within-class interface** — an interface belonging to a role vs one belonging to a class (Ch 4's subject).
- **Polymorphism** — many different objects responding to the same message; senders don't care about receiver class; achieved via duck typing, inheritance, or modules.
- **Concretion vs abstraction cost** — concrete = easy to read, costly to extend; abstract = costlier to read, easy to extend.
- **Monkey patching** — modifying base classes at runtime to add behaviour (here, to make core classes implement a duck).
- **Hidden duck** — an unacknowledged role already present in code, revealed by class-checking patterns.

## POODR Ch6 — Acquiring Behavior through Inheritance  `notes/poodr-ch6.md`

- **Classical inheritance** — superclass/subclass message forwarding; "classical" is a pun on *class*, distinguishing it from prototypal inheritance (JavaScript) and modules (Ruby), which also delegate automatically.
- **Automatic message delegation** — the forwarding of not-understood messages up the superclass chain, without hand-written delegation code.
- **Specialization** — what a subclass is: everything the superclass is, plus more.
- **Abstract class** — disassociated from any specific instance (Ch 3's definition); a common repository for behaviour shared across subclasses; exists only to be subclassed; never instantiated.
- **Embedded types / multiple types in one class** — several related types hidden inside one class, selected by a category attribute.
- **Antipattern** — a common pattern that appears beneficial but is detrimental, and for which a well-known alternative exists (the chapter's own definition, §6.2.2).
- **Promotion vs demotion** — moving code up to a superclass vs pushing it down into a subclass; promotion failures are cheap, demotion failures are severe.
- **Untrustworthy hierarchy** — one whose subclasses are not true specializations, forcing callers to know its quirks.
- **Template method pattern** — defining the basic structure in the superclass and sending messages to acquire subclass-specific contributions.
- **Hook method / hook message** — a message sent by the superclass that exists solely to give subclasses a place to contribute, with a harmless default implementation; removes the need for subclasses to send `super`.
- **Single inheritance** — one superclass per subclass (many subclasses per superclass).

## POODR Ch7 — Sharing Role Behavior with Modules  `notes/poodr-ch7.md`

- **Role** — behaviour orthogonal to class; something an object *does*, expressed as
  "behaves-like-a". Discovered at design time or, commonly, unearthed while writing code.
- **Duck type** — the interface that defines a role; players are interchangeable to holders
  because they respond to the same messages, irrespective of class.
- **Module (mixin)** — a named group of methods independent of class that can be added to any
  object; the mechanism for sharing role *behaviour* (as opposed to only a signature).
- **`include` vs `extend`** — `include` adds the module's methods to all *instances* of a class;
  `extend` adds them directly to a single object (extending a class object therefore creates
  class methods). Classes are objects, so `extend` behaves identically for both.
- **Singleton class** — the per-object slot holding ad-hoc methods unique to one specific object.
- **Method lookup path** — the ordered search: the receiver's singleton class → modules the
  instance was extended with → its class → modules included in that class → superclass →
  modules included there → … → `Object`; then a second pass for `method_missing`.
- **Response set** — the total set of messages an object can answer, drawn from all four sources
  listed in POODR-7.10.
- **Template method** — a message sent by the abstraction and implemented (or overridden) by the
  concrete inheritor; represents the part of the algorithm that varies.
- **Hook message** — a template method specifically designed so the inheritor need not send
  `super` or know the abstract algorithm.
- **Instigator / holder of a role player** — the object that sends role messages; the perspective
  from which a role's interface should be designed.
- **Schedulable / Preparer / Preparable** — the chapter's example roles.
- **Depth / breadth / shape** — depth = superclasses above an object; breadth = direct subclasses;
  shape determines ease of use, maintenance, and extension.
- **LSP** — Liskov Substitution Principle: subtypes must be substitutable for their supertypes.

## POODR Ch8 — Combining Objects with Composition  `notes/poodr-ch8.md`

- **Composition** — combining distinct parts into a complex whole such that the whole becomes more
  than the sum of its parts; the containing object relates to parts by **has-a** and communicates
  with them via an interface.
- **Composition (strict)** — has-a where the contained object has no independent life; destroying
  the container destroys the part (meal–appetizer, university–department).
- **Aggregation** — has-a where the contained object has an independent life (department–professor).
- **Delegation** — receiving a message and merely forwarding it to another object; creates a
  dependency because the receiver must recognise the message and know where to send it.
- **Part (role)** — what a contained object plays; here defined by `name`, `description`,
  `needs_spare`. Played in the final design by an `OpenStruct`, and potentially by a `Shock`
  subclass instance.
- **Parts (role/class)** — the collection object; plays the `Parts` role by implementing `spares`.
- **Factory** — an object that creates other objects; `PartsFactory`'s public responsibility is to
  return a `Parts`; creating `Part` objects along the way is private.
- **Config** — the terse description (a 2-D array: name, description, optional needs-spare flag)
  from which the factory manufactures; understood structurally by the factory alone.
- **Structural independence** — composed objects don't depend on a class hierarchy's shape; the
  benefit paid for with explicit delegation.
- **Open–closed** — open for extension, closed for modification; inheritance's "usable" benefit.
- **Transparent / reasonable / usable / exemplary** — Chapter 2's four goals used here as the
  scoring rubric: inheritance excels at the last three (when correctly modelled); composition
  excels at transparency of parts, reasonableness, and usability, but not transparency of the whole.
- **"Inheritance is specialization"** — Meyer, quoted §8.5.3.

## POODR Ch9 — Designing Cost-Effective Tests  `notes/poodr-ch9.md`

- **Object under test** — the single object the test is about. Everything else in the application is the second category, treated as opaque.
- **Incoming message** — a message the object under test receives. Constitutes its public interface. Tested by asserting on the returned value.
- **Outgoing message** — a message the object under test sends to a collaborator. By definition it is *incoming to that collaborator* and belongs to that object's interface.
- **Sent to self** — a message the object sends to itself, invoking a private method. Invisible outside the black box.
- **Query** — an outgoing message with no side effects; matters only to its sender. The sender cares about the returned result; nothing else in the application cares that the send occurred.
- **Command** — an outgoing message with side effects other parts of the application depend on (a file written, a record saved, an observer acting).
- **Test of state** — an assertion that a returned value equals an expected value.
- **Test of behavior** — an assertion that a message was sent, with which arguments, and how many times.
- **Test double** — a stylized instance of a role player, used only in tests. Emphasizes one interesting feature and lets everything else recede — "like an artist's sketch." Cheap to make; make one per situation.
- **Stub** — a double method that returns a canned answer, giving the test a dependable foundation.
- **Mock** — an object carrying an *expectation* that a message will be sent, later verified. Explicitly **not** the same as a double/stub. Returns values only when needed to let the test run.
- **Role / duck type** — an abstraction over disparate objects that answer the same interface. Virtual in a dynamic language: nothing in the code declares it.
- **Role test (interface test)** — a shareable test module asserting that its subject implements the role's interface; included by every player and by every double.
- **"Living the dream"** — the false-positive state where a stale double makes tests pass while the application is provably broken; an alternate universe in which tests cheerfully report all is well.
- **Liskov Substitution Principle** — subtypes must be substitutable for their supertypes. Used here both as the thing shared hierarchy tests prove, and as the license for building stand-in subclasses.
- **Spike** — exploratory, throwaway code written without tests to gain clarity on an uncertain problem; production code reverts to test-first.
- **Refactoring (formal sense)** — changing structure without altering external behavior, in tiny, precise, incremental steps (Fowler's definition, cited in the chapter opener).

---

## 99B Ch1 — Rediscovering Simplicity  `notes/99b-ch1.md`

- **Shameless Green** — the solution that reaches green quickly while prioritising understandability over changeability; uses tests to drive comprehension and patiently accumulates concrete examples while awaiting insight into the underlying abstraction. It does not dispute DRY; it holds that managing temporary duplication is cheaper than recovering from a wrong abstraction. (§1.3)
- **Incomprehensibly Concise** — caricature of brevity: maximum terseness with maximum retained duplication. Failure modes: inconsistent conditional style, duplicated *logic* (not just data), and no names at all for the concepts hidden inside the interpolated verse string. Metrics: 19 SLOC / 0 assignments / 0 branches / 15 conditionals / ABC 15.
- **Speculatively General** — caricature of anticipated change: four lyric templates stored as lambdas in constants, plus a `Verse` object created per verse whose only job is to invoke the lambda with itself. Failure modes: premature abstraction and unnecessary indirection erected against a change that was imagined, never requested; harder to understand without being easier to change. It does answer the domain questions well — the templates carry that information — but the choosing/rendering machinery does not pay its way. Metrics: 63 / 6 / 10 / 4 / ABC 12.
- **Concretely Abstract** — caricature of premature DRY plus naming after implementation: many tiny methods, every string DRYed out at the first sign of duplication, methods named after what they return right now (`beer`, `bottles_of_beer`, `drink_beer`, `last_beer?`). Failure modes: names that pin the code to today's implementation, so a one-string change ("Kool-Aid") cascades through method names and every sender; and, deeper than naming, the methods themselves are the wrong abstractions. Answers *none* of the domain questions. Metrics: 87 / 4 / 26 / 9 / ABC 28.
- **Domain questions** — the four questions about the song that good code should answer at a glance (see Procedures).
- **Value/cost questions** — the three judging questions (see Procedures).
- **Metric** — a measure of some quality of code, backed by research that has stood the test of time; "crowd-sourced opinions about the quality of code". The numbers it yields are facts even where its premise is disputable.
- **SLOC / LOC** — Source Lines of Code; a volume measure, historically used to predict effort, measure productivity, and predict maintenance cost; unreliable for all three.
- **Cyclomatic Complexity** — McCabe, 1976, "A Complexity Measure": counts unique execution paths through code. Zero for a method with no conditionals; very high for deeply nested conditionals. Motivated by wanting a mathematical technique to flag modules hard to test or maintain.
- **ABC** — Fitzpatrick, 1997, "Applying the ABC Metric to C, C++, and Java": **A**ssignments (variable assignments) + **B**ranches (branches of *control* — function calls / message sends, **not** `if` branches) + **C**onditions (conditional logic). Fitzpatrick calls it a size measure; the book suggests reading it as *cognitive* size — how much mental space the code occupies — and hence as a proxy for quality.
- **Flog** — Ryan Davis's Ruby tool, the popular ABC-score generator; "more ABC-ish than strictly ABC", tuned to its author's opinion of good Ruby.
- **Sending a message vs calling a method** — methods are *defined*, messages are *sent*; the send framing preserves the sender's ignorance of implementation.

## 99B Ch2 — Test Driving Shameless Green  `notes/99b-ch2.md`

- **TDD / Red-Green-Refactor** — write a failing test, make it run, make it right. Beck's "TDD mantra".
- **Quick green excuses all sins** — Beck's guiding principle, adopted here as borrowed judgment for those whose own TDD judgment isn't developed yet.
- **Setup / Do / Verify** — the three parts of every test.
- **The two hats** — the test-writer's hat (big picture, overall plan) and the code-writer's hat (know nothing but the tests at hand).
- **Horizontal path** — writing code that produces every kind of case, moving toward green. **Vertical digression** — speculative, possibly distracting tangents such as DRYing out shared fragments before the horizontal path is complete.
- **Fake It ("Til You Make It")** — an implementation that passes the current tests but is knowingly not the final spec.
- **Obvious Implementation** — jumping straight to the final code when it is evident; safe only for very small leaps.
- **Triangulate** — writing several tests at once and one piece of code that passes them all; "a way to conservatively drive abstraction with tests" (Beck). Shameless Green extends triangulation from tests to *code*: multiple concrete code examples reveal the common abstraction.
- **Red herring concept** — an idea (like "pluralization") that appears suddenly under test pressure and feels meaningful only because you're working with incomplete information.
- **Echo-chamber test** — a test whose expected value restates the implementation, whether by calling another method of the system under test or by re-implementing its logic in the test file.
- **Intention vs implementation** — Beck, *Implementation Patterns* p. 69: the distinction lets you understand a computation first in essence and later, if necessary, in detail. `song` is intention; `verses(99, 0)` is implementation.
- **Dependency** — knowledge one object has about another. Dependencies tie objects together and exacerbate the cost of change.

## 99B Ch3 — Unearthing Concepts  `notes/99b-ch3.md`

- **Shameless Green** — the prior solution: understandable, straightforward, fast, duplicated, procedural, unconcerned with changeability. Acceptable until something changes.
- **Open (to a requirement)** — you can satisfy the requirement without editing existing code.
- **Open/Closed Principle** — open for extension, closed for modification; here operationalised as "refactor to openness, then add the feature."
- **Code smell** — a named, recognisable flaw with a documented curative refactoring (Fowler; term coined by Beck).
- **Refactoring** — changing the arrangement of a system without altering its external behaviour, to improve its internal structure (Fowler's definition, quoted in §3.5).
- **Rehacktoring** — the book's coinage for making a slew of simultaneous changes and calling it refactoring.
- **Flocking Rules** — the three-rule loop of §3.6.
- **Gradual Cutover Refactoring** — Kerievsky's strategy of switching a small number of pieces at a time so the code stays releasable throughout.
- **Horizontal path / vertical detour** — working across a pair of variants to make them identical vs. wandering into unrelated code.
- **Bus factor** — the resilience benefit of code that runs correctly at every intermediate point of a long refactoring.
- **Container** — in the running example, the concept behind "bottle"/"bottles"/"six-pack".
- **The column-header technique** — imagine the concrete examples as rows in a spreadsheet and name the column.
- **SOLID** (defined in the §3.2 sidebar) — Single Responsibility (methods in a class cohesive around one purpose), Open-Closed, Liskov Substitution (subclasses substitutable for superclasses), Interface Segregation (objects not forced to depend on methods they don't use), Dependency Inversion (depend on abstractions, not concretions).

## 99B Ch4 — Practicing Horizontal Refactoring  `notes/99b-ch4.md`

- **Horizontal refactoring** — resolving one difference at a time *across all variants at the same level* (all branches, all subclasses, all sibling methods), keeping them in lockstep, rather than perfecting one branch before moving to the next. Contrast **vertical**: descending into and finishing one branch (or one method's internals) first.
- **Stable landing point** — a state where all tests pass, all scaffolding is removed, and the abstractions are consistent in shape; safe to rest, hand off, ship, or stop.
- **Slippery rock** — an unstable intermediate state (a live `:FIXME` default, a half-migrated signature, one branch converted and one not). Cross fast; never stop there.
- **`:FIXME` default** — the conspicuously wrong temporary parameter default used during gradual cutover; valid only when the `else` branch was implemented first.
- **Meaningful default** — a temporary default chosen specifically so that execution reaches the branch you have already implemented.
- **Liskov Substitution Principle (generalised)** — objects must be what they promise they are; applies to subclasses, to duck types, and to the trustworthiness of return values.
- **Trustworthy object / consistent return** — a return value that always honours the same contract, so senders never test or convert it.
- **Duck type** — a role defined by an API; every object claiming the role must implement the whole API and be substitutable for the others.
- **Responsibility-derived name** — a name produced by first writing a sentence describing what the method is responsible for.
- **Name guru** — the person on the team who is good at naming; appoint and use them.
- **`quantity`** — what to sing in place of a number ("no more" for 0, the number's string otherwise).
- **`container`** — bottle / bottles / six-pack.
- **`pronoun`** — "it" / "one"; the word following "Take".
- **`action`** — what happens as a result of the current number of beers: drink one, or go shopping.
- **`successor`** — which verse follows this one; deliberately redefined as *following* rather than *higher* (99 follows 0).

## 99B Ch5 — Separating Responsibilities  `notes/99b-ch5.md`

- **Flocked five** — `quantity`, `container`, `action`, `pronoun`, `successor`: the five methods produced by applying the Flocking Rules, sharing one shape.
- **Squint Test** — a zero-setup visual assessment of code shape and colour (see Procedures → P2).
- **Primitive Obsession** — using a built-in data type (Integer, String, Array, Hash) to represent a domain concept, so that code passes the primitive around and supplies behavior for it.
- **Extract Class** — Fowler's refactoring that cures Primitive Obsession by creating a class to stand in for the primitive.
- **Insisting upon messages** — the stance that you are entitled to send a message to an object rather than interrogate a value; a conditional on a parameter means an object is missing.
- **Modeling abstractions / modeling ideas** — creating classes for non-physical concepts that live in the interactions between tangible objects.
- **Stable landing point** — a consistent, regular arrangement of code that makes the next refactoring easy (the "stream and the rocks" image).
- **Horizontal vs. vertical refactoring** — completing one sweep across the code vs. diving into a newly noticed adjacent problem.
- **Mutation / immutability** — changing an object's state vs. replacing it with a new one.
- **Cache** — a local copy of something stored elsewhere; created implicitly whenever you save a message result in a variable.
- **Generalized Liskov Substitution Principle** — here, the expectation that a method returns an object honoring the API its name implies.
- **Temporary Variable (smell)** — a local variable holding an intermediate result; tolerated here as a cheap cache.
- **Forwarding method** — a method whose body only delegates to another object; scaffolding produced by Extract Class.

## 99B Ch6 — Achieving Openness  `notes/99b-ch6.md`

- **Data Clump** — several (officially three or more) data fields that routinely occur together; signals a missing, unnamed concept.
- **Switch Statement (smell)** — conditionals that characterize a class; here, every method but the renderer testing the same field.
- **Polymorphism** — "poly" (many) + "morphs" (forms): many kinds of object responding to the same message, so senders depend on the message and remain ignorant of the receiver's class.
- **Replace Conditional with Polymorphism** — inheritance-based cure: superclass holds the false-branch defaults, subclasses hold the true-branch specializations.
- **Replace Conditional with State/Strategy** — composition-based cure: branches become separate objects selected and plugged in at runtime.
- **Role** — a set of messages several classes can answer; here "bottle number".
- **Factory** — a method whose job is to return the right role-playing object; owns the choosing logic and the concrete class names.
- **Seam** — a point of indirection that lets you change how something works without breaking its invokers.
- **Manufacture** — to create an instance of the right kind of object for a contingency.
- **Substitutable** — two classes that respond to the same messages and conform to the same API, so a sender can use either.
- **Willful ignorance of type** — deliberately not knowing the class of the object you collaborate with.
- **Echo chamber (naming)** — a method name that redundantly repeats its owner's type (`BottleNumber.bottleNumberFor`).
- **Implicit contract** — expectations about which messages an object answers and what those messages return; the currency of trust in dynamically typed OO.
- **Inline Temp** — Fowler refactoring removing a single-use local variable.
- **One-undo change** — a change small enough that reverting it is a single step.
- **Open (for extension)** — a new requirement can be met by adding code rather than editing existing code.

## 99B Ch7 — Manufacturing Intelligence  `notes/99b-ch7.md`

- **Factory** — an object whose responsibility is to manufacture the right player of a role for a given situation. It consolidates the choosing and separates the chosen; it hides the names of role-playing classes so the rest of the application can depend on the role's API.
- **Role** — a set of public intentions (an API) that several classes implement differently. Message senders think of a collaborator as a player of a role rather than as a kind of a type.
- **Role-player / variant** — a concrete class implementing a role. Interchangeable from the sender's point of view; internally free to differ.
- **Open (factory)** — accommodates newly added variants without itself changing.
- **Closed (factory)** — must be edited whenever a variant is added.
- **Choosing logic** — the reasoning that determines which variant applies. Can be owned by the factory or dispersed into the variants.
- **Candidate** — a class eligible to be manufactured by a factory.
- **Registry** — the list of candidates a factory considers; may be built by explicit registration or by automatic discovery.
- **Self-registration** — a candidate class asking the factory to add it to the registry, thereby depending on the factory's name (or on inheritance).
- **Auto-registration** — the factory finding its own candidates by some shared quality (naming convention, required method, declared variable, inheritance hook).
- **Metaprogramming (here)** — deriving a class from a string that matches its name, so that the class name never appears literally in the source.
- **Procedure vs object-oriented code** — a procedure combines "why to switch" with "what to do"; OO code splits them, isolating the choosing in one place and the behavior in interchangeable objects.
- **Conditional that supplies behavior** vs **conditional that selects an object** — the distinction that separates Shameless Green from a factory.

## 99B Ch8 — Developing a Programming Aesthetic  `notes/99b-ch8.md`

- **Programming aesthetic** — the set of internal heuristics and articulable principles that guide behavior in times of uncertainty, where recipes do not reach. A vague feeling joins your aesthetic once you can explain it convincingly in words.
- **Intuition** — unconscious pattern matching trained over a career on scores of code examples; it produces feelings but cannot supply the words to defend them.
- **Heuristics** — the codified form of other people's aesthetics: the code smells and refactoring recipes you inherited. The chapter's slogan: intuition drives action, justified by aesthetics, guided by heuristics.
- **Pseudocode (as a design tool)** — commented-out, non-working code written to introduce smells and reveal what a path would cost, then discarded.
- **Coding by wishful thinking** — writing the code you wish existed (from the sender's point of view), then making it exist. Related to pseudocode and TDD as forms of structured speculation; SICP calls it a powerful strategy of synthesis.
- **Verse template (role)** — the role named in this chapter: any object that can supply the lyrics for a given verse number. Defined by its API, not by inheritance.
- **Role API** — the set of messages a role-player must answer; establishing a new class-side entry point *is* defining the role's API.
- **Concretion** — a concrete detail, paradigmatically a class name.
- **Abstraction** — the idea that an object of some kind exists and can be collaborated with, independent of which class supplies it.
- **Module (in the DIP definition)** — not a language feature; any encapsulated, named unit of functionality. Read as "class" or "object."
- **High-level module** — the outermost class; what you started with, what holds the public API. **Low-level module** — a class produced by extracting behavior out of a high-level one.
- **Dependency inversion** — flipping a dependency from the state of depending on concretions to the opposite state of depending on abstractions.
- **Dependency injection** — passing a collaborator in from outside; the excellent technique for performing an inversion.
- **Seam / injection point** — the place where an injected object meets its user; objects interact across it in a loosely-coupled way, letting the application support new behavior without changing existing code.
- **Direct collaborator** — an object a method may legitimately message: one passed in as an argument, or one directly available to `self`.
- **Message forwarding (delegation)** — supplying the intermediate hops of a chain as methods on the intermediate objects, so the original sender messages only a direct collaborator.
- **Blank Line smell** — a blank line inside a method, read as a change of topic and therefore as a probable SRP violation.
- **One-undo rule** — the broadened refactoring step size: any change revertible by a single editor undo.
- **The five precepts (8.9)** — put domain behavior on instances; be averse to instance methods knowing constant names; depend on injected abstractions rather than hard-coded concretions; push object creation to the edges, creating in one place and using in another; avoid Demeter violations, treating the temptation to create one as a spur to look for a deeper abstraction.

## 99B Ch9 — Reaping the Benefits of Design  `notes/99b-ch9.md`

- **Context (of an object)** — its surrounding environment; the interrelated conditions under which it can exist. Objects requiring large, convoluted contexts are picky about their surroundings and usable only in specific situations.
- **Context independence** — having no expectations of, and making no demands upon, the external world. The ideal; the fewer demands an object makes, the more situations it fits.
- **Visibility (of a class)** — determined by the context in which the class is known. `BottleNumber` is invisible because `BottleVerse` constructs it internally rather than receiving it; a dependency that is injected is public and visible.
- **Unit test** — a test of the public API of a single class. Fast, programmer-facing, diagnostic; must not assert about collaborators.
- **Integration test** — a test proving that a group of objects collaborate correctly; demonstrates a chain of behavior or the operation of a subset of the app. Broad, therefore often slow.
- **Leaf node (dependency graph)** — an object others depend on but which depends on nothing. Typically simpler than average and far from the centre of the domain — a good place to start testing. (endnote 23)
- **Test Double** — Meszaros's umbrella term for objects that simplify testing, subdivided into Dummy, Stub, Spy, Mock, Fake, and Temporary Test Stub.
- **Fake** — a Test Double providing a lightweight implementation of a collaborator needed by the class under test. A plain object, no testing magic; a genuine role player, called a Fake only because it is used only in tests.
- **Role / role player** — an abstract API that several concrete classes implement. `verse template` is the role; `BottleVerse` plays it in production, `VerseFake` in tests.
- **Role test** — a shared, reusable test asserting that a class responds to a role's API, included into each player's test.
- **Arrange-Act-Assert (AAA)** — test-structuring pattern: 1) arrange inputs and preconditions, 2) act on the object or method under test, 3) assert you got what you expected. (endnote 28)
- **Prime Number Signal™** — using prime numbers as test data to communicate that the specific values are arbitrary.
- **Duck typing** — an object's suitability determined by the messages it responds to rather than by its class. (endnote 30)
- **Design pattern** — a named, reusable solution to a common software problem; pattern names act as shortcuts to big ideas. Introduced by Christopher Alexander; applied to software by the Gang of Four. (endnote 24)
- **Decorator** — a pattern that adds behavior to an individual object dynamically without affecting other objects of the same class. (endnote 25)
- **Open code** — code that can interact with new and unanticipated variants without having to change; defined by the four properties below.
