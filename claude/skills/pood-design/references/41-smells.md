# Smell and diagnostic catalog (consolidated)

Every named smell or diagnostic recorded from either book, grouped by chapter, in the form **name** — detect: <observable> — prescribes: <the move>. Use `20-review-guide.md` for the ordered procedure and the high-yield subset; use this when you need the long tail.


## POODR Ch1 — Object-Oriented Design  `notes/poodr-ch1.md`

- **"Yes, I can add that feature, but it will break everything"** — detect: the phrase itself, or a small requirement whose estimate is dominated by collateral edits — prescribes: this is the *no design* failure mode; the application has unmanaged dependencies and needs design applied, not more features.
- **"No, I can't add that feature; it wasn't designed to do that"** — detect: the phrase, or a reasonable requirement that the existing abstraction structurally forbids — prescribes: this is the *overdesign* failure mode; the anticipated future was wrong. Remove speculative structure rather than adding more.
- **"I can write this, but it's not what you want and you'll be sorry"** — detect: implementers with no authority over the design they're implementing — prescribes: this is the *design separated from programming* failure mode; restore the feedback loop.
- **Change radiating in concentric circles** — detect: a small, seemingly insignificant enhancement forces edits to collaborators, then to their collaborators — prescribes: unmanaged dependencies; objects know too much about one another.
- **Picky objects** — detect: a class that needs its world to be "just so" — hard to instantiate in a test, hard to use in a new context, and therefore copy-pasted rather than reused — prescribes: it knows too much; reduce what it must know.
- **Tests that feel like a hindrance** — detect: tests caught in the crossfire of every change and treated as an obstacle — prescribes: symptom of poor design, not of testing; fix the design.
- **Poorly designed small application** — detect: everything connected to everything, survivable only because one person can hold it in their head — prescribes: fix it now; successful small tar pits grow into big ones.
- **Pattern abuse** — detect: a well-known pattern applied to a problem it does not solve, producing complicated and confusing code — prescribes: fault the application, not the pattern; remove it.

## POODR Ch2 — Designing Classes with a Single Responsibility  `notes/poodr-ch2.md`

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

## POODR Ch3 — Managing Dependencies  `notes/poodr-ch3.md`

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

## POODR Ch4 — Creating Flexible Interfaces  `notes/poodr-ch4.md`

- **Everything is public** — detect: a class or module with no distinction between stable API and internals; every method exported — prescribes: declare the interfaces explicitly, by keyword, naming convention, or comment (POODR-4.2, POODR-4.11).
- **Telling how (procedural direction)** — detect: a caller invoking several methods on the same receiver in a required order — prescribes: replace with one message naming the sender's goal; the receiver's public interface shrinks (POODR-4.14).
- **Large public interface on a receiver** — detect: many fine-grained verb methods exported — prescribes: it is the mirror image of a caller telling it how; collapse to a *what* message (POODR-4.14).
- **Heavy test setup** — detect: many lines of construction or mocking before the assertion — prescribes: the object's context is too large; reduce context via injection and *what*-not-*how* (POODR-4.15).
- **Caller owns the rules** — detect: a class orchestrating two or more collaborators and holding the business rules that combine them — prescribes: a missing object exists at that intersection; extract it (POODR-4.18). In the book, Customer had become the owner of trip-suitability rules.
- **Message with no good receiver** — detect: a call you want to write but every candidate class is the wrong home — prescribes: the message is right, the object is missing; create it (POODR-4.18).
- **Design centered on database tables** — detect: every class maps to a persisted entity; behavior coerced into entities — prescribes: focus on messages, look for the non-obvious objects they imply (POODR-4.6).
- **Train wreck** — detect: two or more dots crossing objects of different types, terminating in behavior or a mutation — prescribes: ask what the sender wants from its immediate neighbor and add that message there; do not merely delegate (POODR-4.25, POODR-4.24).
- **Delegation-as-cover** — detect: forwarding methods added only to satisfy a dot-count rule, with the caller's knowledge of the object graph unchanged — prescribes: real decoupling, not letter-of-the-law compliance (POODR-4.24).
- **Reaching into another module's internals** — detect: deep imports, casts, monkey patching, use of undocumented options — prescribes: rethink the design; if truly forced, isolate to one place (POODR-4.12, POODR-4.13).
- **Tests documenting private methods** — detect: tests exercising helpers indistinguishably from public API — prescribes: omit or segregate them (POODR-4.8).
- **Woven-mat message pattern** — detect: no visible pattern in which object sends what to whom; any object may send any message to any other — prescribes: constrain communication to declared public interfaces; the target shape is islands with occasional bridges (§4.1).

