# POODR Ch5 — Reducing Costs with Duck Typing
Source: chapters/poodr-ch5.txt

## Thesis
An object's *type* is the set of expectations a sender has about the messages it will answer. Class is only one — and the most rigid — way to acquire such a set. A **duck type** is a public interface deliberately defined *across* classes: a named role, described by the messages it responds to, with no requirement that implementers share an ancestor. Replacing a dependency on class with a dependency on a message trades a brittle, concrete coupling for a stable, abstract one, so new behaviour can be added by writing a new implementer rather than by editing existing code.

The chapter's cost argument: concrete code (knowing exactly which class you hold) is cheap to read and expensive to extend; abstract code (knowing only which role you hold) is slightly more expensive to read and much cheaper to extend. Duck typing moves code along that scale deliberately. The chapter's diagnostic contribution is a catalogue of *code shapes that mean a duck is hiding there*, all of which say the same thing: "I know who you are, and because of that I know what you do."

## Section map
- **5.1 Understanding Duck Typing** — type as "expectations about a public interface"; an object may implement many interfaces; across-class types are contracts and must be explicit and documented.
  - **5.1.1 Overlooking the Duck** — `Trip#prepare(mechanic)` sends one message to one argument. No class name appears, yet a real dependency exists: the argument must answer `prepare_bicycles`. Fundamental dependencies on messages are easy to miss precisely because no class is named.
  - **5.1.2 Compounding the Problem** — requirements add `TripCoordinator` and `Driver`; `prepare` grows a `case` on class, calling a different method per branch. One method now knows three class names, three-plus method names, and their argument lists. The style self-propagates: each new preparer adds a branch.
  - **5.1.3 Finding the Duck** — the arguments all arrive for the *same reason*. Ask what the sender wants, not what the receivers already do. Answer: `prepare_trip`. That names a role, `Preparer` — "an abstraction, an agreement about the public interface on an idea", with no class of its own.
  - **5.1.4 Consequences of Duck Typing** — concretion vs abstraction cost tradeoff; tolerating ambiguity about class as a mark of design confidence. Sidebar defines **polymorphism**: many objects answering the same message; senders don't care about receiver class; polymorphic methods honour an implicit bargain to be interchangeable.
- **5.2 Writing Code That Relies on Ducks**
  - **5.2.1 Recognizing Hidden Ducks** — the catalogue: `case` on class, `kind_of?`/`is_a?`, `responds_to?`.
  - **5.2.2 Placing Trust in Your Ducks** — these patterns mean a missing object whose interface you have not discovered; they *control* rather than *trust*.
  - **5.2.3 Documenting Duck Types** — a duck is concrete in the design but virtual in the code; document and test the interface, and tests are the best documentation.
  - **5.2.4 Sharing Code between Ducks** — ducks here share only the signature, not implementation; shared *behaviour* between ducks is Ch 7 (modules).
  - **5.2.5 Choosing Your Ducks Wisely** — the Rails `find_with_ids` counter-example: switching on `Array`/`nil` is acceptable because those classes are far more stable than the code depending on them. Duck creation is a cost judgment, not a commandment. Monkey-patching core classes to introduce a duck raises the standard of proof.
- **5.3 Conquering a Fear of Duck Typing**
  - **5.3.1 Subverting Duck Types with Static Typing** — the self-reinforcing loop: fear → class checks → type failures when new classes appear → more class checks.
  - **5.3.2 Static versus Dynamic Typing** — the claimed qualities of each and the assumptions each requires you to accept.
  - **5.3.3 Embracing Dynamic Typing** — the compiler cannot guarantee type safety (casting defeats it); in well-designed OO code runtime type errors are rare; don't write statically typed code in a dynamic language — you get the worst of both.
- **5.4 Summary** — duck typing creates virtual types defined by what objects do, not who they are.

## Rules

