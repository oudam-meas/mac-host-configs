# POODR Ch7 — Sharing Role Behavior with Modules
Source: chapters/poodr-ch7.txt

## Thesis
Classical inheritance ("is-a") cannot express behaviour that cuts across unrelated class
hierarchies. When two subclasses' qualities must be combined (the chapter's opening
provocation: a *recumbent mountain bike* needing the qualities of two existing subclasses),
inheritance stalls. The alternative is to recognise the shared behaviour as a **role**
("behaves-like-a") and to define that role's shared code once, in a module, that any object
can mix in. Because mixing in a module inserts its methods into the *same method-lookup path*
as inherited methods, all of classical inheritance's coding discipline — abstraction purity,
Liskov substitutability, template method, hooks instead of `super`, shallow hierarchies —
applies unchanged to modules. Inheritance is always optional; every problem it solves can be
solved another way, so the choice is a cost/benefit tradeoff, not a default.

## Section map
- **7.1 Understanding Roles** — roles are orthogonal to class; using a role creates real (but
  less visible) dependencies between role players and role holders.
  - 7.1.1 Finding Roles — Preparer/Preparable as pure-interface roles; roles often come in
    pairs; roles may need shared *behaviour*, not just a shared signature; modules as the
    mechanism; the four-part enumeration of an object's total response set.
  - 7.1.2 Organizing Responsibilities — the Schedule / lead-time problem; the antipattern of
    `Schedule` checking `target.class` to pick a lead-time value.
  - 7.1.3 Removing Unnecessary Dependencies — turn the variable name into a message; discover
    the `Schedulable` duck type; the `StringUtils.empty?(str)` parable — objects should speak
    for themselves; move `schedulable?` onto the role, not a third party.
  - 7.1.4 Writing the Concrete Code — separate "what should the code do" from "where should it
    live"; implement concretely in one arbitrary class (Bicycle) first, then refactor.
  - 7.1.5 Extracting the Abstraction — promote to a `Schedulable` module; the module owns the
    `Schedule` dependency; `lead_days` becomes a template-method hook with a generic default;
    a module that sends a message must implement it.
  - 7.1.6 Looking Up Methods — three progressively accurate models of method lookup
    (class → superclass chain → Object; plus included modules; plus `extend` and singleton
    class); multiple included modules resolve in reverse order of inclusion.
  - 7.1.7 Inheriting Role Behavior — the power to nest modules and hierarchies is also the
    power to write code impossible to understand, debug, or extend.
- **7.2 Writing Inheritable Code** — 7.2.1 Recognize the Antipatterns; 7.2.2 Insist on the
  Abstraction; 7.2.3 Honor the Contract (LSP sidebar); 7.2.4 Use the Template Method Pattern;
  7.2.5 Preemptively Decouple Classes; 7.2.6 Create Shallow Hierarchies.
- **7.3 Summary** — modules go in the same lookup path, therefore same techniques; acquiring
  behaviour defined elsewhere is a commitment to an implied contract (LSP).

## Rules

### POODR-7.1 Distinguish is-a from behaves-like-a before choosing a mechanism
- **Rule:** Use classical inheritance only when the relationship is genuinely *is-a*
  (specialization of a single, static kind). When the shared behaviour is orthogonal to class —
  something otherwise unrelated objects *do*, not something they *are* — model it as a role
  (duck type, plus a module if there is shared behaviour to hold).
- **Rationale:** The is-a/behaves-like-a difference "definitely matters, and each choice has
  distinct consequences" (§7.1.5), even though the *coding techniques* are near-identical
  because both rely on automatic message delegation. Roles keep players free to belong to any
  hierarchy; inheritance consumes an object's one superclass slot.
- **Trigger:** Two or more classes with different superclasses (or no meaningful common
  ancestor) need the same method bodies; or a requested subclass would have to combine the
  qualities of two existing sibling subclasses (the recumbent-mountain-bike shape).
- **Counter-indication:** Do not reach for a role when the objects really are variants of one
  atomic kind and the behaviour is their *core identity* — that is specialization, use
  inheritance (see POODR-8.13).
- **Locator:** §7.0 intro; §7.1.5 ("is-a versus behaves-like-a"); §7.1.

### POODR-7.2 Treat a role as a real relationship with real dependencies
- **Rule:** When formerly unrelated objects begin to play a common role, record that they now
  depend on the role's interface and on each other's conformance to it; weigh those
  dependencies when choosing among design options.