## POODR Ch5 — Reducing Costs with Duck Typing  `notes/poodr-ch5.md`

- **Case statement that switches on class** — detect: `switch`/`case`/`if-else` chain whose subject is the receiver's class or class name, with a *different message sent in each branch* — prescribes: ask what the sender wants from all arguments; name that one message; implement it on every branch's class; delete the conditional (POODR-5.3).
- **kind_of? / is_a? / instanceof chain** — detect: sequential class-identity tests choosing behaviour — prescribes: identical fix to case-on-class; it is the same smell (POODR-5.6).
- **responds_to? / capability probe** — detect: `if (x.foo) x.foo() else if (x.bar) x.bar()`; optional-method interfaces — prescribes: the differing method names *are* the class dependency; unify them into one role message (POODR-5.7).
- **Sequence diagram more complex than the code** — detect: describing one call site requires an `alt` block per collaborator class — prescribes: something is wrong with the design; look for the missing role. ("Sequence diagrams should always be simpler than the code they represent"; §5.1.2.)
- **Branch-per-new-participant growth** — detect: git history shows the same method edited each time a new collaborator class was added — prescribes: extract the duck; the method should not have changed at all (POODR-5.3).
- **Argument list that varies by receiver class** — detect: polymorphic-looking dispatch where each branch passes different arguments — prescribes: pass shared context, let implementers extract (POODR-5.5).
- **Guard immediately before a polymorphic call** — detect: `if (isX(c)) c.doIt()` where `doIt` is a role message — prescribes: delete the guard; make the object trustworthy instead (POODR-5.8).
- **Undocumented role** — detect: two or more classes implement an identically named method with no shared interface, test, or naming convention tying them together — prescribes: name the role, declare it, write one shared test suite (POODR-5.10).
- **Type-check inflation** — detect: type assertions added in response to a runtime type failure, repeatedly — prescribes: you are inside the static-typing trap loop; remove the checks and find the duck (POODR-5.13).

## POODR Ch6 — Acquiring Behavior through Inheritance  `notes/poodr-ch6.md`

- **Category attribute driving behaviour** — detect: a field named `style`/`type`/`category`/`kind`/`variant`, branched on inside the class's own methods — prescribes: extract subclasses of a new abstract superclass; the branch bodies become subclass specializations (POODR-6.7).
- **Mutually exclusive attribute sets** — detect: a constructor accepting `tapeColor` *and* `frontShock`, where any instance meaningfully has only one group; accessors that may or may not be initialized — prescribes: each group belongs to a different subclass (POODR-6.7).
- **Permissive default branch** — detect: `else` / `default:` used as "the other kind", so an unrecognized category silently does something plausible but wrong — prescribes: replace with subclass dispatch; unknown kinds should be impossible, not defaulted (§6.2.2).
- **Duplicated defaults across branches** — detect: the same literal appearing on both sides of a category `if` — prescribes: promote the shared value to the abstraction and let the differing ones become template methods (POODR-6.12, POODR-6.13).
- **Callers reading the category field** — detect: the field's name appearing outside its own class — prescribes: the abstraction has already leaked; fix the hierarchy, not the caller (POODR-6.8).
- **Subclass of a concrete class** — detect: `extends A` where `A` is instantiated elsewhere, or where the subclass inherits attributes that are meaningless for it — prescribes: rename `A` to its true specific name, create an abstract parent, promote (POODR-6.4, POODR-6.10, POODR-6.11).
- **Nonsense inherited behaviour** — detect: an instance answering a message with a value that is wrong or not applicable (a mountain bike reporting 23 mm tires and needing tape) — prescribes: the superclass holds concrete specialization; separate abstract from concrete (§6.3).
- **Subclass overriding to disable** — detect: an override that returns nothing, null, or raises "not applicable" — prescribes: the "is-a" test has failed; either the abstraction is wrong or this is not a subclass (POODR-6.3; developed further in Ch 7 §7.2.2).
- **Unimplemented template method** — detect: a superclass sending `this.x()` where `x` is neither implemented nor declared abstract — prescribes: implement it, or implement it to raise with the concrete class name in the message (POODR-6.14).
- **Required `super`** — detect: `super.foo()` in subclasses, especially repeated in the same positions across siblings; a comment saying "subclasses must call super" — prescribes: convert to a hook method the superclass sends (POODR-6.15).
- **Missing-`super` failures** — detect: an instance with unexpectedly null/undefined base state, or a value-returning method whose result is missing the base contribution — prescribes: this is the booby trap; do not add "remember to call super" documentation, remove the requirement (POODR-6.15, §6.5.1).
- **Subclass containing sequencing** — detect: a subclass method that orders operations or depends on when the parent runs — prescribes: move timing control up; the subclass should contribute *what*, not *when* (POODR-6.16).
- **Abstract class with one subclass** — detect: exactly one `extends` of an abstract base — prescribes: collapse it, or wait for the second and third real cases (POODR-6.9).

