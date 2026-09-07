# Design-time decision guide

For the moment *before* the code exists, or before it is rearranged. Every heading is a question you can actually be stuck on. Rule IDs point into `42-rules-index.md` and the chapter notes.

---

## 0. The stance that governs everything

Four commitments. Every specific decision below is downstream of them.

**Design is dependency management.** (`POODR-1.2`, `POODR-1.14`) Not class taxonomy, not patterns, not file layout. Ask of every arrangement: what must this object know about that one, and can it know less?

**You cannot predict the future.** (`POODR-1.3`, `POODR-1.4`, `99B-3.2`) Design's purpose is to *preserve options*, not to guess which one you will need. Never add structure justified only by a hypothetical requirement. Implement the requirement given, nothing adjacent to it. The correct response to "we'll probably need X later" is to keep the code cheap to change, not to build X.

**Abstraction is a purchase.** (`99B-1.1`, `99B-1.11`, `99B-1.21`) Every extraction, injection, and indirection costs comprehension now and buys changeability later. Name both sides before you buy. Complexity must pay its own way: if a layer exists, a reader must be able to discover *why*. Unexplained indirection raises the cost of every future change, because readers will not touch code whose purpose they cannot reconstruct. (`99B-1.22`)

**Wrong abstractions cost more than duplication.** (`99B-1.13`, `99B-2.12`, `99B-1.2`) Extracting commits you to the claim *these things are the same*. Make that claim only with evidence. Duplication is cheap to fix; a wrong abstraction has to be un-built through code that has since been written on top of it.

> The practical consequence: **default to concrete.** Write the cheapest correct code that is easy to understand, and let the next requirement tell you what to abstract.

---

## 1. I am writing something new. How much design now?

**Write Shameless Green.** (`99B-1.16`) Concrete, duplicative if necessary, few named abstractions, reached quickly, obviously correct, easy to understand. Then stop.

You are allowed to abstract inside Shameless Green — but only ideas of which you have **many unambiguous examples**. (`99B-2.14`) Express the abstractions that are already obvious; refuse to grasp at the ones that are not quite visible.

Stop conditions, in priority order:

1. Every class and method has a single responsibility, and the code is *good enough*. Do not keep polishing. (`POODR-2.23`)
2. Continued design would cause you to miss a delivery the business needs — ship. (`POODR-1.12`)
3. You are about to add structure whose justification is a future requirement — stop, you have crossed into overdesign. (`POODR-1.6`)

If you deliberately compromise the design to ship, do it knowingly and record the debt. (`POODR-1.13`)

**Test-first by default.** (`POODR-9.26`) Writing the test first forces a minimum of reusability into the object at birth; it would otherwise be impossible to write the test at all. Experienced designers may spike an uncertain problem with exploratory code, then throw it away and return to test-first for production code.

---

## 2. A new requirement arrived. What do I do first?

Run the Open/Closed flowchart. (`99B-3.5`)

```
Is the code already open to this requirement?
  ├─ YES → write the new code. Done.
  └─ NO → Do I know how to make it open?
       ├─ YES → make it open (refactor, green at every step), then write the new code.
       └─ NO  → find and remove one code smell, then ask again from the top.
```

Three rules govern the loop:

- **Separate rearranging from adding.** (`99B-3.4`) First rearrange the existing code until it is open to the new feature; only then add the new code. 99B §6.5 states the same discipline in Kent Beck's words — *make the change easy (warning: this may be hard), then make the easy change*.
- **The requirement authorises the refactoring and specifies its direction.** (`99B-3.1`) Do not restructure working code on aesthetic grounds. A new requirement both licenses the improvement and tells you which way to go.
- **One smell at a time.** (`99B-3.6`, `99B-3.8`) Never fix all the flaws at once. Attack the smell whose removal is most *obvious and mechanical* — not the biggest or most architecturally interesting. You do not need to prove that removing this particular smell leads to openness; nibble and the path reveals itself. (`99B-3.9`)