- **Rationale:** Role dependencies are invisible compared with a subclass/superclass edge —
  nothing in the type declaration announces them — but they are just as binding (§7.1).
- **Trigger:** You are about to introduce a shared method name across unrelated classes, or to
  add a class to an existing informal role.
- **Counter-indication:** None; this is a documentation/awareness rule. (Cost is only that the
  role must be named, tested, and documented — see POODR-7.15.)
- **Locator:** §7.1 opening.

### POODR-7.3 Look for roles in pairs
- **Rule:** When you name a role (Preparer), actively look for the parallel role on the other
  side of the conversation (Preparable) and name it too, even if it has exactly one player
  today.
- **Rationale:** "These things often come in pairs" (§7.1.1). The one-player role is easy to
  mistake for a class; naming it separates the *class* Trip from the *role* Preparable, which
  is what lets you test and document the role independently.
- **Trigger:** You just identified a role by its senders; ask what the receivers must implement.
- **Counter-indication:** Do not manufacture a paired abstraction with no players and no
  foreseeable second player — naming is free, extra code is not.
- **Locator:** §7.1.1.

### POODR-7.4 Some roles are interface-only; add shared code only when the role needs behaviour
- **Rule:** If all players need is a common method signature, the role is a pure duck type —
  stop there. Introduce a module (mixin / shared implementation) only when the role requires
  *specific behaviour* that would otherwise be duplicated.
- **Rationale:** Preparer is "entirely defined by its interface"; players share the signature
  but no other code (§7.1.1). Adding a mixin where none is needed buys lookup-path complexity
  for nothing.
- **Trigger:** Two players' implementations of the role method are genuinely different →
  interface only. Two players' implementations are copy-paste identical → extract behaviour.
- **Counter-indication:** Duplicated role bodies across many players is the signal to extract;
  don't hold the line on "interface only" while copying code.
- **Locator:** §7.1.1; §7.2.1 final paragraph.

### POODR-7.5 Turn a class check into a message send
- **Rule:** When an object inspects the receiver's class to decide what message to send *or
  what value to use*, delete the conditional and send one message to the object instead,
  pushing the knowledge into the object that owns the answer.
- **Rationale:** `Schedule` checking `target.class` to pick a lead time means "Schedule knows
  too much"; the knowledge belongs in the classes whose names it is checking (§7.1.2). It also
  forces edits to `Schedule` every time a new kind of target appears.
- **Trigger:** A `switch`/`if` chain (or a lookup keyed on a class name, constructor name,
  `instanceof`, `typeof`, or a discriminant field) whose branches all assign to *one variable*
  or all send *one message*. The variable's name is the message's name.
- **Counter-indication:** None given for this shape. (inference) A genuine boundary adapter that
  must map external, non-object data (JSON tags, DB rows) to types is not this smell — the
  discriminant there is data, not an object that could answer for itself.
- **Locator:** §7.1.2–§7.1.3; restated as antipattern #2 in §7.2.1.

### POODR-7.6 Let objects speak for themselves — no utility third parties
- **Rule:** If your interest is in object B, do not force callers to know about object A merely
  to find something out about B. Put the question on B's own interface.
- **Rationale:** `StringUtils.empty?(str)` is patently redundant — strings are objects and
  manage themselves (§7.1.3). Asking `Schedule` whether a target is schedulable is the same
  mistake: it forces every instigator to depend on `Schedule` when its only real interest is
  the target. Moving `schedulable?` onto the role hides the Schedule dependency behind it.
- **Trigger:** A call of the form `Helper.predicateAbout(thing, ...)` / `utils.doXTo(thing)`;
  a caller importing a service solely to ask a question about a domain object it already holds.
- **Counter-indication:** (inference) Behaviour that genuinely belongs to the third party (the
  Schedule still owns `scheduled?`, `add`, `remove`) stays there — what moves is the question
  *about the target*, and the target then delegates inward.
- **Locator:** §7.1.3 "Letting Objects Speak for Themselves".

### POODR-7.7 Write the concrete version first, then extract the abstraction
- **Rule:** Separate the decision of *what the code should do* from *where it should live*.
  Implement the role method concretely in one arbitrary player, get it working, then refactor
  the working code into the shared module.
- **Rationale:** "The simplest way to get started is to separate the two decisions" (§7.1.4).
  The extracted `Schedulable` methods were "exact copies" of Bicycle's working versions
  (§7.1.5) — abstraction discovered from working code, not guessed at.
