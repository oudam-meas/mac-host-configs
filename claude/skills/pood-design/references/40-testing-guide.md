# Testing guide

POODR ch9 and 99B ch9 merged. POODR supplies the classification framework — *which messages get tested and how*. 99B supplies the reduction discipline — *which units get tests at all, and how to make tests cheap by making the code context-independent*. They do not conflict.

Full detail: `notes/poodr-ch9.md` and `notes/99b-ch9.md`.

---

## 0. The premise

**Judge tests by cost, not by ideology.** (`POODR-9.1`) A test is worth writing if it lowers total cost — writing + maintaining + running + the bugs it catches, the documentation it provides, the design pressure it applies. If a test costs more than it returns, that test is wrong: fix it or delete it. The chapter's stance, distilled: the remedy for expensive tests is *better* tests, not fewer of them.

**Tests are the only design documentation that stays true.** (`POODR-9.29`) Prose goes stale; memory fails. Write each test as if your future self has forgotten everything.

**Tests are the first reuse of your code.** (`99B-9.31`) Use the experience of writing a test as the primary early signal about reusability, and act on it immediately.

**Write fewer tests: everything once, in the proper place.** (`POODR-9.2`) Duplicated assertions across test files are a defect. Every behaviour has exactly one owning test location — the object whose public interface it is.

**Treat every test as an expense that must justify itself.** (`99B-9.30`) The fastest tests possible, in the fewest number necessary, with the most intention-revealing expectations and the least code.

---

## 1. The message-origin grid — *what to test*

POODR ch9's central tool. Classify every message relative to the **object under test (OUT)**; the cell fixes the test. Do not decide test-by-test intuitively. (`POODR-9.4`)

| Origin | Whose interface | Test? | Assert what | Why | Violation looks like |
|---|---|---|---|---|---|
| **Incoming**, has dependents | The OUT's own public interface | **Yes — test of state** | The return value, correct in every possible situation | Others depend on this signature and result; it is the OUT's contract with the world, and the only stable thing to couple to | No test → the contract is unproven and refactoring is unsafe |
| **Incoming**, *no* dependents | Nobody's — speculative | **No — delete the method** | — | An implemented message nobody sends anticipates a requirement that does not exist. Version control has it if you were wrong | Writing a test for it, and paying maintenance on dead code forever |
| **Sent to self** (private) | Nobody's; invisible outside the black box | **No** | — | Redundant (public tests already exercise it), unstable (must change with the code), misleading (documents and invites use of a private method) | A suite that breaks on every internal rename |
| **Outgoing — query** (no side effects) | The *receiver's* public interface | **No** | — | Only the OUT cares that it was sent; the receiver's own tests prove its return value. Testing it here duplicates and couples to implementation | `expect(dep.getThing).toHaveBeenCalled()` — over-mocking; the test now fails when you legitimately change how the result is obtained |
| **Outgoing — command** (side effects others depend on) | The receiver's interface, but the **send** is the OUT's responsibility | **Yes — test of behaviour** | That the message is sent: name, arguments, and count where it matters. Mock expectation, then verify | The application is correct only if the send happens; nothing else can prove it | (a) No test → a silently dropped save or notification passes CI. (b) Asserting the receiver's *return value* → duplicated test and coupling to the receiver's behaviour |

**In one line** (`POODR-9.1`, §9.1.2): assert return values for incoming messages; prove outgoing commands get sent; test outgoing queries not at all; test messages to self not at all; delete incoming messages with no dependents.

**Why the grid is stable:** with only this minimal set tested, no change to any object's *private* behaviour can break any test, and outgoing commands are tested only for the fact of the send. As long as public interfaces hold, tests written once keep working.

**Sender/receiver symmetry** (`POODR-9.18`): a role needs both cells covered. Every receiver runs the shared interface test (an incoming-message test); the sender gets a mock expectation (an outgoing-command test). Proving one side without the other still permits a broken application.

### Mocks versus stubs — the distinction is prescriptive (`POODR-9.15`)

