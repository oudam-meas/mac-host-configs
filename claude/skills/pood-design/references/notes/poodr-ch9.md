# POODR Ch9 — Designing Cost-Effective Tests
Source: chapters/poodr-ch9.txt

> Agent-facing knowledge base. Rules are stated so they can be applied to code the book never saw.
> "(inference)" marks anything not directly asserted in the chapter.

---

## Thesis

Changeable code rests on a three-legged stool: object-oriented design, refactoring skill, and high-value tests. Tests are what let you refactor without fear; refactoring is how you move from one design to the next; design is what makes the moves cheap.

The purpose of tests is **cost reduction**, not bug-finding, documentation, or design-by-TDD — those are proxies. If writing, maintaining, and running the tests costs more than the bugs, docs, and design they buy, the tests are not worth writing. The chapter's answer to expensive tests is never "stop testing"; it is "get better at testing," which means knowing *what*, *when*, *how*, and *whom* to test.

The central design move: treat every object as a black box (a space capsule — §9.1.2), and test only the messages that pierce its boundary. Couple tests to public interfaces, which are stable; never to internals, which are not. Most programmers write too many tests; the safest way to write fewer is to **test everything once, in the proper place**.

A second, load-bearing claim: **tests expose design flaws**. Painful setup means the object expects too much context. Dragging other objects into a unit test means too many dependencies. Hard-to-write tests mean the code will be hard to reuse. But the implication runs one way only — costly tests do *not* prove the application is badly designed; you can write bad tests for good code. Both the app and the tests must be well designed for tests to lower cost.

Nuance the chapter is explicit about (§9.2.5, end): **testing does not by itself improve design.** Nothing about writing a test forces you to inject the dependency. Bad coupling doesn't make tests impossible, it just makes them expensive. Removing the coupling is your job, and depends on design knowledge, not on the act of testing.

---

## Section map

| § | Title | What it settles |
|---|---|---|
| 9.1 | Intentional Testing | Why test at all; cost as the true metric |
| 9.1.1 | Knowing Your Intentions | Five benefits: find bugs, document, defer design decisions, support abstractions, expose design flaws |
| 9.1.2 | Knowing What to Test | Black-box framing; the message-origin taxonomy and its three prescriptions |
| 9.1.3 | Knowing When to Test | Test-first "whenever it makes sense"; novices vs. experienced designers; spikes |
| 9.1.4 | Knowing How to Test | Framework choice; TDD/BDD as a continuum; object-under-test vs. everything else; viewpoint along the object's edges |
| 9.2 | Testing Incoming Messages | Assert on return values of the public interface |
| 9.2.1 | Deleting Unused Interfaces | Incoming message with no dependents → delete, don't test |
| 9.2.2 | Proving the Public Interface | Assert correct return value in every possible situation |
| 9.2.3 | Isolating the Object under Test | Hidden instantiation couples the test; inject instead |
| 9.2.4 | Injecting Dependencies Using Classes | Real collaborators make tests break when they should |
| 9.2.5 | Injecting Dependencies as Roles | Doubles; the "living the dream" false positive; roles are invisible |
| 9.3 | Testing Private Methods | Messages to self |
| 9.3.1 | Ignoring Private Methods during Tests | Redundant, unstable, misleading |
| 9.3.2 | Removing Private Methods from the Class under Test | Extract-to-new-object, and why it isn't a magic fix |
| 9.3.3 | Choosing to Test a Private Method | The licensed exception |
| 9.4 | Testing Outgoing Messages | Queries vs. commands |
| 9.4.1 | Ignoring Query Messages | Side-effect-free outgoing messages get no test |
| 9.4.2 | Proving Command Messages | Mocks; expectation-of-send as a test of behavior |
| 9.5 | Testing Duck Types | Shared role tests |
| 9.5.1 | Testing Roles | Shared interface-test module; both sides (receiver + sender) |
| 9.5.2 | Using Role Tests to Validate Doubles | Run the role test against the double |
| 9.6 | Testing Inherited Code | Liskov, abstract superclasses, specializations |
| 9.6.1 | Specifying the Inherited Interface | Shared interface test for the whole hierarchy |
| 9.6.2 | Specifying Subclass Responsibilities | Shared subclass test + superclass enforcement test |
| 9.6.3 | Testing Unique Behavior | Concrete subclass specializations; the stand-in-subclass technique for abstract superclasses |
| 9.7 | Summary | Loose coupling, everything once, in the right place |

---

## Rules