## POODR Ch7 — Sharing Role Behavior with Modules  `notes/poodr-ch7.md`

- **Class-check-to-pick-a-value** — detect: a conditional in the sender whose branches only set
  one variable, keyed on the receiver's class — prescribes: turn the variable name into a
  message and send it to the receiver (POODR-7.5).
- **Class-check-to-pick-a-message** — detect: `instanceof`/constructor-name branching in a caller
  followed by different method calls — prescribes: define a duck type; every receiver implements
  it; sender sends one message (POODR-7.12).
- **Type/category self-dispatch** — detect: a `type`-ish field consulted inside the class to
  branch its own behaviour — prescribes: abstract supertype + one subtype per value
  (POODR-7.11).
- **Utility class about someone else's object** — detect: `XUtils.somethingAbout(y)`; callers
  importing a service just to interrogate an object they hold — prescribes: move the question
  onto the object; let it delegate inward (POODR-7.6).
- **"Does not implement" override** — detect: an override that raises/returns null/no-ops to opt
  out — prescribes: the abstraction is faulty; shrink it, or abandon inheritance for this case
  (POODR-7.13).
- **Special subclass** — detect: callers type-checking one implementation of an interface, or an
  override with narrower inputs / wider outputs — prescribes: restore substitutability or remove
  it from the hierarchy (POODR-7.14).
- **`super`-required base** — detect: documentation or breakage requiring inheritors to call
  `super` — prescribes: convert to a hook message (POODR-7.16).
- **Deep/wide hierarchy** — detect: three or more levels, or a wide fan-out under an abstract
  base; middle classes nobody can describe — prescribes: flatten; extract roles or compose
  (POODR-7.17, Ch 8).
- **Silent override collision** — detect: a name defined both on the class and in an included
  module, or in two included modules — prescribes: rename, or make the precedence explicit;
  remember the class wins over its modules, and later inclusions win over earlier ones
  (POODR-7.10).
- **Module that sends what it does not define** — detect: a mixin calling a method it never
  declares or defaults — prescribes: implement it in the module, defaulting or raising
  (POODR-7.9).

## POODR Ch8 — Combining Objects with Composition  `notes/poodr-ch8.md`

- **Hierarchy that can't express a combination** — detect: a required type is the intersection of
  two existing siblings (recumbent + mountain) — prescribes: convert the varying dimension to
  composed parts (POODR-8.15, POODR-8.2).
- **Superclass that isn't about its own subject** — detect: after extracting the collection, almost
  nothing remains in the base class — prescribes: it was never an abstraction; make it a composed
  whole (POODR-8.2, POODR-8.4).
- **Assembly knowledge scattered** — detect: the same cluster of collaborators constructed in
  multiple call sites; call sites knowing which parts go with which variant — prescribes:
  PartsFactory-style factory + terse config (POODR-8.8).
- **Duplicated domain default** — detect: the same default value set in both a constructor and a
  builder — prescribes: pick one owner (the factory), delete the other, and route all creation
  through it (POODR-8.9).
- **Anaemic member class** — detect: a class with only a constructor and readers after its policy
  moved to a factory — prescribes: delete it; build a plain attribute bundle that plays the role
  (POODR-8.10).
- **Half-an-Array** — detect: a wrapper that answers some collection messages but not others;
  `wrapper.size`/`.length` undefined; `a + b` returning the base collection type and losing the
  wrapper's methods — prescribes: delegate a deliberate subset plus a traversal protocol
  (`Enumerable`/`Symbol.iterator`), or accept the plain wrapper; never subclass the built-in
  (POODR-8.7).
- **Reaching past the role** — detect: the whole type-checks or depends on the concrete class of a
  part — prescribes: program to the Part role (POODR-8.6).
- **Framework-by-subclassing** — detect: "to use this library, extend our base class" —
  prescribes: offer an interface/role instead; users' objects may already be in a hierarchy
  (POODR-8.12/8.13).
