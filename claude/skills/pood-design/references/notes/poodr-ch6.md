# POODR Ch6 — Acquiring Behavior through Inheritance
Source: chapters/poodr-ch6.txt

## Thesis
Inheritance is not a taxonomy device; it is **automatic message delegation** — a declared forwarding path so that an object which cannot answer a message passes it to another without any hand-written delegation code. Because unknown messages travel *up*, a subclass is everything its superclass is plus more: **subclasses are specializations**.

The problem inheritance solves is narrow and specific: *highly related types that share a great deal of behaviour but differ along one dimension.* The chapter's diagnostic for that problem is an antipattern — an object whose behaviour is selected by an attribute holding its own category (`style`, `type`, `kind`, `category`). That is the same shape as Ch 5's class-switching, with the receiver being `self`; there it revealed a missing duck, here a missing subclass.

The chapter's engineering contribution is a refactoring recipe with a strong directional rule — **promote abstractions up, never demote concretions down** — and a coupling rule: use the **template method pattern** so the superclass owns the algorithm, implement *every* template method it sends (raising a useful error where there is no sensible default), and prefer **hook methods** over requiring subclasses to send `super`, so subclasses know only their own specializations and nothing about the algorithm's shape or timing.

## Section map
- **6.1 Understanding Classical Inheritance** — inheritance = automatic message delegation; "classical" is a pun on *class*, distinguishing it from JavaScript's prototypal inheritance and Ruby modules, which also delegate automatically.
- **6.2 Recognizing Where to Use Inheritance**
  - **6.2.1 Starting with a Concrete Class** — one `Bicycle` class with `size`, `tape_color`, and a `spares` hash with hard-coded chain/tire defaults. Reasonable while there is only one kind of bike.
  - **6.2.2 Embedding Multiple Types** — mountain bikes arrive; a `style` attribute and an `if style == :road` inside `spares`. Consequences enumerated: new style ⇒ edit the `if`; a careless `else`-as-default silently mishandles unknown styles; defaults get duplicated across branches; part accessors become unreliable (you cannot tell which are initialized for a given instance), tempting *callers* to check `style` too; the class now has more than one responsibility, changes for more than one reason, and cannot be reused as is. Named explicitly as an **antipattern**, and identified as the same pattern as Ch 5's class check — "I know who you are, and because of that, I know what you do."
  - **6.2.3 Finding the Embedded Types** — variables named `style`/`type`/`category` are the cue; those words describe *classes*. The class contains several related types. States the problem inheritance solves.
  - **6.2.4 Choosing Inheritance** — an object either answers a message or forwards it; inheritance declares the forwarding relationship. Multiple inheritance is complex (which parent? whose implementation wins?); Ruby chose **single inheritance** — many subclasses per superclass, one superclass per subclass. Duck types cut across classes so they *cannot* use classical inheritance to share code (they use modules, Ch 7). Every class is already a subclass of something (`Object`); the `nil?` example (`NilClass` returns true, `Object` returns false) shows delegation up the chain in the standard library.
  - **6.2.5 Drawing Inheritance Relationships** — UML class diagrams; hollow triangle points at the superclass.