### POODR-9.1 Judge tests by cost, not by ideology
- **Rule:** Evaluate a test (or a testing practice) by whether it lowers total cost — writing + maintaining + running + the bugs/docs/design it buys. If a test costs more than it returns, that test is wrong; fix or delete it. The remedy for expensive tests is better tests, never fewer principles.
- **Rationale:** Testing and design share one purpose: reduce cost. Benefits like "finds bugs" and "documents the code" are proxies for that goal, not the goal.
- **Trigger:** Someone proposes a coverage threshold, a "test everything" mandate, or (opposite) abandoning tests because "they slow us down." Also: a suite that exists but nobody runs.
- **Counter-indication:** Not a license to skip testing. "Poorly-designed code without tests is just legacy code that can't be tested" (§9.1.3, paraphrased closely). Don't use an inflated self-assessment as an excuse; err toward test-first.
- **Locator:** §9.1, §9.1.3

### POODR-9.2 Write fewer tests: everything once, in the proper place
- **Rule:** Before adding a test, ask whether this behavior is already proven somewhere. Duplicated assertions across test files are a defect. Every behavior gets exactly one owning test location — the object whose public interface it is.
- **Rationale:** Duplication in tests costs the same as duplication in code: one application change forces many test changes. Putting a test in the right place guarantees it changes only when it must.
- **Trigger:** The same assertion (or a near-identical one on a returned value) appears in the tests of two different modules. A test of A asserts on the result of a call into B.
- **Counter-indication:** Shared *role/contract* tests (POODR-9.16) are deliberately run against many objects — that is one test definition, executed many times, not duplication.
- **Locator:** §9.1.2, §9.4.1, §9.7

### POODR-9.3 Test the object as a black box; couple only to the public interface
- **Rule:** Position the test at the edges of the object under test, seeing only messages that come in and go out. Never reach into internals, private state, or implementation detail. The test must know a lot about the object under test and as little as possible about everything else.
- **Rationale:** A test is just another application object that uses a class; the more it couples, the more it is forced to change. The public interface is the most stable thing about any object, so it is the only safe coupling point.
- **Trigger:** A test reads a private field, calls a non-exported function, spies on an internal helper, asserts on the shape of an intermediate value, or must be rewritten every time the implementation is refactored.
- **Counter-indication:** §9.3.3's licensed exception for deliberately-unstable private code.
- **Locator:** §9.1.2, §9.1.4

### POODR-9.4 Classify every message before deciding whether to test it
- **Rule:** For the object under test, enumerate its messages and place each in the grid: incoming / sent-to-self / outgoing-query / outgoing-command. The cell determines the test (see **The message-origin grid**). Do not decide test-by-test intuitively.
- **Rationale:** The taxonomy is what produces a minimal, non-duplicative, refactor-tolerant suite. Once each message is classified, the correct test (or the correct absence of a test) follows mechanically.
- **Trigger:** Any "should I test this?" question. Any test-plan or test-review task.
- **Locator:** §9.1.2