- **Repeated forwarding boilerplate** — detect: identical delegation methods across several
  composed objects — prescribes: acknowledge composition's cost; consider a role module for the
  delegation (Ch 7) rather than abandoning composition (POODR-8.16).
- **Opaque whole** — detect: every class is readable but nobody can describe the end-to-end
  behaviour — prescribes: this is composition's known cost; invest in naming, a coordinating
  object, and documentation of the assembly (POODR-8.16).

## POODR Ch9 — Designing Cost-Effective Tests  `notes/poodr-ch9.md`

- **Painful setup** — detect: the test needs many objects, deep config, or long arrange blocks before it can call anything — prescribes: the object under test expects too much context; reduce its dependencies (§9.1.1).
- **Dragged-in collaborators** — detect: running a unit test executes code in several unrelated classes; a failure message names a class you weren't testing — prescribes: too many dependencies; inject them and isolate the object (§9.1.1, §9.2.3).
- **Hard-to-write test** — detect: you can't figure out how to instantiate or call the thing in isolation — prescribes: the code will be hard to reuse; redesign before testing (§9.1.1).
- **Hidden instantiation** — detect: a method constructs a collaborator inline; the test looks clean but is slow or brittle — prescribes: extract the construction, inject the dependency (§9.2.3).
- **Speculative interface** — detect: a public method with no senders in the application — prescribes: delete it; do not test it (§9.2.1).
- **Test coupled to internals** — detect: the test reads private state or calls unexported helpers; it breaks on every refactoring while proving nothing about correctness — prescribes: rewrite against the public interface (§9.1.2, §9.3.1).
- **Private-method thicket** — detect: an object whose private methods vastly outnumber its public ones, and which you're afraid to leave untested — prescribes: too many responsibilities; extract a new object — but remember the new public interface is exactly as unstable as the old private one (§9.3.2).
- **Over-mocking / asserting the send of a query** — detect: `toHaveBeenCalled` assertions on side-effect-free reads whose results are already asserted — prescribes: delete those assertions; test the caller's return value only (§9.4.1).
- **Duplicated return-value assertions** — detect: a caller's test asserts values produced by a collaborator — prescribes: move the assertion to the collaborator's test; here, assert only the caller's own result (§9.1.2, §9.4.2).
- **Stale double / living the dream** — detect: green suite plus a broken application; a fake whose method names no longer match the real implementation — prescribes: extract a shared role test and run the double through it (§9.2.5, §9.5.2).
- **Invisible role** — detect: several classes share an interface but nothing in the codebase names it; you can't point at a definition — prescribes: write the shared role test; it *is* the definition (§9.2.5, §9.5.1).
- **Class-checking conditional** — detect: `case`/`switch` on a collaborator's class choosing which message to send — prescribes: refactor to a role with one shared message, *then* write tests; refactoring first may be the cheapest path even though it's untested code (§9.5.1).
- **Superclass knowledge in a subclass test** — detect: a subclass test calls or asserts on inherited behavior — prescribes: strip it; the shared interface test already covers it (§9.6.3).
- **Untestable abstract class** — detect: a test hand-builds an abstract instance with nonsense arguments, or can't build one at all — prescribes: define a Liskov-respecting test-only subclass supplying the template-method stubs (§9.6.3).
- **Suite that never runs** — detect: a large, out-of-date test suite nobody executes — prescribes: the tests cost more than they return; write fewer, better-placed tests rather than abandoning testing (§9.1.2).

---

## 99B Ch1 — Rediscovering Simplicity  `notes/99b-ch1.md`

- **Inconsistent conditional style** — detect: two or more conditional idioms (ternary, postfix `if`, nested ternary) inside one method or expression — prescribes: normalise to one form (99B-1.4).
- **Nested ternary** — detect: a ternary in a ternary's branch — prescribes: replace with named branches or a switch (99B-1.5).
- **Duplicated logic with a twist** — detect: the same predicate repeated with a different operand (`n` vs `n-1`) — prescribes: treat as evidence of an unnamed concept; investigate the meaning of the difference before extracting (99B-1.6).
- **Logic embedded in strings** — detect: conditionals/arithmetic inside template literals — prescribes: fill the template by sending messages, once you can name them (99B-1.7).
- **Nameless concept** — detect: a chunk of code whose purpose the reader must reconstruct; you cannot name the extraction you want to make — prescribes: do not extract yet; gather more examples (99B-1.9, 99B-1.13).
- **Named after implementation** — detect: a function whose name restates its literal return value, or encodes a mechanism/vendor/format — prescribes: rename one level up, at the domain concept (99B-1.10).
- **Speculative indirection** — detect: a layer with one implementation; a callback that ignores its parameter; an object that exists only to invoke a function passed to its constructor — prescribes: delete the layer; use a plain method plus a `switch` (99B-1.21, 99B-1.12).
- **Cleverness** — detect: code that produces a "neat trick" reaction or needs prose to explain its control flow — prescribes: rewrite simply; accept the harder task (99B-1.12).
- **Small-methods illusion** — detect: high ABC/branch counts across many trivially small functions; nobody can describe the whole from the parts — prescribes: check whether the decomposition matches real concepts, not just textual duplication (99B-1.14).
- **Premature DRY** — detect: an extraction justified by "it appears twice"; single-call-site helpers created during a refactor pass — prescribes: inline it back and wait for more examples (99B-1.11, 99B-1.13).
- **Domain-opacity** — detect: you cannot answer the four domain questions by reading — prescribes: restructure so the variants and their relationships are visible (99B-1.15).