- **6.3 Misapplying Inheritance** — `MountainBike < Bicycle` where `Bicycle` is still the concrete road bike. Overridden `initialize` and `spares` both send `super`. Result: a mountain bike reports 23 mm tires and wants handlebar tape. Diagnosis: the concrete class was never written to be subclassed; it mixes behaviour general to all bicycles with behaviour specific to road bikes, and the subclass inherits all of it, applicable or not. `Bicycle` contains behaviour appropriate for both a *peer* and a *parent* of `MountainBike`.
- **6.4 Finding the Abstraction** — the root cause was naming: the original designer gave a generic name to a specialized thing. That naming was correct while only one kind existed; it is misleading now. For inheritance to work, two things must be true: (1) the modelled objects genuinely have a generalization–specialization relationship, and (2) you use the correct coding techniques.
  - **6.4.1 Creating an Abstract Superclass** — target shape: abstract `Bicycle` over `MountainBike` and `RoadBike`. Abstract = disassociated from any specific instance (Ch 3's definition); you would never send `new` to `Bicycle`. Ruby has no `abstract` keyword and enforces nothing — "only good sense" prevents instantiation, and in practice that works. Abstract classes exist *solely* to be subclassed. It almost never makes sense to create one with a single subclass; two subclasses is enough information to proceed but three would be much better; the wait-or-proceed choice hinges on how soon a third case is expected versus how expensive the duplication would be. First mechanical step: rename `Bicycle`→`RoadBike`, create a nearly empty `Bicycle`.
  - **6.4.2 Promoting Abstract Behavior** — move `size` (reader + initialization) up; `RoadBike#initialize` must now send `super`. Justifies the deliberately redundant push-down-then-pull-up strategy by asking **"what will happen when I'm wrong?"**: a *promotion* failure leaves an abstraction stranded in one subclass — discovered as soon as a second subclass needs it, and fixed by promotion, because everyone has been taught not to duplicate code; low consequence. A *demotion* failure leaves concrete remnants in the superclass — subclasses stop being true specializations, the hierarchy becomes untrustworthy, and callers embed knowledge of its quirks (often by checking classes), leaking hierarchy structure across the application; widespread and severe. States the general rule: promote abstractions rather than demote concretions.
  - **6.4.3 Separating Abstract from Concrete** — `RoadBike#spares` "knows far too much": `chain`/`tire_size` are universal but the values are road-bike defaults, and `tape_color` is road-only. Requirements enumerated: all bicycles have a chain and a tire size; all share one chain default; each subclass supplies its own tire-size default; instances may override any default. Hard-coded values become attributes with accessors. "The code for similar things should follow a similar pattern."
  - **6.4.4 Using the Template Method Pattern** — `initialize` sends `default_chain` / `default_tire_size` rather than embedding values. Wrapping defaults in methods is good practice generally, but here the purpose is to give subclasses a place to specialize. Definition: defining the basic structure (a common algorithm) in the superclass and sending messages to acquire subclass-specific contributions.
  - **6.4.5 Implementing Every Template Method** — `Bicycle` sends `default_tire_size` but does not implement it; a later `RecumbentBike` that omits it fails with an obscure NameError. The original designer never hits this — future programmers who understand less do. The imposed requirement is invisible from a glance at the code. Rule: any class using the template method pattern must implement every message it sends, even if only to `raise NotImplementedError`, and preferably with a message naming the offending subclass. Rationale: documentation for those who read, error messages for those who don't.
- **6.5 Managing Coupling between Superclasses and Subclasses**
  - **6.5.1 Understanding Coupling** — the obvious `spares` implementation: `Bicycle#spares` returns the shared hash, each subclass calls `super.merge(...)`. It works, and the code follows a discernible pattern (every template method sent by `Bicycle` is implemented in `Bicycle`; both subclasses send `super` in `initialize` and `spares`). But the `super` sends are booby traps: a subclass that forgets `super` in `initialize` silently gets no size/chain/tire size, an error that surfaces far from its cause; one that forgets it in `spares` blows up nothing and just returns a wrong parts list — discovered by a mechanic at the roadside. The pattern forces subclasses to know not only *what they do* but *how to interact with their superclass*: it pushes algorithm knowledge down, duplicates the `super` sends across subclasses, and invites omission. "When a subclass sends `super`, it's effectively declaring that it knows the algorithm"; change the algorithm and subclasses break even when their specializations were unaffected.
  - **6.5.2 Decoupling Subclasses Using Hook Messages** — the superclass sends **hook messages** that exist solely to give subclasses a place to contribute. `Bicycle#initialize` sends `post_initialize(opts)` and implements it as a no-op; `RoadBike` overrides `post_initialize` and *deletes its `initialize` entirely* — it is now responsible for *what* it initializes but not *when*. Same treatment for `spares`: `Bicycle#spares` merges in `local_spares`, defaulted to `{}`. Subclasses shrink to pure specialization: `post_initialize`, `local_spares`, `default_tire_size`, sometimes `default_chain`. A new `RecumbentBike` is then "transparently obvious… as if it came off an assembly line."
- **6.6 Summary** — inheritance solves related types sharing behaviour but differing along a dimension; build the abstract superclass by pushing code *up* from concrete subclasses; three concrete cases make the abstraction much easier to find than two; template methods invite specialization and hook methods let subclasses supply it without sending `super`; ease of extension by programmers who know little about the application is inheritance's greatest strength.

## Rules

### POODR-6.1 Use inheritance only for related types that share behaviour and differ along one dimension
- **Rule:** Reach for a hierarchy when you have several highly related types with substantial common behaviour that vary along a single identifiable axis. That is the problem inheritance solves; it solves no other.
- **Rationale:** Stated as the chapter's definition of the problem and repeated in the summary. When the variation is not a single generalization–specialization axis, the mechanism fights you.
- **Trigger:** One class whose instances fall into named kinds that share most behaviour; a `style`/`type`/`kind` field; duplicated classes differing in a few methods.
- **Counter-indication:** Variation across *unrelated* classes that merely need a common interface — that is a duck type (Ch 5), not a hierarchy. Variation along two or more independent axes — single inheritance cannot express it (POODR-6.5).
- **Locator:** §6.2.3, §6.6

### POODR-6.2 Model inheritance as automatic message delegation, not as taxonomy
- **Rule:** When reasoning about a hierarchy, ask "where will this message be answered, and what forwards it?" — not "is this thing a kind of that thing" in the natural-language sense.
- **Rationale:** "Inheritance is, at its core, a mechanism for automatic message delegation. It defines a forwarding path for not-understood messages." The delegation framing is what makes the rest of the chapter's rules (override + `super`, template methods, hooks) mechanically obvious.
- **Trigger:** A proposed hierarchy justified purely by real-world category language ("a Manager is an Employee") with no shared messages named.
- **Counter-indication:** None; the taxonomy test (POODR-6.3) is still necessary — it is just not sufficient.
- **Locator:** §6.1, §6.2.4

### POODR-6.3 Require a true generalization–specialization ("is-a") relationship
- **Rule:** Before creating a hierarchy, confirm the subclass is *everything the superclass is, plus more*, and that any object expecting the superclass can use the subclass "in blissful ignorance of its actual class." Two things must both hold: the relationship must genuinely be generalization–specialization, and the coding techniques must be correct.
- **Rationale:** Unknown messages delegate upward, so the subclass necessarily inherits the superclass's entire public interface and must respond appropriately to all of it. Break this and callers must learn the hierarchy's quirks.
- **Trigger:** A candidate subclass that would need to override an inherited method to do nothing, return null, or raise "not applicable"; a subclass for which some inherited accessor is meaningless.
- **Counter-indication:** None. If the relationship fails, use composition or a duck type.
- **Locator:** §6.2.4, §6.4

### POODR-6.4 Never subclass a concrete class that was not written to be inherited from
- **Rule:** Do not put a new subclass under an existing concrete class. First separate that class's general behaviour from its specific behaviour; only an abstract superclass may be inherited from.
- **Rationale:** §6.3's `MountainBike` inherits general *and* road-specific behaviour indiscriminately and ends up a "confusing mishmash" — right size, wrong tires, spurious tape. The class "contains behavior that is appropriate for both a peer and a parent" of the new subclass.
- **Trigger:** `class B extends A` where `A` is instantiated directly anywhere in the codebase, or where `A`'s name is generic but its behaviour encodes one specific case.
- **Counter-indication:** Inheriting from framework base classes explicitly designed for extension is a different situation. (inference)
- **Locator:** §6.3

### POODR-6.5 Respect the single-inheritance constraint
- **Rule:** A class gets exactly one superclass. Spend it on the single most important variation axis; everything else must be composition, a duck type, or a module/mixin.
- **Rationale:** Multiple inheritance raises unanswerable questions (which parent receives the forward; whose implementation wins) and "things get complicated quickly," so most OO languages, Ruby included, provide single inheritance.
- **Trigger:** A design where a class would need to inherit from two hierarchies; a hierarchy being subdivided along a second, orthogonal dimension.
- **Counter-indication:** None in a single-inheritance language.
- **Locator:** §6.2.4

### POODR-6.6 Do not use classical inheritance to share code among duck types
- **Rule:** Roles cut across class boundaries; do not force role implementers into a common superclass to share implementation. Use modules/mixins (Ch 7) instead.
- **Rationale:** "Because duck types cut across classes, they do not use classical inheritance to share common behavior." Forcing them into a hierarchy spends the single inheritance slot on a role rather than on the object's primary identity.
- **Trigger:** A proposed abstract base class whose only content is the role's method, with implementers that are otherwise unrelated.
- **Counter-indication:** None.
- **Locator:** §6.2.4

### POODR-6.7 A category-holding attribute that selects behaviour means a missing subclass
- **Rule:** When an object branches on an attribute holding its own `style`/`type`/`category`/`kind` to decide what to do, the class contains multiple embedded types. Extract them into subclasses of a common abstraction.
- **Rationale:** The antipattern of §6.2.2, enumerated: every new value forces an edit; a permissive `else` default silently mishandles unknown values; defaults get duplicated across branches; per-branch attributes make the object's own accessors unreliable; the class acquires multiple responsibilities and multiple reasons to change and stops being reusable.
- **Trigger:** A field named `style`, `type`, `category`, `kind`, `mode`, `variant`, `flavor`; `if (this.type === …)` anywhere in a method; two constructor-argument groups that are mutually exclusive.
- **Counter-indication:** §6.2.2 concedes the pattern is "sometimes innocent and occasionally defensible" — it *might* be exposing a costly flaw. Treat it as a strong signal requiring justification, not an automatic refactor. Also: if the branch chooses among *unrelated collaborators* rather than among versions of self, it is a duck (Ch 5), not a subclass.
- **Locator:** §6.2.2, §6.2.3

### POODR-6.8 Callers checking a category attribute is the same defect one level out
- **Rule:** If objects holding your instance are tempted to check `style` before sending a message, the leak has already happened; fix the model, not the callers.
- **Rationale:** §6.2.2 notes callers "may be tempted to check style before sending it `tape_color` or `rear_shock`" because it is impossible to predict which parts a given instance has initialized. §6.4.2 generalises this: untrustworthy hierarchies force callers to encode their quirks, often by explicitly checking classes, leaking structure across the application.
- **Trigger:** Grep for the category field's name outside its own class.
- **Counter-indication:** None.
- **Locator:** §6.2.2, §6.4.2

### POODR-6.9 Prefer three concrete cases before committing to a hierarchy; two is workable, one is not
- **Rule:** Never create an abstract superclass with only one subclass. With two known cases you may proceed if the duplication would be expensive; with three, your odds of finding the right abstraction improve dramatically. Wait if you can.
- **Rationale:** Creating a hierarchy has costs; the way to minimize them is to maximize the chance of getting the abstraction right *before* subclasses depend on it. Deferring means duplicated code between the concrete classes — so the decision hinges on how soon a third case is expected versus how much the duplication will cost. "You should wait, if you can, but don't fear to move forward based on two concrete cases if this seems best."
- **Trigger:** A proposal to create an abstract base "for future flexibility" with one implementation; a hierarchy planned before the second real requirement exists.
- **Counter-indication:** Duplication that would need to change every day argues for proceeding at two cases.
- **Locator:** §6.4.1, §6.6

### POODR-6.10 Push everything down, then promote abstractions up — never demote concretions
- **Rule:** To extract an abstract superclass from a concrete class: rename the concrete class to its true specific name, make it a subclass of a new empty superclass containing *all* of the old code, then move abstractions upward one at a time. Do not start from the concrete class and try to push the specific bits down.
- **Rationale:** The asymmetry of failure. **Promotion failure** (leaving an abstraction behind in one subclass) surfaces the moment a second subclass needs it, and the fix is forced by every programmer's aversion to duplication — low consequence. **Demotion failure** (leaving a concretion behind in the superclass) makes subclasses stop being true specializations, produces an untrustworthy hierarchy whose quirks leak into every caller — widespread and severe. Decide by asking "what will happen *when* I'm wrong?", counting both the cost to implement and the cost to correct.
- **Trigger:** Any "extract base class" refactoring; a superclass containing a method that only some subclasses use.
- **Counter-indication:** None. The intermediate state (superclass too empty, one subclass broken) is expected and temporary.
- **Locator:** §6.4.1, §6.4.2

### POODR-6.11 Rename before you restructure
- **Rule:** When a generic class turns out to model one specific case, rename it to the specific name and give the generic name to the new abstraction.
- **Rationale:** "The problem here started with the names of these classes." `Bicycle` was a fine name while every bicycle was a road bike; once `MountainBike` exists, the name implies an inheritance relationship that the code does not honour. Correct names make the intended structure legible before any behaviour moves.
- **Trigger:** A class whose name is broader than its contents; a new sibling type whose name reads as a specialization of an existing class name.
- **Counter-indication:** Do not pre-emptively name for hypothetical specializations; the generic name is "sufficient unto the day" while only one kind exists.
- **Locator:** §6.4

### POODR-6.12 Convert hard-coded specifics into messages before promoting them
- **Rule:** A method that mixes universal structure with specific values cannot be promoted as is. First replace embedded literals with attributes/accessors and default-supplying methods; then promote the structure and leave the specifics in the subclasses.
- **Rationale:** `RoadBike#spares` mixed chain/tire values (universal concepts, road-specific values) with `tape_color` (road-only concept). Untangling is a prerequisite, not a nicety. "The code for similar things should follow a similar pattern" — treat all promoted attributes uniformly.
- **Trigger:** A candidate-for-promotion method containing string/number literals, or referencing attributes that only some subclasses have.
- **Counter-indication:** None.
- **Locator:** §6.4.3

### POODR-6.13 Use the template method pattern to define the algorithm in the superclass
- **Rule:** Put the common structure/algorithm in the abstract superclass and let it *send messages* at every point where subclasses may contribute. Subclasses specialize by implementing those matching methods, never by re-implementing the structure.
- **Rationale:** The superclass owns the shape; subclasses own only the differences. New subclasses then need to implement template methods and nothing else, which is why the final `RecumbentBike` is trivially writable by someone who does not know the application.
- **Trigger:** Two subclasses with near-identical methods differing at a few points; a superclass method with a `switch` on subclass identity; a default value written as a literal inside shared code.
- **Counter-indication:** Every template method you send incurs POODR-6.14's obligation; don't create hooks for variation you don't have.
- **Locator:** §6.4.4

### POODR-6.14 Implement every template method you send — including as an explicit raise
- **Rule:** Any class using the template method pattern must supply an implementation for every message it sends to itself for specialization. Where there is no sensible default, implement it to raise `NotImplementedError` with a message naming the offending class.
- **Rationale:** The superclass otherwise imposes a requirement that is invisible from reading it. The original designer never hits the failure; the future programmer adding `RecumbentBike` gets an obscure NameError far from the cause. The explicit raise is "useful documentation for those who can be relied upon to read it and useful error messages for those who cannot."
- **Trigger:** A superclass sends `this.someHook()` with no declaration or implementation of `someHook`; an abstract member that exists only in a doc comment.
- **Counter-indication:** None. Note the tension with Ch 7's "Insist on the Abstraction": a *subclass* overriding a method to raise "does not implement" is a smell about the abstraction; a *superclass* raising for an unimplemented template method is the prescribed practice here.
- **Locator:** §6.4.5

### POODR-6.15 Prefer hook methods to requiring subclasses to send `super`
- **Rule:** Do not design a hierarchy in which subclasses must override a method and call `super` to participate. Instead have the superclass send purpose-built hook messages (`post_initialize`, `local_spares`) that exist solely as contribution points, implement them as harmless no-ops/empty results, and let subclasses override only those.
- **Rationale:** Requiring `super` pushes algorithm knowledge down into subclasses, duplicates the same `super` send across every subclass, and invites omission. A subclass that forgets `super` in the constructor silently gets uninitialized state — an error manifesting far from its cause; one that forgets it in a value-returning method produces a quietly wrong result that surfaces only in production. "When a subclass sends `super`, it's effectively declaring that it knows the algorithm; it depends on this knowledge" — so algorithm changes break subclasses whose specializations were never affected.
- **Trigger:** `super.foo()` in a subclass; a documented requirement that subclasses "must call super"; a subclass overriding a method it does not actually want to replace.
- **Counter-indication:** §7.2.5 (outside this chapter) notes hook methods only solve this for *one* level: a sub-subclass must go back to overriding the hook and sending `super`. That limitation is one of the reasons for shallow hierarchies.
- **Locator:** §6.5.1, §6.5.2

### POODR-6.16 Subclasses should own *what* they contribute, never *when* it happens
- **Rule:** After hooking, a subclass should contain only its specializations — no constructor, no algorithm, no ordering knowledge. It should not know which object sends the hook or at what point.
- **Rationale:** `RoadBike` loses `initialize` entirely: "RoadBike is still responsible for what initialization it needs but is no longer responsible for when its initialization occurs." Putting timing control in the superclass means the algorithm can change without forcing changes on subclasses. Nothing even requires the hook to be sent during construction.
- **Trigger:** A subclass whose methods contain sequencing, or that reads state the superclass sets, or that must be called in a particular order relative to the parent.
- **Counter-indication:** None.
- **Locator:** §6.5.2

### POODR-6.17 Judge a hierarchy by how easily a stranger can add a subclass
- **Rule:** The finished hierarchy's test is whether someone unfamiliar with the application can write a correct new subclass by implementing the template methods alone. If the new subclass is "regular and predictable… off an assembly line," the design is right.
- **Rationale:** Stated as inheritance's greatest strength. It also operationalises every earlier rule: a stranger can only succeed if the abstraction is clean (POODR-6.10), the requirements are declared (POODR-6.14), and no `super` sends are needed (POODR-6.15).
- **Trigger:** Reviewing a hierarchy — try writing a new subclass from the superclass's public surface alone and see what you have to read to succeed.
- **Counter-indication:** None.
- **Locator:** §6.5.2, §6.6

### POODR-6.18 Choose designs by the cost of being wrong, not just the cost of being right
- **Rule:** For every design decision, price both the cost to implement it and the cost to change it when it turns out wrong; prefer the alternative whose failure mode is cheap and self-announcing.
- **Rationale:** The generalised form of POODR-6.10's argument, stated explicitly in §6.4.2 as "What will happen when I'm wrong?" — "Every decision you make includes two costs: one to implement it and another to change it when you discover that you were wrong."
- **Trigger:** Any structural decision with two plausible options.
- **Counter-indication:** None.
- **Locator:** §6.4.2

### POODR-6.19 Enforce abstractness by convention where the language won't
- **Rule:** An abstract superclass exists solely to be subclassed; it should never be instantiated. Where the language cannot enforce this, rely on clear naming, documentation, and good sense.
- **Rationale:** Java has `abstract`; Ruby has no such keyword and enforces nothing — "only good sense prevents other programmers from creating instances of `Bicycle`; in real life, this works remarkably well."
- **Trigger:** `new AbstractThing(...)` anywhere; an abstract class with a fully working constructor and no unimplemented template methods.
- **Counter-indication:** None. (inference) In TypeScript the `abstract` keyword *does* enforce it — use it.
- **Locator:** §6.4.1

## Vocabulary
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

## Smells and diagnostics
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

## Procedures

### P6.A Refactor a concrete class with embedded types into a hierarchy
1. Confirm the diagnosis: a category attribute selects behaviour, the kinds share most behaviour, and they differ along one axis (POODR-6.1, POODR-6.7).
2. Confirm the "is-a" relation holds for every intended subclass (POODR-6.3), and that you have at least two — preferably three — real cases (POODR-6.9).
3. **Rename** the existing class to the specific thing it actually models (`Bicycle` → `RoadBike`) and create a new, essentially empty abstract class under the generic name (POODR-6.11).
4. Make every concrete class a subclass of the new abstract class. Expect the newer siblings to break; this state is intentional (POODR-6.10).
5. Promote the simplest shared attribute first (`size`): move the accessor and its initialization up, and have subclasses delegate to the parent constructor for now.
6. For each remaining candidate method: split it into universal structure and specific values (POODR-6.12). Replace literals with attributes; replace differing defaults with sends to `default*` methods.
7. Promote the structure to the superclass, leaving specifics behind as overrides/defaults.
8. Implement every template method in the superclass, raising with a class-naming message where no default is sensible (POODR-6.14).
9. Convert every remaining `super` requirement into a hook: superclass sends `postInitialize(opts)` / `localSpares()` etc., with no-op defaults; subclasses override the hooks and delete their constructors and algorithm methods (POODR-6.15, POODR-6.16).
10. Verify: no subclass sends `super`; no subclass contains sequencing; the superclass is never instantiated; a stranger could write the next subclass from the superclass alone (POODR-6.17).

### P6.B Decide: duck type, subclass, or neither
1. Does the branch examine *another object's* class/kind to pick which message to send? → duck type (Ch 5).
2. Does the branch examine an attribute holding *self's own* category to pick what to do? → subclass (POODR-6.7).
3. Do the candidate types share substantial *behaviour* and differ along one axis, with a true is-a relation? → inheritance. If they share only an interface → duck type. If they share implementation but not identity → module/mixin/composition (Ch 7).
4. Would the class need two superclasses? → single inheritance forbids it; pick the primary axis, compose the rest (POODR-6.5).
5. Do you have fewer than two concrete cases? → do nothing yet (POODR-6.9).

### P6.C Review an existing hierarchy
1. Look for concrete remnants in the superclass: any member meaningful to only some subclasses (demotion failure — POODR-6.10).
2. Look for stranded abstractions: identical code in two or more subclasses (promotion failure — cheap, promote it).
3. List every message the superclass sends to itself; confirm each is implemented or explicitly raises (POODR-6.14).
4. Grep subclasses for `super`; each occurrence is a candidate hook (POODR-6.15).
5. Grep the whole codebase for class checks against members of the hierarchy — evidence that the hierarchy is untrustworthy and its quirks have leaked (POODR-6.8, §6.4.2).
6. Check for overrides that disable behaviour — the is-a test failing (POODR-6.3).
7. Count depth and breadth; deep chains defeat hook methods (see Ch 7 cross-reference).

## TypeScript translation notes

**The mechanism.** TS/JS `class ... extends` is prototypal delegation with classical syntax; the chapter's model — unanswered messages travel up the chain — is literally how the prototype chain works. §6.1 names JavaScript's prototypal inheritance explicitly as another automatic-delegation mechanism. Everything in this chapter transfers directly.

**`abstract` is enforced — use it.** Where Ruby relies on good sense (POODR-6.19), TS gives you real enforcement, which also subsumes POODR-6.14's raise:
```ts
abstract class Bicycle {
  readonly size?: string; readonly chain: string; readonly tireSize: string;
  constructor(opts: BikeOpts) {
    this.size = opts.size;
    this.chain = opts.chain ?? this.defaultChain();
    this.tireSize = opts.tireSize ?? this.defaultTireSize();
    this.postInitialize(opts);            // hook
  }
  protected defaultChain(): string { return '11-speed'; }
  protected abstract defaultTireSize(): string;   // compile-time NotImplementedError
  protected postInitialize(_opts: BikeOpts): void {}   // no-op hook
  protected localSpares(): Record<string, unknown> { return {}; }
  spares() { return { tireSize: this.tireSize, chain: this.chain, ...this.localSpares() }; }
}
```
`abstract` members are checked at compile time, so the `RecumbentBike` failure of §6.4.5 becomes a build error naming the class — strictly better than the runtime raise, and it satisfies POODR-6.14 by construction. Note the asymmetry: mark as `abstract` what has no sensible default; give a real implementation to what does (`defaultChain`).

**The constructor-hook hazard is worse in TS/JS than in Ruby.** `postInitialize` called from the base constructor runs *before* the subclass's own field initializers and before its constructor body, so subclass fields assigned via property initializers or constructor parameter properties will be overwritten (or read as `undefined`) after the hook runs. Options: (a) have the hook *return* the subclass's contribution rather than assign fields (`protected abstract localFields(opts): Partial<X>`), (b) assign only inside the hook and declare those fields with `declare`/definite-assignment, or (c) use a static factory that constructs then invokes the hook. (inference — the book's Ruby code has no equivalent hazard because Ruby has no field initializers running after `super`.) Do not solve it by reintroducing subclass constructors that call `super` — that reinstates POODR-6.15.

**`super` in TS.** TS *requires* `super(...)` in any subclass constructor that has one — which is exactly the booby trap of §6.5.1, except the compiler catches the constructor case. It does **not** catch the value-returning case: a subclass overriding `spares()` and forgetting `super.spares()` compiles fine and returns a quietly wrong object. That is the failure the mechanic discovers at the roadside, and the reason POODR-6.15 still applies with full force in TS: prefer `localSpares()` hooks over `super.spares()` merges.

**Where the smell hides in TS/JS specifically**
- A `type: 'road' | 'mountain'` discriminant on a *class* (not a data type) is POODR-6.7 exactly. See Ch 5's notes for when a discriminated union is legitimate: unions are for *data shapes*; a category field on an object with behaviour is a missing subclass.
- Optional constructor options that are mutually exclusive by kind (`{ tapeColor?, frontShock? }`) are the "unreliable accessors" smell; each group belongs to a subclass and its own options type.
- `protected` marks the template/hook surface, distinguishing "the contract with subclasses" from "the public interface" — a distinction Ruby's example leaves implicit. Use it: hooks and defaults `protected`, algorithm `public`.
- `override` (with `noImplicitOverride`) makes accidental non-overrides and stale hook names into compile errors; enable it in any codebase with hierarchies.

**Composition is usually the better TS default.** (inference — outside this chapter, consistent with its cost framing and with Ch 7.) TS/JS make composition, higher-order functions, and interface-based roles cheap, and the single-inheritance constraint (POODR-6.5) bites hard. Apply the chapter's recipe when the criteria are genuinely met — related types, one variation axis, substantial shared behaviour, true is-a, at least two real cases — and prefer a role interface plus an injected strategy otherwise. The template-method pattern itself translates to composition almost verbatim: the superclass's algorithm becomes a function that takes a `{ defaultTireSize, localSpares }` strategy object, which sidesteps the constructor-hook hazard and the single-inheritance limit at the cost of some ceremony.

**Diagnostics that are mechanically checkable in TS**
- superclass member used by only some subclasses → demotion failure (POODR-6.10)
- identical method bodies in sibling subclasses → stranded abstraction, promote
- `super.` in any non-constructor subclass method → hook candidate (POODR-6.15)
- `instanceof` against any member of the hierarchy anywhere in the codebase → leaked quirks / untrustworthy hierarchy (POODR-6.8)
- an override whose body is `{}`, `return null`, or `throw new Error('not supported')` → is-a failure (POODR-6.3)
- an `abstract class` with exactly one `extends` → premature hierarchy (POODR-6.9)

## Quotable
- "Inheritance is, at its core, a mechanism for automatic message delegation." — §6.1
- "Subclasses are thus specializations of their superclasses." — §6.2.4
- "The general rule for refactoring into a new inheritance hierarchy is to arrange code so that you can promote abstractions rather than demote concretions." — §6.4.2
- "Any class that uses the template method pattern must supply an implementation for every message it sends." — §6.4.5
- "Always document template method requirements by implementing matching methods that raise useful errors." — §6.4.5

## Cross-references
- **Ch 3, Managing Dependencies** — supplies the definition of *abstract* ("disassociated from any specific instance") that §6.4.1 reuses for abstract classes.
- **Ch 4, Creating Flexible Interfaces** — UML sequence diagrams; §6.2.5 introduces class diagrams as the structural counterpart. The abstract superclass's public interface (`spares`, `size`) is designed by Ch 4's rules; the template/hook surface is a *second*, subclass-facing interface (TS: `protected`).
- **Ch 5, Reducing Costs with Duck Typing** — the sibling antipattern. §6.2.2 states the equivalence explicitly: a class is "merely a specific case of an attribute that holds the category of self," so `case`-on-class (Ch 5) and `if`-on-`style` (Ch 6) are the same pattern; one reveals a missing duck, the other a missing subclass. Both are the sender saying "I know who you are, and because of that, I know what you do." §5.1.4 lists inheritance as another route to polymorphism.
- **Ch 7, Sharing Role Behavior with Modules** — the sequel. Where duck types share *implementation* (§6.2.4, §6.6 forward references). Also, outside this chapter's text: §7.2.1 formally names the two antipatterns (a `type`/`category` variable selecting messages to self → inheritance; a sender checking a receiver's class → duck type); §7.2.2 "Insist on the Abstraction" — all superclass code must apply to every subclass, and subclasses overriding to raise "does not implement" indicate a faulty abstraction; §7.2.3 "Honor the Contract" — subclasses promise substitutability (Liskov); §7.2.5 notes hook methods only decouple *one* level of hierarchy (a sub-subclass must again send `super`); §7.2.6 "Create Shallow Hierarchies" — the shallow/narrow shape criterion, and the guidance that objects meeting these criteria are the ones inheritance suits. Treat those four as the completion of "when inheritance is appropriate"; Ch 6 itself gives only the is-a test, the single-inheritance constraint, and the two-or-three-cases rule.
- **Ch 9, Designing Cost-Effective Tests** — (inference) testing a hierarchy means testing the abstract superclass's algorithm once and each subclass's specializations separately, plus a shared "behaves like a Bicycle" suite mirroring Ch 5's role tests.