**The emergency signal:** if satisfying the requirement means adding a branch to an existing conditional, stop. (`99B-3.3`) That is proof the code is closed, and conditionals breed.

---

## 3. Where does this behaviour go?

**Design in messages, not classes.** (`POODR-4.1`, `POODR-1.15`) Decide what message needs to be sent, then find who should receive it. Do not decide on a class and then work out what it should do. Notice the obvious domain nouns but do not organise the design around them (`POODR-4.6`) — look for the objects the *messages* imply.

Three tests for placement:

**The missing-object test.** (`POODR-4.18`) If a message feels innately correct to send but no existing object should reasonably receive it, do not force it onto an existing class. The receiver is an object you have not created yet. Create it.

**The insist-upon-messages test.** (`99B-5.5`) If a method takes an argument, inspects its value, and supplies behaviour on its behalf, the argument is too dumb and the behaviour belongs on it. `container(n)` with a conditional on `n` inside should become `bottleNumber.container`. Diagnostic form: *does this method depend more on its argument than on `this`?* If yes, it is on the wrong object.

**The one-sentence test.** (`POODR-2.6`, `99B-8.6`) Describe the class — or the method — in one sentence. If the sentence needs "and", it has more than one responsibility. If it needs "or", it has more than one and they are not even related.

Supporting diagnostics: interrogate the class by rephrasing every method as a question addressed to it; every question must make sense (`POODR-2.5`). A blank line inside a method body is a change of topic, and a change of topic is evidence of multiple responsibilities (`99B-6.3`, `99B-8.5`).

**Counter-pressure:** do not split a short, working method nobody asked you to touch merely because it does two things. (`99B-8.4`) Extra methods add message sends and indirection, and indirection makes code harder to follow. The one-sentence test *identifies* a candidate; a requirement *authorises* acting on it.

---

## 4. Inheritance, duck type, or composition?

The framework is POODR ch8 §8.5.3, sharpened by ch7.

| The relationship reads as | Mechanism | Conditions |
|---|---|---|
| **is-a** — this thing *is* a kind of that thing | Classical inheritance | A small set of objects; a static, transparently obvious specialization hierarchy; variants far more alike than different; the shared kind is at the core of their identity; they belong to no more atomic category. Hierarchy stays shallow and narrow. (`POODR-8.13`, `POODR-6.1`, `POODR-6.3`) |
| **behaves-like-a** — otherwise unrelated things all *do* this | Duck type; add a module/mixin only if the role carries shared behaviour | The behaviour is orthogonal to class. Roles cut across class boundaries. If all players need is a common signature, stop at the duck type — no module. (`POODR-8.14`, `POODR-7.1`, `POODR-7.4`) |
| **has-a** — this thing contains and coordinates parts | Composition | The object has numerous parts and behaviour of its own in addition to theirs. Part count is the signal: *the more parts, the more likely composition; the deeper you drill into one part, the more likely you find a specific part with a few variants that is a reasonable inheritance candidate.* (`POODR-8.15`) |

**The default is composition.** (`POODR-8.1`) If you cannot *explicitly defend* inheritance as the better solution, use composition.

**Judge by the cost of being wrong, not only the cost of being right.** (`POODR-8.12`, `POODR-6.18`) For each candidate ask: what happens *when* this turns out wrong? Inheritance's failure mode is expensive and remote — a change near the top of a mis-modelled hierarchy breaks everything below it, and a new variant that is a *mixture* of types cannot be added at all. Composition's failure mode is local. Prefer the arrangement whose failure is cheap and announces itself.

**Composition's costs, budgeted up front** (`POODR-8.16`): explicit delegation you must write and maintain in every composed object, with **no way to share delegation code**; and a whole whose combined operation may be opaque even though every part is transparent.

### Before committing to a hierarchy