- A **stub / double** supplies a canned answer so the object under test can run. Used for incoming and query dependencies.
- A **mock** carries an expectation that a message *will be sent*. Used **only** for outgoing commands.

Do not call a stub a mock, and do not set send-expectations on stubs. Over-mocking — asserting the send of a query — is the single most common way test suites become brittle.

### Private methods (`POODR-9.10`, `POODR-9.11`, `POODR-9.12`)

Do not test them. They are invisible outside the black box and bugs in them surface through the public tests that call them.

If you have so many private methods that you are afraid to leave them untested, that is a **responsibility smell** — extract them into a new object where they become a public interface. But the book adds a caveat worth keeping: the strategy helps only if the new interface is genuinely stable. Methods do not become more reliable merely by being moved; the extracted public interface will be exactly as stable, or as unstable, as the private one was.

**The one licensed exception:** a private method that is *deliberately and temporarily ugly* — a mess hidden behind a name while you wait for the information that reveals the right abstraction — may be tested, accepting that those tests are costly and will change in lock-step with the code. (`POODR-9.27` is the companion: depend on interfaces so you can defer design decisions.)

---

## 2. Which units get a test at all — *whom to test*

99B ch9's reduction. POODR says how to test an object; 99B asks whether this object needs its own test.

**Default: one unit test per class, and per public method of that class.** (`99B-9.1`) Expect to find that in other people's code too.

**A unit test exercises one class's public API.** (`99B-9.2`) Collaborators are incidental scaffolding, present only so the unit can run. Do not assert about them.

**To skip a class's own unit test you need a four-part argument, written down** (`99B-9.3`). The class must be:

1. **small**,
2. **simple**,
3. **invisible** from outside its enclosing object, and
4. **used in no context other than that object**.

**Visibility is the tipping point.** Does anything outside the wrapper name this class, import it, or receive it as an injected dependency? If yes, it is public — it gets its own test, regardless of size.

Then: **confirm coverage empirically before relying on it.** (`99B-9.6`) Break the code deliberately and see which tests fail. Do not assume the wrapper's tests reach it.

**Exception inside the exception:** if the family includes a **factory**, unit test the factory anyway — for class selection only. (`99B-9.7`) A factory's job is turning an input into an instance of the correct class; assert exactly that for representative inputs, and leave the products' behaviour to their own tests.

**Set a revisit condition:** any growth in complexity, or any second usage context, restores the requirement for its own test.

**Read "100% coverage" as *all the code runs during unit tests*, not as *every public method owns a personal test*.** (`99B-9.5`)

**Delete a test whose only possible assertion mirrors the method body one-for-one.** (`99B-9.4`) There is no confirmable behaviour there. Likewise delete tests that are logically identical to another test with different data. (`99B-9.13`)

**But give every special case its own test** even if incidentally covered by a larger one, when the naming scheme implies it has one. (`99B-9.12`)

---

## 3. Context independence — the thing that actually makes tests cheap

99B ch9's core, and the general form of POODR's dependency management.

**Context independence** = having no expectations of, and making no demands upon, the external world. The fewer demands an object makes, the more situations it fits — and the cheaper its tests are, because a test *is* an unfamiliar situation.

**When a test is hard to write, fix the code, not the test.** (`99B-9.19`, `POODR-9.28`) This is the operating principle. Specific diagnoses:

| Test symptom | Design diagnosis | Fix |
|---|---|---|
| Painful, heavy setup | The object expects too much context | Inject what it needs; stop requiring things to be true about its environment |
| Testing one object drags in others | Too many dependencies; hidden instantiation | Inject the collaborator (`POODR-9.7`) |
| Hard to write at all | The code will be hard to reuse | Loosen the coupling |
| A wall-of-text expectation you cannot see the assertion in | The test is written in a collaborator's domain, not the OUT's | Inject a Fake role player (below) |
| The test's *size* is dictated by a constant in the code | A hard-coded value binds the object to its origin | Extract and inject it |
| You want to add a test-only accessor or hook | The object's public interface does not express what it does | Fix the interface |

### Three moves that buy context independence