### POODR-9.5 Assert state only for messages in your own public interface
- **Rule:** Make assertions about return values only for incoming messages — messages the object under test receives. Prove the message returns the correct value in *every possible situation*.
- **Rationale:** An outgoing message is some other object's incoming message; that object's tests own its return value. Asserting on it from the sender duplicates a test and raises maintenance cost.
- **Trigger:** A test of A asserts a value that was actually computed by B. A test file for a caller contains assertions describing a collaborator's behavior.
- **Counter-indication:** Integration/acceptance tests deliberately span objects (inference: the chapter's rules are for unit-level tests of a single object under test).
- **Locator:** §9.1.2, §9.2.2, §9.4.2

### POODR-9.6 Delete incoming messages that have no dependents; do not test them
- **Rule:** If you tabulate the object's incoming messages and one has no senders anywhere, it isn't really incoming — it's speculative. Delete it. Do not write a test for it.
- **Rationale:** Unused code is negative cash flow: it adds testing and maintenance burden and provides zero value. Version control makes deletion recoverable, so the risk is near zero.
- **Trigger:** An exported function with no call sites; a public method only referenced by its own test; a "we might need this later" API.
- **Counter-indication:** Genuine published/library API consumed outside the repo (inference — the chapter's frame is a single application whose senders you can enumerate).
- **Locator:** §9.2.1

### POODR-9.7 Isolate the object under test; hidden instantiation is a design failure
- **Rule:** If testing X runs code in Y because X constructs Y internally, fix X — inject the dependency — rather than accepting the entangled test.
- **Rationale:** Tests run fastest when they execute the least code, and the volume of foreign code a test invokes is a direct readout of your design. Coupling hidden inside the class is invisible in the test but still costs you: slow runs, misleading failures far from the code under test, cascading breakage. Tests are the first reuse of code, so this is a preview of the application's future.
- **Trigger:** A unit test transitively boots a database, HTTP client, config loader, clock, or a graph of unrelated objects. A test fails with an error thrown inside a class you weren't testing. Setup is painful or requires large context.
- **Counter-indication:** If the collaborator is cheap and the role has exactly one player, injecting the real thing is fine and often better (POODR-9.9).
- **Locator:** §9.2.3, §9.1.1 ("Exposing Design Flaws")

### POODR-9.8 Think of injected collaborators as role players, not as classes
- **Rule:** Name the role the collaborator plays (e.g. `Diameterizable`) and reason about the injection in terms of that role. The typed characters may be identical; the meaning is not.
- **Rationale:** Freeing yourself from the class opens options — which of many players to inject, whether to build an idealized double, whether the player even exists yet. Dependency injection exists because roles are expected to be *more stable* than the classes that play them.
- **Trigger:** Reviewing a constructor parameter or a test's setup; deciding what to pass in.
- **Counter-indication:** The chapter's own caution: when a role has exactly one player, the boundary blurs, and the role's interface can turn out to be *less* stable than the class — as in the `diameter` → `width` rename, where the class stayed right and the interface changed.
- **Locator:** §9.2.5

### POODR-9.9 Inject the real collaborator when the role has one cheap player
- **Rule:** When the application can only be written one way — one implementation of the role, cheap to construct — inject the real object in tests. Mirroring the application arrangement is often the most effective test.
- **Rationale:** Using the same collaborators at test time as at runtime means **tests always break when they should**. Such a test fails correctly whether the concretion (the class name) or the abstraction (the method name) changes.
- **Trigger:** One implementation exists, construction is fast and side-effect-free, and no BDD-style not-yet-written collaborator is involved.
- **Counter-indication:** Many players of the role (which one is intention-revealing?); expensive players (slow tests); the player doesn't exist yet (BDD outside-in). Any of these push you toward a double — *plus* the role test of POODR-9.17.
- **Locator:** §9.2.4, §9.2.5

### POODR-9.10 Ignore messages sent to self; do not test private methods
- **Rule:** Private methods are invisible outside the black box and need no tests. Bugs in them are always surfaced by the public-interface tests that call them.
- **Rationale:** Three reasons, all cost. (1) Redundant — the public tests already exercise them. (2) Unstable — private code changes often, so the tests are forced to change too. (3) Misleading — tests are documentation, and documenting a private method invites others to depend on it and break encapsulation.
- **Trigger:** A test imports a non-exported symbol, uses `// @ts-expect-error` or a cast to reach a `private` member, or a test name mentions a helper the outside world can't call.
- **Counter-indication:** POODR-9.12.
- **Locator:** §9.3, §9.3.1

### POODR-9.11 Many private methods is a responsibility smell — extract, but don't expect magic
- **Rule:** An object with so many private methods that you're afraid to leave them untested has too many responsibilities. Extract them into a new object where they become the public interface.
- **Rationale:** The extracted methods form the core responsibility of the new object; a public interface is (theoretically) stable and therefore safe to depend on.
- **Trigger:** A class where private methods vastly outnumber public ones; a "helpers" region growing inside a class.
- **Counter-indication:** The chapter is explicit that this is where theory and practice part ways: **the new public interface is exactly as stable as the old private one was.** Methods don't become reliable by being moved. Coupling to unstable methods is costly whether they're labelled public or private. So extract for responsibility reasons, not to legitimize testing unstable code.
- **Locator:** §9.3.2

### POODR-9.12 The licensed exception: test a private method that is deliberately, temporarily ugly
- **Rule:** When you have intentionally hidden a mess behind a private method to defer a design decision, it is defensible to test that private method — accepting that these tests are costly and will change in lock-step with the code.
- **Rationale:** Not for correctness (the public tests already catch breakage) but for **error locality**: failures point directly at the offending private code, lowering the barrier to refactoring it. Lowering that barrier matters because refactoring out of the mess is the whole plan. As the design clarifies, the methods stabilize, the tests' value drops, and eventually the code is extracted and made public.
- **Trigger:** A private method that is admittedly a hack, changes constantly, is the site of repeated bugs, and whose failures currently surface as confusing public-test errors.
- **Counter-indication:** Default is strongly against. Canonical statement: "Never write them, and if you do, never ever test them, unless of course it makes sense to do so" (§9.3.3). Be biased against; don't fear it when it genuinely helps.
- **Locator:** §9.3.3

### POODR-9.13 Never test outgoing query messages
- **Rule:** If an outgoing message has no side effects and matters only to its sender, do not assert that it was sent, do not spy on it, do not count calls. Test only that the *sending* method returns the right result.
- **Rationale:** Its consequences are hidden inside the sender; no other part of the application depends on the send. Its correctness is already proven by the receiver's own incoming-message tests. Asserting it here duplicates a test and welds the test to an implementation choice.
- **Trigger:** `expect(mockDep.getX).toHaveBeenCalled()` where `getX` is a pure read and the test already asserts the caller's return value. Over-mocking generally.
- **Counter-indication:** None as stated. (inference: if a query is *expensive* and the requirement is "call it at most once / cache it", the caching behavior is itself a requirement — but note the chapter would treat that as testing the caller's observable behavior, not the send.)
- **Locator:** §9.4, §9.4.1

### POODR-9.14 Prove that outgoing command messages get sent — with a mock, and nothing more
- **Rule:** When an outgoing message has side effects other parts of the application depend on (a write, a save, a notification to an observer), the sender is responsible for proving it sends the message. Set an expectation on a mock, trigger the behavior, verify. Assert on the message name and its arguments — and on the number of times, when that matters. Do **not** assert on what the receiver returns or does.
- **Rationale:** This is a **test of behavior**, not of state. The receiver's tests own its return value; duplicating that here raises costs. A mock configured to do literally nothing and still leave the sender working is proof that the sender's only responsibility is the send.
- **Trigger:** The object notifies an observer, persists something, publishes an event, writes a file, enqueues a job.
- **Counter-indication:** Configure a mock's return value only when the test can't otherwise run — return values from mocks are beside the point, not the assertion.
- **Locator:** §9.4.2

### POODR-9.15 A mock is not a stub, and the distinction is prescriptive
- **Rule:** Keep the two roles separate. A **stub/double** supplies a canned answer so the object under test can run (used for incoming/query dependencies). A **mock** carries an expectation that a message will be sent (used only for outgoing commands). Do not call a stub a mock, and do not set send-expectations on stubs.
- **Rationale:** The categories map exactly onto the message-origin grid; blurring them is how suites drift into over-mocking and start asserting implementation.
- **Trigger:** A single test-double object that both returns canned values *and* carries call assertions on unrelated methods; a test file where every collaborator method is asserted-called.
- **Locator:** §9.2.5 ("DiameterDouble is not a mock"), §9.4.2

### POODR-9.16 Write one shareable role test and run it against every player
- **Rule:** When several classes play a role (duck type), write the role's interface test **once**, in a shareable form, and include it in the test of every player. The shared test proves each player responds to the role's interface.
- **Rationale:** The role is otherwise invisible — there is no place in the code you can point at and say "this defines the role." The shared test makes the role visible, serves as its documentation, raises confidence that a new player is a good citizen, and prevents accidental regression. This test exercises an *incoming* message, so it belongs with each receiver's tests.
- **Trigger:** Two or more classes implement the same conceptual interface without a shared declaration; a `switch`/`case` on class or type (which is the antipattern the role refactoring replaces); a new class being added to an existing polymorphic collection.
- **Counter-indication:** If the role has exactly one player, keep its test inline in that class's test; extract to a shared module only when a second player arrives (as the chapter does for `Preparable`/`Trip`).
- **Locator:** §9.5.1

### POODR-9.17 Test the double against the same role test as the real players
- **Rule:** A test double is a role player. Give it its own test class that includes the role's shared interface test.
- **Rationale:** This closes the "living the dream" hole. When a role's interface changes, *all* players must adopt it — and the ones built for tests are precisely the ones everyone forgets. A stale double lets a test pass while the application is provably broken. Once doubles are held to the role test, you can stub without fear: the double's test fails first, you fix the double, and *then* the real test fails, pointing straight at the offending line in the application.
- **Trigger:** Any hand-written fake, stub object, or `vi.fn()`-based fake standing in for an interface with more than one implementation; a green suite alongside a broken app; a mock/stub whose method names haven't changed in a long time while the real collaborator's have.
- **Counter-indication:** None stated. It is the chapter's answer to "mocks make brittle tests" — the fault is the programmer's, not the tool's.
- **Locator:** §9.2.5 ("Living the Dream"), §9.5.2

### POODR-9.18 Test both sides of a role: receivers implement it, senders send it
- **Rule:** Proving all players implement the role is only half the job. Also prove the collaborating object sends the role message correctly — via a mock expectation on the sender's test.
- **Rationale:** Incoming and outgoing messages go hand in hand; a correct receiver and a sender using the wrong message name still yield a broken application.
- **Trigger:** A role test module exists but no test exercises the code that consumes the role.
- **Locator:** §9.5.1

### POODR-9.19 Roles need explicit tests because roles are virtual
- **Rule:** In a dynamically typed language the compiler cannot enforce a role, so you must write the role test yourself. That is the price of dynamic typing.
- **Rationale:** If you doubt that human communication will keep all players of a role in sync, write the tests. Roles otherwise exist only in your head.
- **Trigger:** Any duck type in a language without compile-time interface checking.
- **Counter-indication:** In a statically typed language you can lean on the compiler for the *shape* of the interface. (See **TypeScript translation notes** — this materially changes which of these tests you still need.)
- **Locator:** §9.5.2 (closing)

### POODR-9.20 Prove Liskov with a shared hierarchy-interface test
- **Rule:** For an inheritance hierarchy, write one shared test that articulates the common contract (the messages every member must answer) and include it in the superclass's test *and* every subclass's test.
- **Rationale:** Liskov says subtypes must be substitutable for their supertypes; violations produce objects that don't behave as expected. The cheapest proof that every object honors the contract is one shared test everyone runs. It documents "what it means to be a Bicycle," works for every future subclass, and prevents accidental regression.
- **Trigger:** Any class hierarchy or abstract base; a new subclass being added; a suspicion that one subclass throws where others return.
- **Locator:** §9.6.1

### POODR-9.21 Write a second shared test for subclass responsibilities
- **Rule:** Keep the "acts like a Bicycle" test (interface) separate from the "acts like a subclass of Bicycle" test (obligations the abstract superclass imposes). Every subclass includes both.
- **Rationale:** The subclass test codifies the hook/template methods. It does not force a subclass to *implement* them — inheriting a default is fine; it proves the subclass hasn't done anything so crazy that the message fails. The one method that must be specialized shows up automatically, because the superclass implementation raises, so the shared test fails until the subclass overrides it. Together, the two modules mean newcomers don't have to read the superclass to discover requirements — they include the tests and are told.
- **Trigger:** A template-method superclass with hooks; a new subclass; onboarding a developer onto a hierarchy.
- **Locator:** §9.6.2 ("Confirming Subclass Behavior")

### POODR-9.22 Test superclass enforcement in the superclass's test
- **Rule:** The requirement is on subclasses, but the *enforcement* (raising `NotImplementedError` for an unimplemented template method) lives in the superclass — so that test goes directly in the superclass's test file, not in a shared module.
- **Rationale:** Test behavior where it is implemented. Test-placement follows responsibility.
- **Trigger:** An abstract base method that throws "must implement".
- **Locator:** §9.6.2 ("Confirming Superclass Enforcement")

### POODR-9.23 Make an abstract superclass testable with a stand-in subclass
- **Rule:** To test behavior unique to an abstract superclass, define a test-only subclass (a "BikeDouble") that supplies the concrete specializations the template methods expect, and run the superclass's own tests against an instance of it.
- **Rationale:** Instantiating an abstract class ranges from difficult to impossible, and even when possible the instance may lack the behavior the test needs. Because the superclass acquires specializations via template methods, the stand-in only has to stub those hooks. Liskov is what makes this legitimate — as long as the stand-in doesn't violate Liskov, it is a valid instance for any test.
- **Trigger:** Testing behavior in an abstract class, base class, or mixin that only makes sense once a subclass fills in hooks; a test that must awkwardly hand-construct an abstract instance with nonsense arguments.
- **Counter-indication:** Where the abstract class's creation protocol happens to permit a direct instance (Bicycle with an odd `tire_size`), it's fine to keep one around for the enforcement test — the two kinds of instance coexist in the same test file, each used for what it can prove.
- **Locator:** §9.6.3 ("Testing Abstract Superclass Behavior")

### POODR-9.24 Hold the stand-in subclass to the subclass-responsibility test
- **Rule:** Give the test-only subclass its own test that includes the shared subclass test module, exactly as you do for any other double.
- **Rationale:** Same failure mode as POODR-9.17: a stand-in that silently goes obsolete lets the superclass's test pass when it should fail.
- **Trigger:** Any test-only subclass or fake implementation of an abstract base.
- **Locator:** §9.6.3 (closing), §9.5.2

### POODR-9.25 Test only the subclass's specializations; keep superclass knowledge out
- **Rule:** In a concrete subclass's test, assert only on what the subclass itself supplies. Do not reference inherited methods; the shared interface test already proves the subclass responds to them.
- **Rationale:** Referencing an inherited method from a subclass test is redundant and "ultimately limiting" — it leaks superclass knowledge downward, coupling the subclass's test to the superclass's implementation and making the hierarchy harder to change. (In the book's example: `RoadBikeTest` asserts on `local_spares` and stays deliberately ignorant of `spares`.)
- **Trigger:** A subclass test that calls a method defined only on the base class; a subclass test that re-asserts the base class's aggregation logic.
- **Locator:** §9.6.3 ("Testing Concrete Subclass Behavior")

### POODR-9.26 Write tests first — but calibrate to skill, and never as a substitute for design
- **Rule:** Default to test-first. Novices especially should, because writing a test forces a minimum of reusability into the object from inception — it would otherwise be impossible to write the test at all. Experienced designers may "spike" an uncertain problem by just writing exploratory code, then revert to test-first for production code.
- **Rationale:** Tests are reuse. Tightly coupled code can't be reused and therefore can't be retroactively tested. Test-first guarantees at least testable code. But it is emphatically **not** a guarantee of good design: well-intentioned novices routinely write expensive, duplicative tests around messy, tightly coupled code.
- **Trigger:** Starting new work; deciding whether to spike; reviewing a codebase whose every refactoring breaks all the tests (a sign of test-first without design).
- **Counter-indication:** "License to use your own judgment is not permission to skip testing" (§9.1.3, close paraphrase). Untested badly-designed code is legacy on day one.
- **Locator:** §9.1.3

### POODR-9.27 Depend on interfaces so you can defer design decisions
- **Rule:** Deliberately point tests at interfaces, then refactor the code behind them freely. Use this to hide a concrete hack behind a presentable interface while you wait for the information that will reveal the right abstraction.
- **Rationale:** Tests that depend on interfaces verify continued good behavior while the implementation changes; changes to underlying code do not force test rewrites. This is what makes deferring decisions safe and penalty-free — and it's what makes deep abstraction possible at all, since at a certain level of abstraction no change is safe without tests.
- **Trigger:** A "pending" decision point: one known concrete case, more expected soon, no clear abstraction yet.
- **Locator:** §9.1.1 ("Deferring Design Decisions", "Supporting Abstractions")

### POODR-9.28 Read test pain as a design diagnosis
- **Rule:** Treat each species of test pain as a specific design signal and fix the *code*, not the test: painful setup → the object expects too much context; testing one object drags in others → too many dependencies; hard to write at all → the code will be hard to reuse.
- **Rationale:** Tests are the canary in the coal mine. But the inverse does not hold: expensive tests do not prove the code is badly designed, since bad tests can be written for good code. So diagnose, don't assume.
- **Trigger:** Any of the three observables above during test writing or review.
- **Locator:** §9.1.1 ("Exposing Design Flaws")

### POODR-9.29 Write tests for a reader with amnesia
- **Rule:** Write each test as if your future self has forgotten everything. Tests are the only documentation of design that stays true; prose docs go stale and memory fails.
- **Trigger:** Naming a test; deciding whether the test's story is legible without the implementation open beside it.
- **Locator:** §9.1.1 ("Supplying Documentation")

### POODR-9.30 Stay in the testing mainstream
- **Rule:** Prefer the widely-adopted testing framework over the novel one unless you understand the trade.
- **Rationale:** Popular frameworks get the best support, track language/framework releases quickly, are biased toward backward compatibility (so they won't force a rewrite of every test), and have a large pool of experienced users.
- **Trigger:** Framework selection or migration proposals.
- **Locator:** §9.1.4

### POODR-9.31 TDD and BDD are a continuum, not a choice of sides
- **Rule:** Treat outside-in (BDD: start at the application boundary, mock as-yet-unwritten objects, work inward) and inside-out (TDD: start with domain objects, reuse them in tests of adjacent layers) as positions on a line. Pick by values and experience; both are acceptable.
- **Rationale:** Neither prevents a naive designer from writing badly coupled code; BDD gives somewhat more guidance, but design remains your job.
- **Trigger:** A "should we do BDD or TDD" debate; deciding where to start a new feature's tests.
- **Locator:** §9.1.4, §9.2.5 (closing)

---

## Vocabulary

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

## Smells and diagnostics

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

## Procedures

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

## The message-origin grid

Classify every message relative to **the object under test (OUT)**. The cell fixes the test.

| Origin | Sub-kind | Whose interface is it? | Test? | What to assert | Reasoning | Violation looks like |
|---|---|---|---|---|---|---|
| **Incoming** — received from others | has dependents | The OUT's own public interface | **Yes — test of state** | The return value, correct in every possible situation | Other objects depend on the signature and result; this is the OUT's contract with the world, and the only stable thing to couple to | No test at all → the contract is unproven and refactoring is unsafe |
| **Incoming** | **no dependents** | Nobody's — it's speculative | **No — delete the method** | — | An implemented message nobody sends anticipates requirements that don't exist; it's negative cash flow. Recoverable from version control | Writing a test for it, thereby paying maintenance forever for dead code |
| **Sent to self** | private | Nobody's (invisible outside the black box) | **No** | — | Redundant (public tests already exercise it), unstable (forced to change with the code), misleading (documents and invites use of a private method) | Reaching into privates from a test; a suite that breaks on every internal rename |
| **Outgoing — query** | no side effects | The *receiver's* public interface | **No** | — | Only the OUT cares that it was sent; the receiver's own tests already prove its return value. Testing it here duplicates and couples to implementation | `expect(dep.getThing).toHaveBeenCalled()` — over-mocking; the test now fails when you legitimately change how the result is obtained |
| **Outgoing — command** | side effects the app depends on | The *receiver's* public interface, but the **send** is the OUT's responsibility | **Yes — test of behavior** | That the message is sent: name, arguments, and count where it matters. Set an expectation on a mock and verify | The application is correct only if the send happens; nothing else can prove it. Return value stays the receiver's business | (a) No test → a silently dropped notification/save passes CI. (b) Asserting the receiver's return value → duplicated test, higher cost, and coupling to the receiver's behavior |

**The rule in one line (§9.1.2):** assert return values for incoming messages; prove outgoing commands get sent; test outgoing queries not at all; test messages to self not at all; delete incoming messages with no dependents.

**Why the grid is stable:** when only this minimal set is tested, no change to any object's *private* behavior can break any test, and outgoing commands are tested only for the fact of the send. As long as public interfaces hold, tests written once keep working.

**Sender/receiver symmetry (§9.5.1):** a role needs both cells covered. Every receiver runs the shared interface test (an incoming-message test) and the sender gets a mock expectation (an outgoing-command test). Proving one side without the other still permits a broken application.

---

## TypeScript translation notes

**Message classification is language-independent.** The grid maps directly onto vitest/jest: incoming → `expect(result).toEqual(...)`; outgoing command → `expect(fn).toHaveBeenCalledWith(...)`; outgoing query → *no assertion*; private → no test.

**Private methods.** TS `private`/`#field`, and module-scoped non-exported functions, are the direct analogue of Ruby private methods. Same rule: don't test them. A test that uses `as any`, `@ts-expect-error`, or `rewire`-style imports to reach them is the detectable violation.

**Static typing changes POODR-9.19 substantially.** Where Ruby needs `assert_respond_to`, TypeScript can declare the role as an `interface` and let the compiler enforce that every player implements it. The "does it respond to the message?" half of a role test is largely subsumed by the type checker.

```ts
interface Diameterizable { width(): number }
class Wheel implements Diameterizable { width() { return this.rim + this.tire * 2 } }
```

Rename `width` on the interface and every implementer fails to compile — the `diameter`→`width` disaster is caught statically. **But the hole reopens wherever types are erased**: `any`, `as unknown as X`, `jest.fn()` returning untyped objects, `Partial<X>` casts, `vi.mock` factories with loose shapes, and structural mocks built by hand. Those are exactly the places doubles drift. (inference) The TS equivalent of POODR-9.17 is: **type your doubles against the real interface and never cast to satisfy the compiler.**

```ts
// Good: the compiler is now the role test for this double.
const wheelDouble: Diameterizable = { width: () => 10 }
// Bad: drift is invisible again.
const wheelDouble = { diameter: () => 10 } as any as Diameterizable
```

Use `satisfies` where you want the literal's own type preserved but the role still checked.

**Behavioural contracts still need runtime tests.** The compiler proves shape, not semantics — that a subclass doesn't throw, that a hook returns something usable, that Liskov holds in behaviour. So POODR-9.16/9.20/9.21 survive in reduced form: shared *behaviour* contract tests, written as a function over a factory.

```ts
// contract test, shared by every player and every double
export function itBehavesLikeDiameterizable(make: () => Diameterizable) {
  describe('Diameterizable contract', () => {
    it('returns a positive width', () => {
      expect(make().width()).toBeGreaterThan(0)
    })
  })
}

// in wheel.test.ts
itBehavesLikeDiameterizable(() => new Wheel(26, 1.5))
// in gear.test.ts — the double is held to the same contract
itBehavesLikeDiameterizable(() => wheelDouble)
```

This is the direct translation of the Ruby module-inclusion technique: a module becomes an exported function taking a factory; `@object` becomes the factory's return.

**Mock vs. stub in vitest/jest.** `vi.fn()`/`jest.fn()` serves both roles, which makes POODR-9.15 easy to violate. Keep the discipline: if the collaborator method is a query, give it a return value and never assert on its calls; if it's a command, assert `toHaveBeenCalledWith` and don't assert on its return.

```ts
const observer = { changed: vi.fn() }                    // command → mock
const wheel: Diameterizable = { width: () => 10 }        // query   → stub
const gear = new Gear({ chainring: 52, cog: 11, wheel, observer })

gear.setCog(27)
expect(observer.changed).toHaveBeenCalledWith(52, 27)    // behaviour
expect(gear.gearInches()).toBeCloseTo(47.27, 2)          // state
```

**Dependency injection.** POODR-9.7's fix in TS is constructor injection or a parameter object; the smell is `new SomeService()` or a module-level singleton import inside a method. (inference) `vi.mock` of an imported module is the JS-idiomatic way to break such coupling in a test — but note it patches around the design flaw rather than fixing it, so treat heavy `vi.mock` usage as the same canary signal the chapter describes.

**Abstract superclass testing.** The stand-in-subclass technique translates verbatim: declare `abstract class Bicycle`, then in the test file define `class BikeDouble extends Bicycle` supplying the abstract members, and run both the shared interface contract and the shared subclass contract against it. TS makes the "must implement" enforcement compile-time (`abstract` member) rather than a `NotImplementedError` throw, so POODR-9.22's enforcement test often collapses into a type error — keep the runtime test only where the hook is a plain method that throws.

**Deleting unused interfaces.** POODR-9.6 has good tooling support: `ts-prune`, `knip`, or `noUnusedLocals` plus editor "find references." An exported symbol whose only reference is its own test file is the exact shape of the smell.

---

## Quotable

Six short verbatim statements, with locators.

1. "Tests are the canary in the coal mine; when the design is bad, testing is hard." — §9.1.1, "Exposing Design Flaws"
2. "The most stable thing about any object is its public interface" — §9.1.2
3. "Incoming messages should be tested for the state they return. Outgoing command messages should be tested to ensure they get sent." — §9.1.2 (the next sentence adds that outgoing query messages should not be tested)
4. "Unused code costs more to keep than to recover." — §9.2.1
5. "Never write them, and if you do, never ever test them, unless of course it makes sense to do so." — §9.3.3, on private methods
6. "objects are defined not by what they do but by the messages that pass between them" — Afterword

**On the "only design metric" claim, stated precisely.** The chapter does not say tests are the only valuable design metric. It says two adjacent things: (a) *changeability* is, practically speaking, the only design metric that matters — code that's easy to change is well-designed (§9.1, opening); and (b) *tests provide the only reliable documentation of design*, remaining true after paper docs are obsolete and memory fails (§9.1.1). Combined with "tests are the canary in the coal mine," the working synthesis an agent should carry is: **the observable difficulty of testing is the most trustworthy available readout of design quality — but only in one direction** (hard tests indicate bad design; easy tests do not guarantee good design, and costly tests may just be badly written).

---

## Cross-references

**Within POODR** (chapters this one explicitly builds on):
- **Ch 1, Object-Oriented Design** — design is about managing dependencies; the Afterword revisits and deepens this.
- **Ch 3, Managing Dependencies** — the Wheel/Gear example. §9.2.3's isolation problem is Ch 3's hidden-instantiation problem seen through a test.
- **Ch 5, Reducing Costs with Duck Typing** — the Mechanic/TripCoordinator/Driver `Preparer` role and the `case`-on-class antipattern that §9.5.1 tests.
- **Ch 6, Acquiring Behavior through Inheritance** — the Bicycle hierarchy, template methods (`post_initialize`, `local_spares`, `default_tire_size`) tested in §9.6.
- **Ch 2, Ch 4** (inference) — SRP underlies the private-method-thicket smell (§9.3.2); interface design underlies the "couple only to public interfaces" rule.
- **Fowler, *Refactoring*** — cited in the chapter opener for the formal definition of refactoring as behavior-preserving structural change.

**Concept links inside this file:**
- POODR-9.3 (black box) is the parent of 9.5, 9.10, 9.13, 9.25.
- POODR-9.2 (everything once) is the reason behind 9.5, 9.13, 9.14's "no return assertion," and 9.25.
- POODR-9.17 and 9.24 are the same rule applied to role doubles and hierarchy doubles.
- POODR-9.16, 9.20, 9.21 are the same technique (shared test module) applied to roles, hierarchy contracts, and subclass obligations.
- POODR-9.9 vs. 9.17 is the chapter's central trade: real collaborators break correctly but may be slow; doubles are fast but can lie — the role test is what buys you both.

---

## Afterword

Source: chapters/poodr-afterword.txt

The closing argument generalizes the book's thesis one level. Chapter 1 said object-oriented design is about managing dependencies; the Afterword calls that true but partial. The deeper claim is that **all objects are identical in one respect, regardless of scale** — whole applications, subsystems, classes, single methods. No object stands alone; applications are objects in relation. Objects are defined not by what they do but by the messages that pass between them.

From this follows the Afterword's key formulation: **object-oriented design is fractal.** The central problem is to define an extensible way for objects to communicate, and at every level of magnification that problem looks the same. (inference, but strongly implied) This is why the message-origin grid of Ch 9 generalizes: whether the boundary is a method, a class, a module, or a service, you are always deciding what crosses it and who is responsible for proving it crossed correctly.

The final move is a deliberate loosening. The book is full of rules; now that you know them, you can bend them. The tensions inherent in design mean the rules are *meant* to be broken, and learning to break them well is the designer's greatest strength. The tenets are tools, not laws — with practice they come naturally to hand. Applications will never be perfect; perfection may be unreachable, but that should not dampen the desire for it. Persist, practice, experiment, imagine, do your best work.

**Operational reading for an agent:** apply these rules as strong defaults with stated counter-indications (which is how each Rule above is structured), not as absolutes. When two rules conflict, resolve by the chapter's own tiebreaker — which choice lowers total cost and preserves changeability. And when reasoning about any boundary at any scale, ask the fractal question: what messages cross it, who owns each one's correctness, and is that ownership proven exactly once?