- **Three concrete cases before you abstract; two is workable if duplication is expensive; one is almost never enough.** (`POODR-6.9`) The book's wording: it *almost never* makes sense to create an abstract superclass with only one subclass.
- **Never subclass a concrete class that was not written to be inherited from.** (`POODR-6.4`) First separate its general behaviour from its specific behaviour. Only an abstract superclass may be inherited from.
- **You get one superclass.** (`POODR-6.5`) Spend it on the single most important variation axis. Everything else is composition, duck type, or mixin.
- **Do not use inheritance to share code among duck types.** (`POODR-6.6`) Roles cut across classes; use a module.

### If you do build one

- **Push everything down, then promote abstractions up. Never demote concretions.** (`POODR-6.10`) Rename the concrete class to its true specific name, make it a subclass of a new empty superclass holding *all* the old code, then move abstractions upward one at a time. The asymmetry matters: promoting a thing you forgot leaves a subclass with a missing method — loud and local. Demoting a thing you forgot leaves every subclass silently inheriting behaviour that is wrong for it.
- **Template method.** (`POODR-6.13`) The superclass owns the algorithm and *sends messages* at every point subclasses may contribute. Subclasses implement those messages; they never re-implement the structure.
- **Implement every template method you send** — including as an explicit throw naming the offending class. (`POODR-6.14`) In TypeScript, `abstract` gets this for free at compile time.
- **Hooks, not `super`.** (`POODR-6.15`, `POODR-7.16`) Never design a hierarchy where subclasses must call `super` to participate. Give them purpose-built hook messages with harmless no-op defaults. A subclass should own *what* it contributes, never *when* it happens. (`POODR-6.16`)
- **Insist on the abstraction.** (`POODR-7.13`) Every line in an abstract superclass or module must apply to *every* inheritor. Code that applies to some but not all does not belong there.
- **Honour the contract (Liskov).** (`POODR-7.14`) Every subtype responds to the whole interface, accepts the same kinds of input (may be broader), returns the same kinds of output (may be narrower), and never forces a caller to check its type to know how to treat it.
- **Shallow and narrow.** (`POODR-7.17`) Deep-and-wide is the one to avoid outright.
- **The acceptance test:** can a stranger to the codebase write a correct new subclass by implementing the template methods alone? (`POODR-6.17`)

---

## 5. Which way should this dependency point?

**First, count what the dependency actually is.** (`POODR-3.1`) An object depends on another when it knows any of: (a) that class's name, (b) the name of a message it will send to something other than itself, (c) the arguments that message requires, (d) the order of those arguments. The book's claim is that *most* of these dependencies are unnecessary, while *some* degree of dependency is inevitable — it does not single out which.

**Then apply the rule: depend on things that change less often than you do.** (`POODR-3.12`)

Rank *everything* you use — your classes, the standard library, your frameworks — by likelihood of change, and cross it with number of dependents (`POODR-3.13`, `POODR-3.15`):

|  | Few dependents | Many dependents |
|---|---|---|
| **Unlikely to change** | Harmless | **Abstract Zone** — where abstractions should live. But note the book's caveat: changes here are unlikely and, if they occur, will have broad effects. Residence in this zone does not by itself make a class abstract |
| **Likely to change** | Tolerable | **Danger Zone** |

A very specific, concrete class with many dependents is an alarm, not a badge of stability. (`POODR-3.16`) Make it abstract, reduce its dependents, or reverse the dependencies.

**Depend on abstractions, not concretions.** (`POODR-3.14`) POODR's argument is that abstractions are more stable, so depending on one is safer than depending on a concretion. The two-clause formal statement — *high-level modules should not depend on low-level modules; both should depend on abstractions. Abstractions should not depend on details; details should depend on abstractions* — is Robert Martin's, quoted in 99B §8.5 (`99B-8.17`); POODR names Dependency Inversion only in its ch1 list of SOLID.

The remedies, in order of preference:

1. **Inject.** (`POODR-3.4`) Accept an already-constructed collaborator rather than naming and constructing its class inside a method. Default the parameter to the current concrete class so existing callers are unaffected. (`99B-8.15`)
2. **Name the role and depend on the role.** (`99B-8.14`) The variable holds `formatter`, not `JsonFormatter`.
3. **Isolate what you cannot remove.** (`POODR-3.5`) Quarantine it in one small, explicit, obvious place: move construction out of business methods into the constructor or a single dedicated accessor (`POODR-3.6`); wrap an external message embedded in a complex method in its own small method, so the complex method sends only messages to itself (`POODR-3.7`).
4. **Kill argument-order dependencies.** (`POODR-3.8`, `POODR-3.9`) Prefer named/keyword arguments. Put simple defaults in the parameter list; when a default needs computing, send a message rather than branching in the body. When you must repeatedly construct something whose positional signature you do not own, DRY it into a factory you *do* own. (`POODR-3.10`)

**The five-step role injection** (`99B-8.16`, and see `30-refactoring-recipes.md`): identify the code you want to vary → name the underlying concept → extract it into its own class → inject that role-playing object back into the original → forward messages to it.

**Push object creation to the edge.** (`99B-8.24`) Convert raw values into the objects they represent as early as possible, at the outside of the application, and let inner objects receive already-built collaborators. Creation and use happen in different places. Corollary: be averse to instance methods that name concrete classes. (`99B-8.25`)

---

## 6. Should this be public?

Divide every class explicitly. (`POODR-4.2`)

**Public** methods have all five of these properties (`POODR-4.3`) — the list is descriptive, not a conjunctive gate: it reveals the class's primary responsibility; it is expected to be invoked by others; it will not change on a whim; it is safe for others to depend on; it is thoroughly documented in the tests.

**Private** otherwise (`POODR-4.4`): implementation detail, not expected to be sent by others, may change for any reason, unsafe to depend on, may not even be referenced in tests.

Public methods should be about *what* rather than *how*, carry names you do not anticipate needing to change, and take named arguments. (`POODR-4.10`) Visibility keywords **communicate** stability; they do not enforce it, and impossibility of enforcement is no excuse for skipping the communication. (`POODR-4.11`)

Honour other classes' distinctions. (`POODR-4.12`) If your design forces you into someone's private method, rethink the design first; if it is genuinely unavoidable, isolate that single dependency. (`POODR-4.13`) If a class you must use has no coherent public interface, define one for it yourself rather than invoking all its methods. (`POODR-4.19`)

---

## 7. How should this message be shaped?

**Ask for what you want; do not tell the receiver how to do it.** (`POODR-4.14`) Send one message stating your goal. Do not send a sequence that scripts the receiver's procedure.

The endpoint is: *I know what I want and I trust you to do your part.* (`POODR-4.16`) Tell the collaborator what you want, pass whatever it needs to work out the details (often yourself), and trust it — without knowing what it is or what it will do.

This buys extensibility directly: when a sender trusts receivers rather than directing them, you can collect the receivers in a list and send them all the same message, and new kinds of receiver need no change to the sender. (`POODR-4.17`)

**Minimise required context.** (`POODR-4.15`) A receiver should expect as little as possible from its surroundings. This is the same property that makes tests cheap — see `40-testing-guide.md` on context independence.

### Law of Demeter

Talk only to immediate neighbours; do not route a message to a third object via a second of a different type. (`POODR-4.20`, `99B-8.18`)

Formally (99B ch8): a method M of class C may send messages only to objects that are instances of classes associated with M's arguments (C itself included) or with C's instance variables. Objects M creates, objects created by anything M calls, and globals all count as arguments.

**Judge by types, not dots.** A chain whose every intermediate result conforms to the *same* API — fluent string or collection transformations, builders — is **not** a violation, and **a message sent to the result of a message, where that result has a different API, is** (`99B-8.18`, which states this flatly). POODR is more equivocal about the same case (`POODR-4.23`): it calls such a chain *arguably a slight violation* that is cheapest left alone. Take 99B's version as the working rule and POODR's as the reminder that the judgement is not mechanical.

**Distinguish reading a distant attribute from reaching for distant behaviour.** (`POODR-4.22`) Reaching through intermediates to read a stable attribute may be acceptable. Reaching through to invoke behaviour — or to *change* the value you retrieved — is a violation to remove. Where it is ambiguous, judge the code against TRUE. (`POODR-4.21`)