## 99B Ch2 — Test Driving Shameless Green  `notes/99b-ch2.md`

- **Echo-chamber assertion** — detect: the expected side of an assertion calls into the system under test, or reimplements its algorithm — prescribes: replace with a hard-coded literal expectation (99B-2.28, 99B-2.30).
- **Dynamically generated expectations** — detect: `expected` built with a loop, `map`, template helper, or shared builder — prescribes: write the value down (99B-2.30, 99B-2.31).
- **Test coupled to internals** — detect: a test naming a private method, internal constant, or a second method of the same object — prescribes: assert on observable output only (99B-2.27).
- **Passing suite over broken code** — detect: you can construct a plausible wrong implementation that still passes — prescribes: the tests under-specify; add literal expectations that pin the real behaviour (99B-2.28).
- **Untested method** — detect: production code added without a driving test (`song`); coverage only at range endpoints; ordering never asserted — prescribes: tighten before shipping (99B-2.32).
- **Conditional-per-example growth** — detect: each new test adds another equality branch producing near-identical output — prescribes: separate what varies from what doesn't, then generalise (99B-2.10, 99B-2.11).
- **Inline logic in a string/expression to dodge a duplicate case** — detect: a conditional embedded in a template literal added to avoid writing a second concrete case — prescribes: write the duplicate case out; wait for information (99B-2.12, 99B-2.15).
- **Suddenly-invented helper** — detect: a utility named with difficulty, serving one call site, born during a refactor — prescribes: delete it; count your independent examples (99B-2.16).
- **Copied example** — detect: duplication whose source is your own code for the same concept — prescribes: delegate instead; the copy supplies no information and hides a responsibility (99B-2.17, 99B-2.18).
- **`if`/`else if` chain of literal equality tests** — detect: every condition is `x === literal` — prescribes: switch to `switch` to signal sameness (99B-2.22).
- **Positional-argument ambiguity** — detect: two same-typed parameters named `a`, `b` — prescribes: decide and encode semantics in the names (99B-2.23).
- **Knowledge-heavy call site** — detect: every caller passes the same magic constants — prescribes: provide an intention-revealing method that owns them (99B-2.25, 99B-2.26).

## 99B Ch3 — Unearthing Concepts  `notes/99b-ch3.md`

- **Switch Statements** — detect: a `case`/`switch` (or `if/else` chain) selecting behaviour on a value; branch count grows when requirements arrive — prescribes: extract the per-branch differences into named messages until the branches are identical, then delete the conditional (this is the whole arc of Ch3–Ch4).
- **Duplicated Code** — detect: the same or near-same lines appearing in two or more branches/methods — prescribes: abstract away the duplication via the Flocking Rules; attacked first here because it is the most straightforward of the smells present.
- **Conditionals breeding** — detect: implementing one requirement adds two or more branches (six-pack added both a `6` and a `7` branch) — prescribes: stop adding branches; refactor to openness first.
- **Large Class** — detect: a class doing too much — prescribes: divide one class into several. (Named as a familiar example; not exercised here.)
- **Divergent Change** — named in §3.3 as a smell most readers can guess; not defined in this chapter.
- **Feature Envy**, **Primitive Obsession**, **Inappropriate Intimacy**, **Shotgun Surgery** — named in §3.3 as smells worth being able to recognise and match to curative refactorings; definitions deferred to Fowler.
- **Tests coupled to implementation** — detect: a behaviour-preserving rearrangement makes tests fail; the failing assertions are about *how* a method works rather than what it outputs — prescribes: stop the refactoring, improve the tests to assert on observable behaviour, return to green, then restart the refactoring.
- **Naming after implementation** — detect: the extracted method's name is one of the concrete values it returns (`bottle`), or names a mechanism (`pluralize`) — prescribes: rename one level of abstraction up, in domain language.
- **Over-abstract naming** — detect: candidate name is `Unit`, `Thing`, or similar; it is many levels above the instances and is not a word the customer uses — prescribes: pick a name on the continuum between the concrete value and the too-general word, taken from the domain.