- **Trigger:** You know a role exists but cannot yet see the right shared shape.
- **Counter-indication:** Don't stop at the concrete version once a second player needs the
  behaviour — that is duplication (POODR-7.4).
- **Locator:** §7.1.4–§7.1.5.

### POODR-7.8 Move the shared dependency into the module, not into each player
- **Rule:** Let the module own the collaborators the role needs (construction, defaults,
  accessors), so no player and no instigator has to know about them.
- **Rationale:** The chapter traces the Schedule dependency migrating outward-to-inward:
  every instigating object → Bicycle → the `Schedulable` module, "isolating it even further"
  (§7.1.5). Fewer places in the application need knowledge of `Schedule`.
- **Trigger:** After extracting a role, a collaborator reference (or its default construction)
  is repeated in every player.
- **Counter-indication:** The module hard-defaulting a collaborator (`@schedule ||= Schedule.new`)
  is acceptable only alongside an injection point (`attr_writer :schedule`) — keep the seam.
- **Locator:** §7.1.5 (the `schedule` reader + `schedule=` writer added to the module).

### POODR-7.9 A module must implement every message it sends
- **Rule:** If a module sends a message, the module must provide an implementation of it —
  even one whose body only raises "subclasses/includers must implement this."
- **Rationale:** "The rules for modules are the same as for classical inheritance" (§7.1.5).
  Otherwise includers hit confusing failures far from the cause: "If Schedulable sends methods
  that it does not implement, instances of MountainBike may encounter confusing failures"
  (§7.1.6).
- **Trigger:** A mixin/base calls `this.someHook()` with no declaration or default in the mixin
  itself.
- **Counter-indication:** None. Prefer a sensible generic default (module `lead_days` returns 0)
  when one exists; raise when it does not.
- **Locator:** §7.1.5; §7.1.6 "A More Accurate Explanation".

### POODR-7.10 Know the full response set a mixin creates
- **Rule:** Before adding a module, account for the total set of messages the object will then
  answer: its own methods, those of everything above it in the hierarchy, those of every module
  added to it, and those of every module added to anything above it.
- **Rationale:** "An object that directly implements few methods might still have a very large
  response set" (§7.1.1). Deeply nested combinations are "at best intimidating, at worst,
  impossible" to understand. Includers' own methods *override* the module's, and multiple
  included modules are searched in **reverse order of inclusion** (last included wins),
  §7.1.6 "A Very Nearly Complete Explanation".
- **Trigger:** A class already mixes in one or more modules and you are adding another; or a
  name defined in a module also exists on the class or a superclass.
- **Counter-indication:** None; this is a review obligation, and the reason for POODR-7.14.
- **Locator:** §7.1.1 (four bullets); §7.1.6; Figure 7.7.

### POODR-7.11 Recognize antipattern: a `type`/`category` variable steering self-sends
- **Rule:** An object that uses a variable named something like `type` or `category` to decide
  which message to send to *itself* contains two highly related but slightly different types.
  Rearrange it into an abstract superclass holding the common code plus one subclass per type.
- **Rationale:** It is a maintenance nightmare — the code must change every time a new type is
  added. After the rearrangement, new subtypes are new subclasses that extend the hierarchy
  *without changing existing code* (§7.2.1).
- **Trigger:** A field/param named `type`, `kind`, `category`, `style`, `mode`, `variant`
  consulted inside the same class to branch behaviour; a constructor storing such a string and
  several methods switching on it.
- **Counter-indication:** Only apply when the branches really are *variants of one thing*; if
  no common abstraction exists, inheritance is not the answer (POODR-7.12). Also consider a
  role/composition instead when the variation is orthogonal to the object's identity.
- **Locator:** §7.2.1, antipattern 1.

### POODR-7.12 Recognize antipattern: a sender checking the receiver's class
- **Rule:** When a sending object checks the class of a receiving object to decide what message
  to send, you have overlooked a duck type. Codify the role, have every candidate receiver
  implement its interface, and send one message to all of them.
- **Rationale:** The code must change every time a new class of receiver appears; once the role
  exists the sender can send one message confidently, because every receiver plays the role
  (§7.2.1). If the duck types also share behaviour, put the shared code in a module and include
  it in each player.
- **Trigger:** `instanceof` / `.constructor.name` / `typeof x === ...` / a class-keyed map in
  the *caller*, followed by different method calls per branch.