**The cure:** a train wreck means some object is missing a public interface. (`POODR-4.25`) Ask what the sender actually wants from its immediate neighbour and put *that* message on the neighbour. Name the new message from the sender's point of view, not after the chain it replaces — it should imply nothing about the collaborators behind it. (`99B-8.20`) Read a chain as an unnamed abstraction you skipped past. (`99B-8.19`)

**Delegation is not automatically the fix.** (`POODR-4.24`) A forwarding wrapper removes the train wreck but can conceal the coupling rather than remove it. Apply it only when the wrapper genuinely encapsulates knowledge.

**Inject the thing you want to talk to.** (`99B-8.21`) Do not inject a class you are then forced to send a construction message to before asking your real question. If the collaborator you hold cannot answer the question you want to ask, teach it — add the method. (`99B-8.22`)

Fix violations at the moment you create or meet them. (`99B-8.28`)

---

## 8. Is this conditional legitimate?

Conditionals are the book's central smell, but not all are wrong.

**Illegitimate — it selects behaviour based on identity:**

| Shape | Diagnosis | Cure |
|---|---|---|
| `switch` on the receiver's class / `instanceof` / `is_a?` chain | A duck type is missing (`POODR-5.3`, `POODR-5.6`, `POODR-7.12`) | Name the role, define its one message, implement on each former branch's class, delete the conditional |
| `respondsTo`/capability probing to decide which message to send | Same defect wearing a disguise — removing class names while keeping per-implementation method names leaves the dependencies intact (`POODR-5.7`) | Same |
| The object branches on its own `type`/`style`/`category`/`kind` attribute to decide what to do | The class contains several embedded types (`POODR-6.7`, `POODR-7.11`) | Extract subclasses of a common abstraction |
| Callers checking that same attribute before sending | The leak already happened one level out (`POODR-6.8`) | Fix the model, not the callers |
| The same conditional over a discriminator appears in more than one module | Variant selection is not isolated — property 2 of open code is absent | Move selection into a factory (§9) |
| Conditionals key on particular *values* of a primitive (0, 1) rather than the type | Primitive obsession with fixation (`99B-6.6`) | Extract a class per value |

**Legitimate:** a conditional that *selects which object*, isolated in one factory (`99B-7.2`); a conditional that reads fields of pure data owned in one place; a guard clause; a conditional whose branches are the *only* place that variation exists.

Once you decide a pervasive conditional is a Switch Statement smell, two cures compete (`99B-6.4`): **Replace Conditional with State/Strategy** (branches become separate objects plugged in at runtime — composition) and **Replace Conditional with Polymorphism** (superclass holds the false-branch defaults, subclasses hold the true-branch specializations — inheritance). When intuition does not settle it, try both speculatively and evaluate. (`99B-6.5`)

Style notes: once every arm tests equality against a literal, use `switch`, not `if/else if` — the form should match the intent. (`99B-2.22`, `99B-6.12`) Prefer equality tests over `<`/`>`/`!=` where all pass the tests. (`99B-5.4`) Never nest a ternary in a ternary. (`99B-1.5`) Keep conditional style consistent within a region. (`99B-1.4`)

---

## 9. Do I need a factory, and what shape?

**Need it when:** several places must know which concrete class to build and how (`POODR-8.8`); or several classes play one role and something must choose among them (`99B-6.9`).

**The contract:** when a factory exists for a role, it has *sole* responsibility for creating players of that role. Its purpose is to isolate the concrete class names and hide the choosing logic — so after it exists, no other part of the application may name those classes or duplicate that logic. (`99B-6.9`, `POODR-8.9`)

**A factory chooses; it does not behave.** (`99B-7.3`) Keep it ignorant of what the variants do.