## 99B Ch4 — Practicing Horizontal Refactoring  `notes/99b-ch4.md`

- **Inconsistent return types (Liskov violation)** — detect: a call site converts, coerces, `typeof`-checks, or branches on a return value; a function's return type is a union of unrelated shapes — prescribes: move the normalisation into the receiver so every branch returns the same contract; delete the repair from all senders.
- **Sender knows too much** — detect: a caller encodes knowledge about which types the callee may return and how to fix them — prescribes: each such piece of knowledge is a dependency; make the receiver trustworthy so the caller can know less.
- **Shape divergence among siblings** — detect: one method extracted from the same conditional has more branches than its peers, or a different parameter list — prescribes: stop; re-examine whether you have the right abstraction (this is what exposed `successor`).
- **Out-of-domain test value** — detect: a conditional testing a value the domain cannot produce (-1 beers) — prescribes: the concept is wrong; find the missing abstraction.
- **Correct by accident** — detect: an argument outside the valid range that produces the right answer only because it falls through to a default branch — prescribes: replace the expression with the abstraction that actually owns the meaning.
- **Conflated responsibilities** — detect: a method's conditional tests values from two different domains; describing it requires "and" — prescribes: split into two single-responsibility methods.
- **Name that fits only one call site** — detect: the name makes sense where it is used now but is nonsense at a second, legitimate use (`remainder` at the start of a verse) — prescribes: rename from responsibility, not from position or usage.
- **Overreaching abstraction** — detect: adding a special case to an existing method to make one new call site work — prescribes: ask what the method's responsibility is; the special case usually belongs to an unnamed second concept.
- **Inline duplication of a named concept** — detect: an expression appearing inline that duplicates what an already-extracted method computes (`number - 1` beside `successor(number)`) — prescribes: replace every occurrence.
- **Refactoring under red** — detect: continuing to edit after a big step turned the tests red — prescribes: undo to green; resume smaller steps.
- **Naming paralysis** — detect: more than ~10 minutes on one name with no convergence — prescribes: timebox, placeholder, or name guru; keep the refactoring moving.

## 99B Ch5 — Separating Responsibilities  `notes/99b-ch5.md`

- **Primitive Obsession** — detect: a primitive parameter threaded through many methods, each of which branches on specific literal values of it; nine-question votes clustering — prescribes: Extract Class (P3).
- **Same-shaped methods** — detect: Squint Test shows identical indentation profile across several methods; each is one two-branch conditional returning a literal — prescribes: group them; they belong together in the extracted class.
- **Non-essential variation** — detect: logically identical methods written as `if/else`, guard clause, and ternary — prescribes: normalize the form before analyzing.
- **One name, two concepts** — detect: a parameter name reused where the meaning differs (verse number vs. bottle number); a method invoked twice in one expression on two different values — prescribes: rename, then re-answer question 2.
- **Behavior-supplying conditional** — detect: `if (arg === LITERAL)` inside a method, branches returning values — prescribes: replace the primitive with a smarter object and forward the message (Ch 6 then replaces the remaining conditional with polymorphism).
- **Data-dumb dependency** — detect: a method depends more on its argument than on `this` (question 9) — prescribes: move the behavior onto the argument's class.
- **Temporary Field / Temporary Variable** — detect: a local holding a constructed collaborator — prescribes: tolerate when method-scoped and self-invalidating; distrust when instance-scoped.
- **Liskov violation via return type** — detect: a transformer method returning a different type than its receiver; callers that immediately convert the result — prescribes: make it return its own type (executed in Ch 6, §6.4).
- **Unexamined performance objection** — detect: an argument against object creation or immutability with no profile data — prescribes: write the simple version, measure, then optimize narrowly.

## 99B Ch6 — Achieving Openness  `notes/99b-ch6.md`