**Inject a Fake role player.** (`99B-9.17`) When a test's expectations drag in a collaborator's domain and obscure the class under test, write a lightweight *real* object that plays the collaborator's role and produces trivially readable output, then inject it. The test becomes shorter, more expressive, and self-evidently about the thing it is testing — and it makes the injection point visible, which a default-always-used dependency hides.

The fake must be a genuine player of the role and must itself be verified as one (§4). The real collaborator still gets its own tests.

**Test-support code may break production rules — deliberately.** (`99B-9.18`) Rules exist to keep production code changeable; weigh them in the context where they apply. A fake may put behaviour on the class side, and may carry a pattern name, when that is the most intention-revealing option. State which rule you are breaking and why. If you need several fakes, qualify their names rather than abandoning the discipline.

**Extract and inject the values that bind the object to its context.** (`99B-9.20`) Name the concept a hard-coded value represents, promote it to a constructor parameter, let callers supply it. Depend on `max`/`min`, not on `99`/`0`. This inverts the dependency: the object stops knowing about the world it came from and becomes usable in worlds it has never seen. **Knowing less lets it do more.** It also collapses the test.

Extract only what needs to vary — this is the isolate-the-difference discipline, not blanket parameterization.

Corollaries: give distinct concepts distinct names even when they hold the same kind of value (`99B-9.21`); remove defaults that encode obsolete context, and require what the object cannot guess (`99B-9.22`); where a default is retained, choose a value that communicates **capability** rather than **history** — `max: 999999` says "any length is fine" where `99` said "this is the beer song" (`99B-9.23`).

---

## 4. Testing roles and duck types

A role is real in the design and invisible in the code. In a dynamically typed language nothing enforces it, so you write the enforcement. (`POODR-9.19`)

**Write the role's interface test once, in shareable form, and run it against every player.** (`POODR-9.16`, `99B-9.24`) A shared module, a shared example group, or a parameterized helper that asserts an object responds to the role's API. Include it in the test of every class that claims to play the role — **production classes and fakes alike**. (`POODR-9.17`)

**A test double is a role player.** (`POODR-9.17`) Give it its own test class that includes the role's shared test. This is what stops doubles drifting out of sync with the real object — the failure mode where the suite is green and the application is broken, because the double still answers a message the real collaborator no longer has.

**Think of injected collaborators as role players, not classes.** (`POODR-9.8`) Name the role and reason about the injection in terms of it.

**Inject the real collaborator when the role has one cheap player.** (`POODR-9.9`) When the application can only be written one way and the object is cheap to construct, mirroring the application arrangement is often the most effective test.

### The role-enforcement ladder (`99B-9.25`)

Start at the cheapest rung that works for your team; escalate only in response to observed failures.

1. Tell everyone to implement the API.
2. Programmatically verify players respond to the role's messages.
3. Also verify arity.
4. Also verify argument types and return types.
5. Switch to a language with compiler-guaranteed interfaces.

**TypeScript is rung 5** — and that is why the books' role tests feel redundant here. They are not entirely. The compiler's guarantee leaks through `any`, `as` assertions, `Partial<>`, dynamic imports, and anything crossing a serialization boundary. Where a role player is constructed by a factory that returns a union, or where a fake is assembled by hand, a compile-time `satisfies Role` assertion is the cheap equivalent of the shared role test and should be written explicitly. `notes/99b-ch9.md` has the detail.

---

## 5. Testing inheritance hierarchies

(`POODR-9.20` – `POODR-9.25`)

- **Prove Liskov with a shared hierarchy-interface test.** One shared test articulating the common contract — the messages every member must answer — included in the superclass's test *and* every subclass's test.
- **Write a second shared test for subclass responsibilities.** Keep "acts like a Bicycle" (the interface) separate from "acts like a subclass of Bicycle" (the obligations the abstract superclass imposes). Every subclass includes both.
- **Test superclass enforcement in the superclass's test.** The requirement is on subclasses, but the *enforcement* — throwing for an unimplemented template method — lives in the superclass, so that test goes in the superclass's file, not in a shared module.
- **Make an abstract superclass testable with a stand-in subclass.** Define a test-only subclass supplying the concrete specializations the template methods expect, and run the superclass's own tests against it.
- **Hold the stand-in to the subclass-responsibility test**, exactly as for any other double.
- **Test only the subclass's specializations.** Do not reference inherited methods in a concrete subclass's test; the shared interface test already proves it responds to them.