- **Counter-indication:** (inference) Serialization/parsing boundaries and exhaustive matching
  on a closed algebraic data type in TS are different problems; the smell is behavioural
  dispatch on identity, not narrowing untyped input.
- **Locator:** §7.2.1, antipattern 2; foreshadowed §7.1.2.

### POODR-7.13 Insist on the abstraction
- **Rule:** Every line of code in an abstract superclass — and in a module — must apply to
  *every* class that inherits or includes it. Never put code there that applies to some but not
  all.
- **Rationale:** Faulty abstractions put incorrect behaviour into inheriting objects; the
  workarounds decay the code and force programmers to memorise each object's quirks (§7.2.2).
  If you cannot identify the abstraction, there may not be one — and then inheritance (or the
  module) is not the solution to your design problem.
- **Trigger:** **A subclass/includer overrides a method to raise "does not implement" / return
  a null value / throw `NotSupported`.** Also: a base method whose body begins by asking which
  subclass it is running in; a module method that only makes sense for half its includers.
- **Counter-indication:** The book concedes expediency sometimes pays — arranging code this way
  can occasionally be most cost-effective — but you should be *reluctant*: a subclass declaring
  it does not do a thing comes perilously close to declaring it is not that thing.
- **Locator:** §7.2.2.

### POODR-7.14 Honour the contract (Liskov Substitution Principle)
- **Rule:** A subclass (or an includer of a module) promises to be substitutable for its
  supertype: respond to every message in the interface, accept the same kinds of inputs, return
  the same kinds of outputs, and never force callers to check its type to know how to treat it.
  Permitted variance: inputs may be *broader* (weaker preconditions), returns may be
  *narrower* (stronger postconditions).
- **Rationale:** Substitutability is what makes the whole hierarchy trustworthy; a "special"
  subclass casts doubt on the correctness of the entire hierarchy (§7.2.3). LSP supplies the
  "L" in SOLID; informally, an object should act like what it claims to be (§7.3).
- **Trigger:** An override that narrows accepted arguments, widens/loosens the return type,
  throws where the parent returns, or changes the meaning of a return value; any caller code
  that special-cases one implementation of an interface.
- **Counter-indication:** None — this is a constraint, not a tradeoff. (Broader inputs /
  narrower outputs are the sanctioned freedom, not an exception.)
- **Locator:** §7.2.3 and the LSP sidebar; §7.3.

### POODR-7.15 Use the template method pattern to separate abstract from concrete
- **Rule:** Put the algorithm in the abstraction and let inheritors/includers contribute
  specializations by overriding named template methods. The abstraction sends the template
  messages; it never inlines variant behaviour.
- **Rationale:** This is "the fundamental coding technique for creating inheritable code"
  (§7.2.4); the template methods represent the parts that vary, and defining them forces you to
  make explicit decisions about what varies and what does not. In the worked example
  `Schedulable#schedulable?` is the algorithm and `lead_days` is the template hook that
  Bicycle (1), Vehicle (3) and Mechanic (4) override.
- **Trigger:** Two implementations differ only in a value or a small step inside an otherwise
  identical procedure.
- **Counter-indication:** Every template message must have an implementation in the abstraction
  (POODR-7.9). (inference) If the number of hooks approaches the number of steps, the
  abstraction is not real — reconsider composition.
- **Locator:** §7.2.4; worked example §7.1.5–§7.1.5 (Listings 7.4–7.6).

### POODR-7.16 Preemptively decouple: use hook messages instead of requiring `super`
- **Rule:** Do not write abstractions whose inheritors must call `super` to work correctly.
  Provide hook messages that let inheritors contribute their specialization while remaining
  ignorant of the abstract algorithm.
- **Rationale:** Inheritance already adds powerful dependencies on the structure and arrangement
  of code; requiring `super` adds another one — the inheritor must know that an algorithm exists,
  where it lives, and when to invoke it (§7.2.5).
- **Trigger:** A base-class comment or convention saying "subclasses must call super first";
  a constructor or method whose correctness depends on the inheritor's call order.
- **Counter-indication:** **Hooks only solve this for adjacent levels.** Add a third level
  (MonsterMountainBike under MountainBike) and the middle class must override the hook and send
  `super` after all — which is itself an argument for POODR-7.17.
- **Locator:** §7.2.5; §7.3.