### POODR-5.1 Define types by the messages an object answers, not by its class
- **Rule:** Treat "type" as a set of expectations about a public interface. Any object that answers the required messages satisfies the type, regardless of its class or ancestry. A single object may satisfy many types at once.
- **Rationale:** Class-based expectation locks a sender to one implementation family. Message-based expectation lets any number of unrelated implementers substitute freely, so new cases arrive without editing the sender.
- **Trigger:** A parameter, field, or generic bound whose stated type is a concrete class; a sender that could accept any of several unrelated implementations but names one.
- **Counter-indication:** When exactly one implementation exists and no second is plausible, naming it is cheaper and clearer than inventing a role (see POODR-5.11).
- **Locator:** §5.1 intro; §5.1

### POODR-5.2 Every message you send is a dependency, even when no class name appears
- **Rule:** Sending `x.foo()` creates a dependency on `foo` existing with that signature and meaning. Count it as a dependency and design it deliberately, exactly as you would a named-class dependency.
- **Rationale:** The first `Trip#prepare` names no class, yet it firmly believes its argument prepares bicycles. Invisible dependencies are the ones that surprise you when requirements change.
- **Trigger:** Any call on a parameter, injected collaborator, or field of an open/loose type. Ask: which messages does this code require, and are they the *right* messages for the role?
- **Counter-indication:** None; this is an observational discipline, not a change to make.
- **Locator:** §5.1.1

### POODR-5.3 When a sender must ask "which kind are you?", the duck is missing
- **Rule:** A conditional that selects *which message to send* based on the receiver's class or category is a signal that an unnamed role exists. Name the role, define its single message, implement it on each former branch's class, and delete the conditional.
- **Rationale:** The conditional accumulates one dependency per branch (class name, method name, argument list) and grows a branch per new participant. The role-based version accepts new participants with zero edits to the sender.
- **Trigger:** `case`/`switch` over classes; `if x instanceof A ... else if x instanceof B`; a dispatch table keyed by class name or type tag whose values call *differently named* methods.
- **Counter-indication:** Branching on *stable* foundational types (see POODR-5.9); branching on a *value* that is genuinely data, not a receiver category, where all branches send the same message.
- **Locator:** §5.1.2, §5.1.3, §5.2.1, §5.2.2

### POODR-5.4 Derive the duck's message from what the sender wants, not from what receivers already do
- **Rule:** To find the message, ask what the *sending* method is trying to accomplish. Do not enumerate the existing public interfaces of the candidate receivers and try to unify them.
- **Rationale:** Looking at receivers is how the `case` statement got written in the first place — "blinded by existing classes." The sender's purpose is singular (`prepare the trip`), so the role's message is singular (`prepare_trip`).
- **Trigger:** You are about to define an interface by listing the union of methods that current implementations happen to have.
- **Counter-indication:** None stated. (inference) When extracting an interface from third-party code you cannot change, you may be forced to work from the receiver side and adapt.
- **Locator:** §5.1.3