---

## 6. Writing the tests themselves

**Test what the code does, never how it does it.** (`99B-2.27`) This is the first skill of testing.

**Never assert one method's output equals another method's output — the echo-chamber.** (`99B-2.28`) A test that asserts `song()` returns the same thing as `verses(99, 0)` proves nothing: a badly broken implementation passes it. And **do not fix an echo-chamber by echoing one level deeper** (`99B-2.29`) — replacing it with a loop that reimplements `verses` just couples the test to code one step farther back in the stack.

**Assert against hard-coded expected values.** (`99B-2.30`) State the expected output literally, however long it is.

**Do not DRY tests.** (`99B-2.31`) Tests are for concretions; abstractions belong in code. Accept duplication in test data and expectations.

> The modern equivalents of the echo-chamber are **snapshot tests** and **computed `test.each` tables**. A snapshot asserts that the output equals whatever the implementation produced; a table whose expectations are generated by the same logic under test is the same defect wearing a framework's clothes. Both are echo-chambers unless the expected value is written by a human.

**Structure**: Arrange–Act–Assert (Setup / Do / Verify), and commit to one shape team-wide even where a one-liner would be shorter. (`99B-2.6`, `99B-9.26`)

**Name tests after the rule they demonstrate, not the example.** (`99B-9.11`) A good name conveys: that this is a test of X, that a rule exists, whom the rule applies to, and which edge of the rule this case pins down — `verse general rule, upper bound` / `verse general rule, lower bound`.

**Encode "this value is arbitrary" in the value itself.** (`99B-9.27`) The *Prime Number Signal* — using primes like 47 and 43 — tells readers the numbers do not matter. A ridiculously large number signals that any number is acceptable. Prefer such code-based signals to comments. (`99B-9.28`)

**Break the one-assertion-per-test rule** when the responsibility under test is inherently a table of input→output pairs and splitting would obscure the pattern. (`99B-9.8`)

---

## 7. Moving tests when the design changes

**Move tests to the object that now owns the behaviour.** (`99B-9.9`) When behaviour migrates to an extracted class, its tests migrate too.

**Move by copy → repoint → delete, staying green** (`99B-9.10`):

1. **Copy** the test verbatim into its new home. Run — the count should be +1.
2. **Repoint**: change only the assertion's subject to the new class. Run — count unchanged.
3. **Delete** the original. Run — count back to baseline.

After relocating, **re-audit for gaps**: the original class must still have at least one test per public method. (`99B-9.14`)

---

## 8. Process notes

**Test-first by default.** (`POODR-9.26`) Writing the test first forces a minimum of reusability into the object at inception — it would otherwise be impossible to write the test at all. Novices especially should. Experienced designers may spike an uncertain problem with exploratory code, then revert to test-first for production code.

**Small steps or no benefit.** (`99B-2.33`) TDD prevents costly guesses only if you write code in small steps, and tests make refactoring safe only if they are carefully decoupled from the current code.

**Close test gaps before you walk away.** (`99B-2.32`) Do not ship code with known holes just because the output is currently correct.

**Make a final cleanup pass.** (`99B-9.29`) After the functional work, sweep once more specifically hunting obsolete context: names, defaults, magic values, stale test names.

**Stay in the mainstream.** (`POODR-9.30`) Prefer the widely-adopted framework over the novel one unless you understand the trade.

**TDD and BDD are a continuum, not sides.** (`POODR-9.31`) Outside-in (start at the application boundary, mock as-yet-unwritten objects, work inward) and inside-out (start with domain objects, reuse them in tests of adjacent layers) are positions on a line. Pick by values and experience; both are acceptable.