- **Data Clump** — detect: the same two or three expressions adjacent in three or more places — prescribes: name the concept; extract a class, or (small case) add a well-named method.
- **Switch Statement** — detect: multiple methods on one class each consisting of a conditional testing the same field against literals — prescribes: Replace Conditional with Polymorphism (P1) or State/Strategy.
- **Value fixation** — detect: line the conditionals up; the literals tested are the missing classes — prescribes: one subclass per literal.
- **Blank line inside a method** — detect: a topic break mid-method — prescribes: note the extra responsibility; split when convenient.
- **Concrete class name outside the factory** — detect: `new SomeConcrete(...)` or a class-selecting conditional at a call site once a factory exists — prescribes: route through the factory.
- **Wrapping a transformer's result** — detect: `Factory.for(x.successor)` — prescribes: make `successor` return the role (P3), then inline the temp.
- **Type check before sending a message** — detect: `instanceof` / capability probe deciding what to send — prescribes: polymorphism; the underlying cause of every such check is insufficient polymorphism. (Probing "does it respond to this message?" instead of checking type shrinks the conditional but does not fix the problem.)
- **Unchanged failure output after a change** — detect: identical diff before and after — prescribes: check whether the new class is reachable (the factory).
- **Presentation override standing in for domain override** — detect: a subclass overriding only `toString`/`format` while inheriting the accessors it contradicts — prescribes: override the domain concepts instead.

## 99B Ch7 — Manufacturing Intelligence  `notes/99b-ch7.md`

- **Factory edited for every new variant** — detect: the factory appears in most feature commits; a hard-coded `case`/list that gains a line per class — prescribes: consider opening it (99B-7.5), but only if the edit rate is genuinely high.
- **Sender knows variant names** — detect: a consumer that imports or names two or more sibling implementations, or `switch`es on a kind/type field — prescribes: extract the selection into a factory (99B-7.2) and give the consumer only the role's API.
- **Unfindable class** — detect: a live class whose name never appears as a literal anywhere outside its own definition; text search returns only the definition — prescribes: the dynamic-lookup cost (99B-7.6/7.7); either make the reference explicit or add a registration site that *does* name it, plus a test that proves it can be manufactured.
- **Exception as the common path** — detect: `try/catch` where the catch branch is taken for ordinary inputs — prescribes: convert to a table lookup with a default (99B-7.10/7.11).
- **Silent convention miss** — detect: discovery code with a match filter and no failure branch; a new variant that "does nothing" instead of erroring — prescribes: fail loudly (99B-7.9), and add a test that asserts the new variant is discoverable.
- **Unreachable candidate after a catch-all** — detect: an always-true predicate positioned before other candidates in a first-match search — prescribes: pin the default to the end and test that each candidate is reachable (99B-7.13).
- **Overlapping predicates** — detect: two candidates whose `handles?`-style conditions can both be true — prescribes: decide explicitly between first-match and collect-all-with-priority (99B-7.13).
- **Choosing logic that reaches into a variant** — detect: a factory condition that duplicates or inspects internals of the class it selects; factory and variant always change together — prescribes: disperse the choosing logic into the variant (99B-7.12).
- **Behavior inside a factory branch** — detect: a factory branch that returns a value rather than an object, or formats/computes anything — prescribes: the factory has taken on the chosen's job (99B-7.3); move the behavior into the variant.
- **Alternating topics** — detect: rapid topic (syntax-colour) alternation within a method — prescribes: procedural code; fine if small, isolated, and stable, otherwise convert to objects (99B-7.17/7.18).

## 99B Ch8 — Developing a Programming Aesthetic  `notes/99b-ch8.md`