### POODR-5.5 Pass the collaborating context to the duck; let it take what it needs
- **Rule:** Give the role method enough context to do its job and let each implementer extract what it needs, rather than having the sender pre-select per-implementer arguments.
- **Rationale:** In the refactored code `prepare_trip(self)` is sent to every preparer; `Mechanic` reaches for `trip.bicycles`, `Driver` for `trip.vehicle`, `TripCoordinator` for `trip.customers`. If the sender had to choose the argument per receiver, the class-based conditional would survive in argument form.
- **Trigger:** A polymorphic call site where the arguments differ per implementation — the branch has migrated from the method name into the parameter list.
- **Counter-indication:** Handing over a whole god-object solely so implementers can reach anywhere is a Demeter/interface problem in its own right; prefer the smallest context that keeps the message uniform. (inference, consistent with §5.2.2's link to Demeter violations.)
- **Locator:** §5.1.3 (Listing 5.3)

### POODR-5.6 Replace `kind_of?` / `is_a?` with a duck — they are `case`-on-class in disguise
- **Rule:** An `if/elsif` chain of class-identity tests is the same defect as a `case` on class, causes the same problems, and gets the same fix.
- **Rationale:** Rewriting the `case` as `kind_of?` chains changes syntax, not dependency count.
- **Trigger:** `instanceof`, `x.constructor === C`, `x instanceof C`, `typeof x === 'object' && 'someClassMarker' in x`, class-name string comparisons.
- **Counter-indication:** Type-narrowing against a stable foundational type (`Array.isArray`, `x == null`) — POODR-5.9.
- **Locator:** §5.2.1 ("kind_of? and is_a?")

### POODR-5.7 `responds_to?` is not an improvement — capability probing still encodes class
- **Rule:** Do not choose which message to send by first testing whether the receiver responds to it. Removing explicit class names while keeping per-implementation method names leaves the dependencies intact.
- **Rationale:** "What object will know `prepare_bicycles` other than `Mechanic`?" The probe is a class check written with different letters. Even where several classes implement the probed method, the pattern still controls rather than trusts collaborators.
- **Trigger:** `if (typeof x.foo === 'function')`, `'foo' in x`, `x.foo?.()` used to *select* behaviour, optional-method interfaces where the caller feature-detects each optional method.
- **Counter-indication:** Genuine capability negotiation at a boundary you don't control (feature detection of a host/browser/plugin API). (inference — the chapter treats capability probing over *your own* domain objects.)
- **Locator:** §5.2.1 ("responds_to?"), §5.2.2

### POODR-5.8 Trust your collaborators
- **Rule:** Once the role and its interface exist, implement it where needed and then send the message unconditionally. Do not verify, guard, or re-check before sending.
- **Rationale:** Guarding is the mechanism by which class knowledge re-enters the sender. Flexible applications are built on objects that operate on trust; making objects trustworthy is the designer's job, not the caller's.
- **Trigger:** A defensive check immediately before a polymorphic call; a `default:` branch that "handles" an unknown implementer by doing something else.
- **Counter-indication:** Validation at a true system boundary (deserialised input, network payloads) is not the same as distrusting an in-process collaborator. (inference)
- **Locator:** §5.2.2

### POODR-5.9 Judge duck creation by the stability of what you would otherwise depend on
- **Rule:** Depending on class is acceptable when the depended-on class is markedly more stable than the code depending on it. Reserve duck extraction for *unstable* dependencies — your own application's domain classes.
- **Rationale:** Rails' `find_with_ids` checks `Array` and `nil` and is fine: those types will not change to force it to change. A duck spanning them would deliver no cost reduction and would require patching core classes. "The purpose of design is to lower costs; bring this measuring stick to every situation."
- **Trigger:** Before extracting a duck, ask: are the classes I'm checking core-language/framework primitives, or my own domain objects that change with requirements?
- **Counter-indication:** Stability is not permission to sprinkle class checks over domain code; the exemption is narrow.
- **Locator:** §5.2.5

### POODR-5.10 Document and test the duck's interface explicitly
- **Rule:** A duck type is real in the design but invisible in the code. Write tests that assert the role's interface and run them against every implementer; treat those tests as the role's documentation.
- **Rationale:** Nothing in the source declares that `Mechanic`, `Driver`, and `TripCoordinator` form a role. Without a stated contract, later maintainers cannot see the abstraction and will break it.
- **Trigger:** You just introduced a second implementation of the same message; there is no shared test, interface declaration, or comment naming the role.
- **Counter-indication:** None.
- **Locator:** §5.2.3 (forward reference to Ch 9, "Designing Cost-Effective Tests")

### POODR-5.11 Accept the abstraction cost knowingly
- **Rule:** Introducing a duck makes the code more abstract: cheaper to extend, slightly harder to read, and it hides the concrete class of the collaborator. Make that trade on purpose, when extension is expected.
- **Rationale:** "Concrete code is easy to understand but costly to extend. Abstract code may initially seem more obscure but, once understood, is far easier to change." The tension is fundamental, not resolvable by rule.
- **Trigger:** A proposed interface with exactly one implementer and no concrete second case in sight — the abstraction cost is being paid with no extension benefit.
- **Counter-indication:** Do not use this rule to defend leaving a class-switching conditional in place; that shape is already paying the abstraction cost in dependencies without earning the benefit.
- **Locator:** §5.1.4

### POODR-5.12 Polymorphic implementations must be genuinely substitutable
- **Rule:** Every implementer of a role must be usable in place of every other from the sender's point of view — same message, comparable meaning, comparable return shape. Substitutability does not happen automatically; you must maintain it.
- **Rationale:** The sender's whole safety rests on this implicit bargain. If one implementer returns a different shape or has a different precondition, callers must start checking class again and the duck collapses.
- **Trigger:** Two implementations of the same role method with different return types, different nullability, or documented "only call this when…" preconditions.
- **Counter-indication:** None.
- **Locator:** §5.1.4 (Polymorphism sidebar; forward reference to Ch 7)

### POODR-5.13 Do not simulate static typing inside dynamic code
- **Rule:** Do not add manual runtime type checks to compensate for the absence of a compiler. If the problem genuinely demands static typing, use a language that enforces it.
- **Rationale:** Manual class checking subverts the flexibility that makes dynamic typing worth having, and it feeds a loop: class checks cause type failures when new classes appear, failures prompt more checks, more checks cause more failures. You get the worst of both worlds.
- **Trigger:** Hand-written runtime class assertions on internal domain objects; a codebase that guards every polymorphic call site.
- **Counter-indication:** Schema validation of untrusted external input is not "simulating static typing." (inference)
- **Locator:** §5.3.1, §5.3.3

### POODR-5.14 The compiler is not the safety net you think it is; design is
- **Rule:** Do not treat compile-time type checking as the primary defence against type errors. Any language permitting casts leaks; and in well-designed OO code runtime type errors are rare anyway. Rely on trustworthy objects and good tests.
- **Rationale:** The book's stated position: "The notion that static typing provides perfect safety, comforting though it may be, is an illusion", and the classic runtime failure — sending a message to `nil` — is not one a compiler would have prevented.
- **Trigger:** An architectural argument that leans on "the types will catch it" to justify a class-coupled design.
- **Counter-indication:** The chapter concedes genuine static-typing strengths: performance for applications that cannot be tuned, and type declarations as documentation for those who prefer them. It is a tradeoff argument, not a denial.
- **Locator:** §5.3.2, §5.3.3

### POODR-5.15 Raise the standard of proof for ducks that require changing code you don't own
- **Rule:** Implementing a role across your own classes is routine. Introducing one by modifying base/library classes (monkey patching, prototype extension, module augmentation) demands an argument you can defend eloquently.
- **Rationale:** Different tradeoffs, greater risk — you are changing code shared with everything else in the process.
- **Trigger:** The proposed duck's implementers include `Array`, `String`, `null`, or a third-party class.
- **Counter-indication:** Not forbidden; the bar is high, not infinite. (inference) In TS/JS the modern equivalent is an adapter/wrapper rather than prototype patching.
- **Locator:** §5.2.5

## Vocabulary
- **Type** — the category of a variable's contents; operationally, the sender's expectations about which messages the contents will answer.
- **Duck type** — a public interface not tied to any specific class; an across-class type; a role. Named for "quacks like a duck."
- **Role / Preparer** — the chapter's worked duck: an abstraction with no class, defined solely by `prepare_trip`.
- **Across-class interface / within-class interface** — an interface belonging to a role vs one belonging to a class (Ch 4's subject).
- **Polymorphism** — many different objects responding to the same message; senders don't care about receiver class; achieved via duck typing, inheritance, or modules.
- **Concretion vs abstraction cost** — concrete = easy to read, costly to extend; abstract = costlier to read, easy to extend.
- **Monkey patching** — modifying base classes at runtime to add behaviour (here, to make core classes implement a duck).
- **Hidden duck** — an unacknowledged role already present in code, revealed by class-checking patterns.

## Smells and diagnostics
- **Case statement that switches on class** — detect: `switch`/`case`/`if-else` chain whose subject is the receiver's class or class name, with a *different message sent in each branch* — prescribes: ask what the sender wants from all arguments; name that one message; implement it on every branch's class; delete the conditional (POODR-5.3).
- **kind_of? / is_a? / instanceof chain** — detect: sequential class-identity tests choosing behaviour — prescribes: identical fix to case-on-class; it is the same smell (POODR-5.6).
- **responds_to? / capability probe** — detect: `if (x.foo) x.foo() else if (x.bar) x.bar()`; optional-method interfaces — prescribes: the differing method names *are* the class dependency; unify them into one role message (POODR-5.7).
- **Sequence diagram more complex than the code** — detect: describing one call site requires an `alt` block per collaborator class — prescribes: something is wrong with the design; look for the missing role. ("Sequence diagrams should always be simpler than the code they represent"; §5.1.2.)
- **Branch-per-new-participant growth** — detect: git history shows the same method edited each time a new collaborator class was added — prescribes: extract the duck; the method should not have changed at all (POODR-5.3).
- **Argument list that varies by receiver class** — detect: polymorphic-looking dispatch where each branch passes different arguments — prescribes: pass shared context, let implementers extract (POODR-5.5).
- **Guard immediately before a polymorphic call** — detect: `if (isX(c)) c.doIt()` where `doIt` is a role message — prescribes: delete the guard; make the object trustworthy instead (POODR-5.8).
- **Undocumented role** — detect: two or more classes implement an identically named method with no shared interface, test, or naming convention tying them together — prescribes: name the role, declare it, write one shared test suite (POODR-5.10).
- **Type-check inflation** — detect: type assertions added in response to a runtime type failure, repeatedly — prescribes: you are inside the static-typing trap loop; remove the checks and find the duck (POODR-5.13).

## Procedures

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

## TypeScript translation notes

**TypeScript's type system is structural, which means duck typing is the language's native semantics, not a workaround.** A value satisfies `interface Preparer { prepareTrip(trip: Trip): void }` because it has that method, not because it declared `implements Preparer`. This makes the chapter's core move — depend on a role, not a class — both cheap and *statically checked*. A TS `interface` is precisely the book's "duck type": a public interface not tied to any specific class.

```ts
interface Preparer { prepareTrip(trip: Trip): void }

class Trip {
  prepare(preparers: readonly Preparer[]) {
    for (const p of preparers) p.prepareTrip(this); // one unconditional send
  }
}
```
`Mechanic`, `Driver`, and `TripCoordinator` need not extend anything or use `implements`; having the method is enough. Adding a fourth preparer changes zero existing code.

**Where TS makes the book's advice easier**
- The role can be *declared*, which answers §5.2.3's documentation problem directly: the interface is the contract, checked by the compiler.
- Substitutability (POODR-5.12) is partly enforced: divergent return types are a compile error, not a production surprise.
- `implements` is optional and mostly a lint aid — you can retrofit a role onto existing classes, and even onto plain object literals and functions, without touching their declarations. This is monkey-patching's benefit (POODR-5.15) without its risk.
- Object literals and closures can play a role, so "implement the duck" does not require inventing a class.
- Type-only imports mean the sender can depend on the role without importing any implementation module — the dependency-direction win is visible in the build graph.

**Where TS tempts you back into the smell**
- `instanceof` narrowing feels safe because the compiler rewards it with a narrowed type. It is still POODR-5.6. Compiler approval of a class check does not make the *dependency* go away.
- `in` operator narrowing (`if ('gasUp' in preparer)`) is exactly `responds_to?` (POODR-5.7), now with compiler blessing.
- Optional members (`prepareTrip?(): void`) push callers into capability probing. Prefer a required method with a no-op default implementation over an optional one.
- `any`/`unknown` plus hand-rolled type guards over internal domain objects is POODR-5.13's "statically typed code in a dynamic language" inverted: hand-written runtime checks the type system was supposed to make unnecessary.

**Discriminated unions: when a `switch` is still the smell, and when it isn't**

TypeScript's discriminated union plus exhaustive `switch` is a legitimate and idiomatic pattern, but it is *the same shape* as the code this chapter condemns, so the distinction must be made on purpose.

It is **still the smell** the book warns about when:
- The discriminant names a *kind of actor/receiver* (`kind: 'mechanic' | 'driver' | 'coordinator'`) and each branch calls a differently named operation on it. This is `case`-on-class wearing a string.
- New variants are expected to arrive from other teams/modules over time, and each arrival forces an edit to a `switch` in code they don't own — the "branch per new participant" growth of §5.1.2.
- The *same* set of variants is switched on in more than one place. Every added variant then requires N coordinated edits; that is the dependency explosion the chapter counts.
- Behaviour, not data shape, differs. If each branch is "how does this thing do the job", the branch body wants to live on the thing.

It is **legitimate** when:
- The union describes *data shapes*, not behavioural actors — parse results, protocol messages, AST nodes, `Result<Ok|Err>` — and the branching is an interpretation of data by an owner, not delegation to a collaborator.
- The variant set is closed and stable, owned in one place, and deliberately so — exhaustiveness checking is then a *feature*: adding a variant should force every handler to be revisited. This is the closed-vs-open-set decision, and it is the TS analogue of POODR-5.9's stability test.
- The types are foundational and more stable than the code branching on them (`Array.isArray`, `x === null`, `typeof x === 'string'`) — POODR-5.9 exempts these outright.
- The switch lives at a boundary that converts external data into domain objects — one place, converting shapes into ducks, so nothing downstream has to branch again. (inference; this is the standard resolution and is consistent with §5.2.5's cost framing.)

Practical decision rule for an agent: **if the branches send different messages, it is a missing duck; if the branches read different fields of pure data owned here, it is a legitimate union.** And: *how many places switch on this discriminant?* One central interpreter is defensible; a discriminant switched on in five modules is the chapter's dependency explosion, and each variant should own its behaviour instead.

**Exhaustiveness as a migration aid.** (inference) When converting a class-switch to a role, keep the `switch` temporarily with a `never`-assert default so the compiler lists every variant you must give the new method to; delete the switch once all implementers have it.

**Testing the role.** The TS analogue of §5.2.3 is a shared conformance suite:
```ts
function itBehavesLikeAPreparer(make: () => Preparer) { /* assert the contract */ }
```
run once per implementer. The interface proves the *shape*; only the shared test proves the *bargain* of POODR-5.12.

## Quotable
- "Duck types are public interfaces that are not tied to any specific class." — §5 (chapter intro)
- "It's not what an object is that matters, it's what it does." — §5.1
- "Polymorphism in OOP refers to the ability of many different objects to respond to the same message." — §5.1.4 (Polymorphism sidebar)
- "The ability to tolerate ambiguity about the class of an object is the hallmark of a confident designer." — §5.1.4
- "If your problem needs static typing, pick a language that enforces it; don't try to add static typing to Ruby." — §5.3.3

## Cross-references
- **Ch 3, Managing Dependencies** — "abstract" as disassociated from any specific instance; dependency injection is what lets a duck be substituted at all.
- **Ch 4, Creating Flexible Interfaces** — within-class public interfaces; §5.1 explicitly frames duck types as the across-class counterpart, built with the same diligence. Also the source of the Demeter framing reused in §5.2.2 ("a missing object you have not yet discovered").
- **Ch 6, Acquiring Behavior through Inheritance** — the sibling antipattern: §6.2.2 notes that an `if` on an attribute holding the *category of self* is the same shape as this chapter's `case` on the class of *another* object. There it reveals a missing subclass; here, a missing duck. Inheritance is another route to polymorphism (§5.1.4 sidebar).
- **Ch 7, Sharing Role Behavior with Modules** — where ducks that must share *implementation* (not just signature) go (§5.2.4); also where substitutability/"well-behaved objects" is developed (§5.1.4) and where the two antipatterns (category variable, class check) are formally listed as the inheritance/duck decision criteria.
- **Ch 9, Designing Cost-Effective Tests** — how to test a duck type's interface (§5.2.3); also cited in §5.3.3 as the mechanism that replaces compiler guarantees.