**Where it lives:** somewhere every object that needs to manufacture a role-player can reach it. (`99B-6.15`) In the worked example the smallest change was a static method on the role's base class, because the `successor` methods that must call it live in that hierarchy. Name it generically once it sits on the class it manufactures — `BottleNumber.for`, not `bottleNumberFor`. (`99B-6.16`)

**Introduce it as a seam first.** (`99B-6.10`) Extract construction into a method that does nothing but construct the current class; point all callers at it; *then*, as a separate change, teach it to choose.

### Three independent axes (`99B-7.4`)

1. **Open or closed to new variants?** Only pay for openness if variants arrive often enough that repeatedly editing a closed factory would cost more. (`99B-7.5`)
2. **Who owns the choosing logic — factory or variant?** Move the decision into the variant (a `handles?` predicate) when the logic is complex and changes in lockstep with that variant's code. (`99B-7.12`) Then guard ordering: the always-true default must be last, and decide deliberately what happens on multiple matches. (`99B-7.13`)
3. **Does the factory know its candidates, or do they volunteer?** Auto-discovery is only safe when candidates share a detectable quality — a naming convention, a required method, a declared variable, an inheritance relationship. (`99B-7.16`) Otherwise use explicit registration. (`99B-7.14`)

**No form is universally right.** (`99B-7.19`) Do not adopt a house style. Every form enables polymorphism, which is the actual win.

### The cost of the clever version

Before deriving a class from a string or a naming convention, check all four objections (`99B-7.6`):

1. It is harder to understand than an explicit conditional.
2. The concrete classes are no longer literally referenced — nobody can find them by searching, and an over-zealous cleanup may delete an apparently-unused class.
3. It uses an exception for flow control. (`99B-7.8`)
4. It silently ignores any class whose name breaks the convention, so a misnamed new class fails with no diagnostic. (`99B-7.9`)

Favour code where concrete class names appear literally in the source. (`99B-7.7`) Separating the choosing *data* from the choosing *algorithm* — a key→class table — is the middle path, and is the right move specifically when the mapping should become configurable. (`99B-7.10`)

---

## 10. Should I DRY this?

**Apply DRY only when the reduction in cost of change exceeds the increase in cost of understanding.** (`99B-1.11`) Otherwise leave the duplication.

Before removing duplication, ask three questions (`99B-2.13`):

1. Does the change I am contemplating make the code harder to understand?
2. What is the future cost of doing nothing now?
3. When will the future arrive — how soon will I get more information?

Tolerate duplication when only a couple of examples exist and the proposed abstraction is not clearly named and clearly correct. (`99B-2.12`) Duplication earns its place when it supplies a **new, independent example** of a concept you do not yet understand; it does not when it merely re-copies an example you already have. (`99B-2.17`)

**Duplicated logic — not just duplicated data — is the signal of an unnamed concept.** (`99B-1.6`) Especially when the copies are subtly different: go find out what the difference *means* before deduplicating.

Beware a concept that appears *suddenly* to solve one awkward case under test pressure. It feels important because of when it arrived. Name it out loud and count the evidence before building on it. (`99B-2.16`)

**Do not DRY tests.** (`99B-2.31`) Tests are for concretions; abstractions belong in code.

---

## 11. What do I call this?

**Name after meaning, never after current implementation.** (`99B-1.10`) One level of abstraction above the thing itself, in the language of the domain. Not the mechanism, not many levels up. (`99B-3.19`)

**Derive the name from the responsibility.** (`99B-4.8`) Write a sentence describing what the method is responsible for *as you understand it right now*; choose the name that reflects the sentence.

Methods get the one-level-up rule. **Classes may be named after what they concretely are.** (`99B-5.8`, `99B-8.9`) Prefer `BottleNumber` over a speculative `ContainerNumber` until a requirement demands the generalization. Never put a pattern name in a production class name — `NumberDecorator` is not a name. (`99B-9.16`)

Names may be neither too general nor too specific: `thing` is too broad, `itOrOne` too narrow because it enumerates today's instances. (`99B-4.6`)