### POODR-7.17 Create shallow, narrow hierarchies
- **Rule:** Keep depth (number of superclasses above an object) and breadth (number of direct
  subclasses) small. Shallow-narrow is easy; shallow-wide is slightly more complicated;
  deep-narrow is challenging and tends to get wider as a side effect of its depth; deep-wide is
  difficult to understand, costly to maintain, and should be avoided.
- **Rationale:** Deep hierarchies define a long search path for message resolution and give many
  objects along it the opportunity to add behaviour as the message passes; every ancestor is a
  built-in dependency that might someday change. Worse, programmers know only the top and bottom
  of the path — the vaguely understood middle classes are where changes introduce errors (§7.2.6).
- **Trigger:** A proposed third level in a hierarchy; a hook that a middle class must override
  and `super` through; class names of the form `AbstractBaseXImpl` stacked several deep.
- **Counter-indication:** None as such; the remedy for pressure to deepen is usually composition
  or a role (Ch 8).
- **Locator:** §7.2.6; Figure 7.8.

### POODR-7.18 Modules obey the same discipline as superclasses
- **Rule:** Apply POODR-7.13 through POODR-7.17 to every module: insist on the abstraction,
  honour the implied contract, use the template method pattern, implement hooks rather than
  demanding `super`, and don't stack modules deeply.
- **Rationale:** Module methods and inherited methods *interleave in the same lookup path*, so
  "the coding techniques for modules mirror those of inheritance" (§7.3). The mechanism is
  identical — automatic message delegation — even though the semantics (behaves-like-a) differ.
- **Trigger:** Writing or reviewing any mixin, trait, or shared base-behaviour helper.
- **Counter-indication:** None.
- **Locator:** §7.1.5 closing paragraphs; §7.3.

### POODR-7.19 Treat inheritance and mixins as optional, cost-bearing choices
- **Rule:** Never adopt inheritance or a mixin by default. Establish the abstraction, the
  benefit, and the cost first; if you cannot defend it, choose another arrangement.
- **Rationale:** "Use of classical inheritance is always optional; every problem that it solves
  can be solved another way." No design technique is free; the most cost-effective application
  comes from informed tradeoffs (§7.0).
- **Trigger:** A design discussion that starts from "which base class should this extend?"
  rather than "what does this object need to do?".
- **Counter-indication:** None. See POODR-8.10/8.11 for the explicit cost/benefit ledger.
- **Locator:** §7.0 introduction.

## Vocabulary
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

## Smells and diagnostics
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

## Procedures

### P7.A Discovering and extracting a role
1. Notice a class-check or duplicated behaviour across unrelated classes.
2. Name the message the check is standing in for; send it to the object instead (POODR-7.5).
3. Ask whether the *question itself* is being asked of the wrong object; move the predicate onto
   the players so instigators stop depending on the third party (POODR-7.6).
4. Name the role and its paired role (POODR-7.3). Decide: interface-only, or shared behaviour?
5. If shared behaviour: implement it concretely in one arbitrary player until it works
   (POODR-7.7).
6. Extract the working methods verbatim into a module; move the role's collaborators into the
   module too (POODR-7.8).
7. Replace the player-specific constant/value with a template hook that has a generic default in
   the module (POODR-7.15, POODR-7.9).
8. Include the module in each player; each overrides only its hook.
9. Re-verify substitutability for every player (POODR-7.14) and check nothing in the module fails
   to apply to some player (POODR-7.13).

### P7.B Deciding inheritance vs module vs neither (this chapter's part of the decision)
1. Is the behaviour the object's core identity, a static specialization of one kind? → candidate
   for inheritance.
2. Is it something many otherwise unrelated objects *also* need to do? → role.
3. Does the role need only a signature? → duck type, no module.
4. Does it need shared bodies? → module, written with template methods and hooks.
5. Can you state the abstraction such that every line applies to every player? If not, there may
   be no abstraction — use neither (POODR-7.13).
6. (Full framework including composition: see POODR Ch 8 §8.5.)

## TypeScript translation notes
- **Roles map to interfaces; shared role behaviour maps to a mixin function or a delegated
  collaborator object.** TS/JS has no `include`, and the idiomatic TS-first answer to "shared
  behaviour across unrelated classes" is often *composition* (hold a helper object) rather than
  a mixin — that is a legitimate translation and usually the lower-dependency one (Ch 8).
- Interface-only roles: just an `interface`. Structural typing means players need no `implements`
  clause, which is exactly the duck-typing semantics the chapter wants; still write `implements`
  for intent and compile-time checking.