- **Blank line in a method** — detect: a blank line inside a method body — prescribes: read it as a topic change and a probable SRP violation; look for a responsibility to extract, but do not act without a requirement or a converging second symptom (99B-8.5, 99B-8.4).
- **"and" in the description** — detect: the one-sentence description of a method needs "and" — prescribes: the method does two things; note it, weigh it against the cost of extra indirection (99B-8.6).
- **Switch Statement (real or imagined)** — detect: a conditional whose branches are unrelated bodies of behavior — prescribes: Extract Class per branch (99B-8.8).
- **Long Function** — detect: length driven by a conditional — prescribes: ignore it; cure the underlying Switch Statement and the length goes with it (8.2).
- **Redundant argument echo** — detect: an argument passed to a method on an object that was already constructed with that same value — prescribes: wishful thinking; ask what the sender actually wants and rename the message (99B-8.12).
- **Hard-coded collaborator class name** — detect: a concrete class named inside a method body — prescribes: separate abstraction from concretion, name the role, inject with a default (99B-8.13, 99B-8.14, 99B-8.15).
- **Message chain / Demeter violation** — detect: a message sent to the result of a message where the result has a *different* API from the receiver — prescribes: forward the hops, then rename the forwarded message from the sender's point of view (99B-8.18, 99B-8.20). Note the non-violating case: chains whose intermediate results all share one API.
- **Traversal-path method name** — detect: a name that concatenates collaborator types and messages (`durabilityOfPreferredToyOfPet`) — prescribes: the missing abstraction has not been named; rename to what the sender wants (99B-8.19, 99B-8.20).
- **Stubs inside stubs / increasingly distant test setup** — detect: test setup that must build a chain of objects, or stub an object whose stub must return another stub — prescribes: the object under test is too tightly coupled; testing is the first form of reuse, so an object that is hard to test is warning you it will be hard to reuse (8.6.1, 8.7).
- **Injected object messaged twice to reach the real question** — detect: `injected.build(x).ask()` — prescribes: inject the thing you want to talk to; if you cannot, teach the injected object to answer directly (99B-8.21, 99B-8.22).
- **Parameter used only to be converted** — detect: a method's single reference to a parameter converts it into something else — prescribes: whoever supplies the raw value can supply the object; push creation outward (99B-8.24).
- **Domain behavior on the class/static side** — detect: static methods holding logic rather than constructing — prescribes: move to instances; class methods resist refactoring (99B-8.23).
- **Original tests passing while the design drifts** — detect: only the outermost class has tests; extracted classes have none — prescribes: the tests give regression safety but no design feedback; the extracted classes need their own tests (8.7).

## 99B Ch9 — Reaping the Benefits of Design  `notes/99b-ch9.md`

- **Unit test that grew into an integration test** — detect: a test file named for class A whose assertions encode the behavior of extracted classes B, C, D; test count that never changed while the class count grew — prescribes: redistribute tests to the owners of the behavior (99B-9.9) via copy/repoint/delete (99B-9.10), then fill the API gaps left behind (99B-9.14).
- **Circular test** — detect: the assertion is a transcription of the method body; both would change with the same keystrokes — prescribes: delete it; confirm coverage from the enclosing unit by breaking the code (99B-9.4, 99B-9.6).
- **Wall-of-text expectation** — detect: an expectation dozens or hundreds of lines long; you cannot see the assertion — prescribes: this is a coupling report, not a testing problem. Find the hard-coded value that forces the size and inject it (99B-9.19, 99B-9.20); then use a fake for the remaining noise (99B-9.17).
- **Test expectations written in a collaborator's domain language** — detect: `CountdownSong`'s tests full of beer lyrics — prescribes: introduce a fake role player whose output is trivially readable, and inject it.
- **Invisible injection point** — detect: a constructor parameter that every test and every caller leaves at its default, so readers cannot tell it can vary — prescribes: exercise it in the tests with a fake, then remove the default (99B-9.17, 99B-9.22).
- **Relic default** — detect: a default parameter value that only makes sense in the historical context the class came from (a concrete collaborator class, a magic count) — prescribes: require it, or default to a value that signals capability (99B-9.22, 99B-9.23).
- **Name that constricts** — detect: a class whose name mentions a domain noun absent from its body; leftover magic constants that feel "reasonable" only because of the name — prescribes: rename to what it is, specifically (99B-9.15); watch which relics become intolerable afterward.
- **Pattern name in a class name** — detect: `…Decorator`, `…Factory`, `…Manager` in production code — prescribes: keep searching for the domain concept (99B-9.16). Tolerated in test-support code (99B-9.18).
- **Vague test names** — detect: `test_the_first_verse`, `another`, `works`; names that give no hint that a rule exists — prescribes: rename to state the rule and which bound this case pins (99B-9.11).
- **Redundant test family** — detect: multiple tests asserting one proposition with different data, with no principled stopping rule — prescribes: keep one, delete the rest (99B-9.13).
- **Incomplete special-case enumeration** — detect: a naming scheme implying every special case has a test, while newer special cases only appear inside a big end-to-end test — prescribes: add the missing per-case tests (99B-9.12).
- **Unverified duck type** — detect: an injected collaborator whose API is agreed only verbally; a fake whose interface has drifted from the production role player — prescribes: shared role test included into every player's test, fakes included (99B-9.24).
- **Unexplained test data** — detect: numbers a reader might over-interpret as meaningful — prescribes: switch to primes or an obviously outsized value (99B-9.27).
- **Test that is hard to write / needs lots of setup / can't tell a satisfying story** — detect: all three named explicitly in the summary — prescribes: something is wrong with the design. Listen. Fix now, because it is cheaper than later.