**When the name will not come, keep moving** (`99B-4.7`): timebox five to ten minutes with a thesaurus and take the best you have; or use a deliberately meaningless placeholder on the principle that you will never know less than you know right now; or ask the team's name guru. Do not stall.

If the language community already has a word for the concept, use it — and if your domain's meaning differs, state the redefinition consciously. (`99B-4.22`)

Rename when a name binds a class to a context it has outgrown. (`99B-9.15`) The name changes what feels acceptable inside the class.

**Names are the writer's cheapest mistake and the reader's most expensive one.** (`99B-1.9`) The writer already knows what the code does.

---

## 12. Data and state

**Depend on behaviour, not on data.** (`POODR-2.10`) Access everything — including your own state — by sending messages, so each piece of behaviour is defined in exactly one place. Wrap instance fields in accessors and use the accessor internally. (`POODR-2.11`) Make the accessor private when the value is not part of the interface. (`POODR-2.12`)

**Hide data structures behind objects that answer messages.** (`POODR-2.13`) Never index into a complicated structure inside behaviour; convert it once, at the boundary, into small objects with named accessors. Tuple destructuring is not an escape — it still spreads structural knowledge. If you control the input, fix the input rather than wrapping it. (`POODR-2.14`)

**Prefer immutability; replace rather than mutate.** (`99B-5.14`) When the value an object stands for changes, construct a new object.

**Assume fast enough.** (`99B-5.15`, `POODR-2.17`) The first solution avoids caching, uses immutable objects, and treats object creation as free. During design, act as if sending a message costs nothing. Add speed only after measuring, and only where profiling shows a real problem. Price a cache at cache *plus invalidation* — staleness detection, the extra code, its tests, its debugging. (`99B-5.16`) A local variable inside the single method that uses it is the justified exception: it invalidates automatically and adds almost no complexity. (`99B-5.17`)

**Name data that always travels together.** (`99B-6.1`) A Data Clump is properly *three or more* fields that routinely occur together, and it wants a class. The book stretches the name to cover a recurring *pair* — conceding that is "a slight stretch" — because naming the concept pays even then; a pair may need only a well-named method.

---

## 13. When to stop, and how to know it worked

**The target definition — the four properties of open code** (99B ch9). Code with all four absorbs new, unanticipated variants *without being changed*:

1. **Variants are isolated.** Each variation lives in one place, usually its own class.
2. **Variant selection is isolated.** One place decides which variant — a factory, possibly no more than an isolated conditional choosing a class.
3. **Senders and receivers are loosely coupled.** Senders do not name concrete receiver classes; the connection is made from outside, commonly by injection.
4. **Variants are interchangeable.** Senders treat players of a role as equivalent and trust them. Any player substitutes for any other without the sender noticing.

The absence of each is a concrete diagnosis — see `20-review-guide.md`.

**The trade, stated honestly.** Abstraction and indirection *increase* complexity now. What they buy is a reduction in the future cost of change. That is the whole bargain, and it is why it must be entered deliberately rather than by reflex.

**Reading metrics.** (`POODR-1.9`, `99B-1.17`, `99B-1.18`) Bad OOD metrics prove bad design; good metrics prove nothing. Use SLOC only as a volume measure, cyclomatic complexity for testability of branching, ABC as a proxy for cognitive size — none of them alone is a verdict. Prefer low complexity *per line* over few lines. (`99B-1.19`) Never judge by volume of code. (`POODR-1.10`) And expect metrics to *worsen* mid-refactoring while the design improves: one conditional becomes several, the code grows. Judge instead by whether previously invisible concepts are now revealed and isolated. (`99B-4.26`)

**The honest check on principles.** (`POODR-1.7`) Treat SOLID, DRY, Demeter, and the patterns as instruments selected for a problem, not a checklist the code must satisfy. Apply a principle only when the problem it solves is actually present in the code in front of you. (`POODR-1.6`)

**Decouple as leverage, not as prediction.** (`99B-8.29`) Do not add structure guessing which future feature will be needed. Instead, loosen coupling everywhere from the moment of creation. That is the difference between design and speculation.