- If you do use the TS mixin idiom, keep template hooks explicit and defaulted:

```ts
interface Schedule { scheduled(target: unknown, start: Date, end: Date): boolean }

interface Schedulable {
  leadDays(): number;              // template hook — players may override
  schedulable(s: Date, e: Date): boolean;
}

type Ctor<T = {}> = new (...args: any[]) => T;

function WithSchedulable<TBase extends Ctor>(Base: TBase) {
  return class extends Base implements Schedulable {
    schedule: Schedule = new DefaultSchedule();     // dependency owned by the role
    leadDays(): number { return 0; }                // generic default (POODR-7.9)
    scheduled(s: Date, e: Date) { return this.schedule.scheduled(this, s, e); }
    schedulable(s: Date, e: Date) {
      return !this.scheduled(minusDays(s, this.leadDays()), e);   // the algorithm
    }
  };
}

class Vehicle extends WithSchedulable(Object) { leadDays() { return 3; } }
```
  The composition alternative — `class Vehicle { private sched = new Scheduling(this, 3) }` —
  costs one explicit delegation and removes the lookup-path ambiguity entirely.
- **Method lookup:** JS prototype chain + `Object.assign(Class.prototype, mixin)` reproduces the
  reverse-order-wins rule (last assignment overwrites), but *silently* and at load time, with no
  equivalent of Ruby's inspectable ancestors list. Prefer explicit mixin factories over
  prototype patching so precedence is readable.
- **LSP in TS:** parameter positions are checked bivariantly for methods, so the compiler will
  *not* catch a subclass that narrows an argument type. Treat POODR-7.14's "broader inputs,
  narrower outputs" as a review rule, not something `tsc` enforces. Declaring method properties
  as function-typed fields (`f: (x: T) => U`) does get strict contravariance under
  `strictFunctionTypes`.
- **`method_missing`** has an analogue in `Proxy`; the same warning applies — it expands the
  response set invisibly.
- **`extend` on a single object** ≈ `Object.assign(instance, behaviour)`; the singleton class
  ≈ own properties on the instance. Both defeat static analysis; use sparingly.
- **`type`/`category` self-dispatch (POODR-7.11)** in TS is often a discriminated union. Two
  legitimate refactors: subclasses (the book's answer) or an exhaustive `switch` on a union with
  `never` checking. The book's objection — "must change every time a new type is added" — is
  weakened when the compiler forces you to handle the new case; but the objection stands for
  *behaviour* spread across many such switches. Prefer polymorphism when the same discriminant
  is switched on in more than one place.
- Depth/breadth guidance applies unchanged, and applies to type hierarchies (long `extends`
  chains of interfaces) as well as class hierarchies.

## Quotable
- "Use of classical inheritance is always optional; every problem that it solves can be solved
  another way." — §7.0
- "The code in a module must apply to all who use it." — §7.2.2
- "When subclasses override a method to declare that they do not do that thing, they come
  perilously close to declaring that they are not that thing." — §7.2.2
- "If you cannot correctly identify the abstraction, there may not be one." — §7.2.2
- "Deep, wide hierarchies are difficult to understand, costly to maintain, and should be
  avoided." — §7.2.6

## Cross-references
- **Ch 3 (Managing Dependencies)** — POODR-7.6 and POODR-7.8 are dependency-isolation moves;
  injecting the `Schedule` into the module is dependency injection.
- **Ch 5 (Reducing Costs with Duck Typing)** — Preparer/Preparable originate there; Ch 7 is the
  sequel that asks what to do when a duck type also needs shared *code*.
- **Ch 6 (Acquiring Behavior through Inheritance)** — supplies the abstract-superclass technique,
  `local_spares` hook, and the Bicycle hierarchy whose failure (recumbent mountain bike) opens
  Ch 7. §7.2's rules for inheritable code are written to cover both mechanisms.
- **Ch 8 (Combining Objects with Composition)** — completes the decision framework
  (§8.5.3: is-a → inheritance, behaves-like-a → duck type/module, has-a → composition) and
  restates the role-recognition test; the Parts/Part example converts the very hierarchy this
  chapter's rules were policing.
- **Ch 9 (Designing Cost-Effective Tests)** — how to test and document a role so it is
  distinguishable from its single player class (referenced in §7.1.1).
- **Ch 2** — the four goals (transparent, reasonable, usable, exemplary) that Ch 8 uses to
  score inheritance and composition.
