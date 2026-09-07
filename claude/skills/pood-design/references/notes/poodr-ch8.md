# POODR Ch8 — Combining Objects with Composition
Source: chapters/poodr-ch8.txt

## Thesis
Composition combines distinct parts into a whole that is *more than the sum of its parts*
(Beethoven's Fifth contains the notes but is not the notes). The containing object relates to
its parts by **has-a**, and — crucially — it talks to them through an **interface**: `Part` is a
role, and the whole collaborates with anything that plays it. Composition buys structural
independence (no hierarchy dependency, pluggable parts, small transparent objects) at the price
of explicit message delegation and a whole that is harder to see. The chapter converts the
Chapter 6 Bicycle inheritance hierarchy into `Bicycle` has-a `Parts` has-many `Part`, adds a
`PartsFactory` to isolate manufacturing knowledge, and closes with the book's decision
framework: **is-a → inheritance, behaves-like-a → duck type (module), has-a → composition**,
with a default bias toward composition because it carries far fewer built-in dependencies.

## Section map
- **8.1 Composing a Bicycle of Parts** — 8.1.1 Updating the Bicycle Class (delegate `spares` to
  an injected `parts`); 8.1.2 Creating a Parts Hierarchy (move the old inheritance wholesale into
  `Parts`/`RoadBikeParts`/`MountainBikeParts` — a small change that reveals how little
  bicycle-specific code ever existed).
- **8.2 Composing the Parts Object** — naming `Part` vs `Parts`; 8.2.1 Creating a Part (`Parts`
  becomes a wrapper over an array of `Part`-role objects; `spares` becomes a filter);
  8.2.2 Making the Parts Object More Like an Array (the `size` failure, the slippery slope, the
  `Parts < Array` trap where `+` returns an `Array`, and the middle-ground `Forwardable` +
  `Enumerable` solution).
- **8.3 Manufacturing Parts** — config as a 2-D array; 8.3.1 Creating the PartsFactory (the
  factory owns the config structure); 8.3.2 Leveraging the PartsFactory (once the factory owns
  the `needs_spare` default, `Part` collapses to an `OpenStruct`).
- **8.4 The Composed Bicycle** — 54 lines replace the 66-line hierarchy; a new bike type costs
  3 lines of config instead of 19 lines of code. Sidebar: **Aggregation: A Special Kind of
  Composition** (delegation vs composition vs aggregation).
- **8.5 Deciding between Inheritance and Composition** — 8.5.1 Accepting the Consequences of
  Inheritance (benefits/costs); 8.5.2 Accepting the Consequences of Composition
  (benefits/costs); 8.5.3 Choosing Relationships (the masters' quotes; is-a / behaves-like-a /
  has-a).
- **8.6 Summary** — the techniques are tools; skill comes from practice, cheerful acceptance of
  error, detachment from past decisions, and merciless refactoring.

## Rules

### POODR-8.1 Default to composition; make inheritance justify itself
- **Rule:** Faced with a problem composition can solve, be biased toward composition. If you
  cannot *explicitly defend* inheritance as the better solution, use composition.
- **Rationale:** Composition contains far fewer built-in dependencies than inheritance and "is
  very often the best choice" (§8.5). Inheritance is a better solution only when it "provides
  high rewards for low risk."
- **Trigger:** Any design decision framed as "should this extend X?"; any proposal to add a
  subclass; any shared-behaviour need where a collaborator object would also work.
- **Counter-indication:** Genuine is-a specialization in a small, static, obvious hierarchy you
  control (POODR-8.13).
- **Locator:** §8.5 opening.

### POODR-8.2 Model has-a as composition and give the whole a real collaborator object
- **Rule:** When an object's responsibilities are dominated by "holding and coordinating things
  it has", create an object for the collection, inject it, and delegate the relevant messages
  to it.
- **Rationale:** Bicycle was responsible for `spares`; bicycles *have* parts, so the
  bicycle–parts relationship "quite naturally feels like composition". Afterwards Bicycle has
  exactly three responsibilities: know its size, hold its Parts, answer `spares` (§8.1.1).
- **Trigger:** A class whose fields and methods are mostly about a set of subordinate things; a
  superclass that turned out to contain almost nothing about its own subject (§8.1.2's
  revelation: "how little Bicycle-specific code there was to begin with").
- **Counter-indication:** Don't create a collection object for a single scalar attribute.
- **Locator:** §8.1.1; §8.1.2; Figures 8.1–8.2.

### POODR-8.3 Tighten the constructor once a class stops being abstract
- **Rule:** When a class stops being an abstract superclass that must tolerate many possible
  arguments, change its initializer to specify the exact keyword arguments it accepts.
- **Rationale:** Abstract bases accept option bags because subclasses vary; a concrete composed
  object should state its actual requirements (§8.1.1: `initialize(size:, parts:)`).
- **Trigger:** A refactor that removes subclasses; a constructor still taking `**opts`/`Partial<>`
  after the variation moved elsewhere.
- **Counter-indication:** None. (inference) In TS this is the move from
  `constructor(opts: Partial<BikeOpts>)` to a required, explicit parameter object type.
- **Locator:** §8.1.1.

### POODR-8.4 Refactor in stages; a mechanical move can be worth it for what it reveals
- **Rule:** It is legitimate to take an intermediate step that is barely an improvement, if it
  isolates the problem and makes the next refactoring obvious.
- **Rationale:** Flinging the old hierarchy into `Parts`/`RoadBikeParts`/`MountainBikeParts`
  "wasn't a big change, and it isn't much of an improvement" — but it made obvious that the code
  was all about individual parts, and "the Parts hierarchy now cries out for another
  refactoring" (§8.1.2).
- **Trigger:** You can see the destination but not a safe single step to it.
- **Counter-indication:** Don't stop at the intermediate state and call it done.
- **Locator:** §8.1.2 closing.

### POODR-8.5 Give the collection and its members distinct, precise names
- **Rule:** Name the collection and the member deliberately (`Parts` / `Part`) and, when
  discussing them, follow the class name with the word "object", pluralizing "object" as needed
  ("a Parts object may contain many Part objects").
- **Rationale:** Sloppy naming makes conversation — and therefore design — impossible. Avoiding
  the collision by choosing different names may cost expressiveness and introduce new confusion;
  the precision of communication is "a worthy goal in itself" (§8.2).
- **Trigger:** Introducing a member class alongside an existing collection class, or vice versa.
- **Counter-indication:** None.
- **Locator:** §8.2 opening.

### POODR-8.6 The parts of a composed object are roles, not classes
- **Rule:** Think of the contained objects as *playing the Part role*, not as instances of a
  `Part` class. They need only respond to the role's messages (`name`, `description`,
  `needs_spare`).
- **Rationale:** "Composition tells you to think of them as objects that play the Part role.
  They don't have to be a kind-of the Part class, they just have to act like one" (§8.2.1).
  This is what lets the class disappear entirely later (POODR-8.9) and what lets an
  inheritance-based `Shock` plug straight in (§8.5.3).
- **Trigger:** Code or types that require a specific concrete class for a part; a factory that
  hard-codes the member class with no override point.
- **Counter-indication:** None; even when a concrete class exists, program against the role.
- **Locator:** §8.2.1 closing; §8.4; §8.5.3 "Use Inheritance for is-a Relationships".

### POODR-8.7 Don't half-impersonate a built-in collection
- **Rule:** A wrapper object that *looks* like an array will be *treated* like one. Either accept
  that it is not one, or make everything it claims to do actually work — but do not subclass the
  language's collection type to fake it.
- **Rationale:** The progression in §8.2.2: (1) plain `Parts` answers only `spares`/`parts` —
  `parts.size` fails; (2) delegate `size` only — starts a slippery slope toward `each`, `sort`,
  "everything else in Array... this never ends"; (3) `class Parts < Array` — inherits `+`, but
  `+` returns a plain `Array`, so `combo_parts.spares` fails; you have "swapped one problem for
  another". Middle ground: delegate `size` and `each` to the internal array and include
  `Enumerable`, so `Parts` gets traversal/search, does not pretend to support `+`, and
  "obligingly raises errors when you mistakenly treat it like an actual Array" — "at least
  everything that it claims to do actually works."
- **Trigger:** `class X extends Array`; a wrapper growing one forwarded collection method at a
  time; a caller doing `wrapper.length` and getting `undefined`.
- **Counter-indication:** The book explicitly allows the cheaper options when you know the
  context: the original bare `Parts` "may be good enough"; if you need `size` and size alone,
  add just that; and if you can tolerate confusing errors or are certain you'll never hit them,
  subclassing Array and walking quietly away is a (grudging) option. "There is no perfect
  solution."
- **Locator:** §8.2.2, Listings 8.8–8.13.

### POODR-8.8 Introduce a factory when knowledge of how to assemble valid objects is leaking
- **Rule:** When several places must know which specific parts go together and how to construct
  them, move that knowledge into a factory: an object whose public responsibility is to produce
  the composed object from a terse description.
- **Rationale:** "Somewhere in your application, some object had to know how to create these Part
  objects. And here... this place has to know that these four specific objects go with mountain
  bikes. This is a lot of knowledge, and it can easily leak all over your application" (§8.3).
  Although there are many individual parts, there are only a few valid combinations. The factory
  plus the config arrays "isolates all the knowledge needed to create a valid Parts" —
  information previously dispersed throughout the application (§8.3.1).
- **Trigger:** Construction of the same cluster of collaborators repeated in more than one place;
  call sites that must know both *which* parts and *which order/shape*; test setup duplicating
  production assembly.
- **Counter-indication:** None stated. (inference) A single construction site with no valid-combination
  knowledge does not need a factory. Note also POODR-8.19: don't flinch at the word.
- **Locator:** §8.3–§8.3.1.

### POODR-8.9 The factory owns the config's structure — and therefore must be the only maker
- **Rule:** A factory is allowed (and expected) to know the internal structure of its
  configuration data and the domain defaults for the objects it builds. In exchange, once you
  commit to that terse structure, *all* instances must be created through the factory.
- **Rationale:** Because `PartsFactory` understands the config's internals, the config can be a
  bare 2-D array rather than a hash — very terse. "To create new Parts via any other mechanism
  requires duplicating the knowledge" encoded in the factory (§8.3.1). When the factory takes
  over the `needs_spare: true` default, that line becomes "the only place in the application
  that defaults needs_spare to true, so PartsFactory must be solely responsible for
  manufacturing Parts" (§8.3.2).
- **Trigger:** A second construction path for an object whose factory exists; a default value
  duplicated in both the factory and the member class.
- **Counter-indication:** The terse positional config is only safe *because* one object decodes
  it — if you need multiple decoders, use a self-describing structure instead.
- **Locator:** §8.3.1 (two consequences); §8.3.2.

### POODR-8.10 Let the factory absorb behaviour until the member class can vanish
- **Rule:** After the factory owns construction and defaults, re-examine the member class. If
  nothing meaningful remains, delete it and have the factory build a simple attribute bundle
  that plays the role.
- **Rationale:** Once the `needs_spare` default moved out, "there's almost nothing left in Part";
  the class was replaced with an `OpenStruct` — "this simplifies the code and you may never
  again need anything as complicated as what you currently have" (§8.3.2). The role survives; the
  class does not need to.
- **Trigger:** A class with only a constructor and readers, whose one policy has moved elsewhere.
- **Counter-indication:** If a part variant needs real behaviour (the six `Shock`s of §8.5.3),
  keep/introduce a class — the factory can be extended to name the class per part. Also (inference)
  losing the named type loses compile-time checking in TS; see the translation notes.
- **Locator:** §8.3.2; Listings 8.17–8.19.

### POODR-8.11 Score inheritance's benefits against Chapter 2's four goals — and remember they are two-sided coins
- **Rule:** Claim inheritance's benefits only for a *correctly modelled* hierarchy; for each
  benefit, explicitly consider its flip side before committing.
  - **Reasonable** — height acts as a lever: big behaviour changes from small code changes.
    *Flip side:* the very high cost of changes near the top of an incorrectly modelled hierarchy —
    "small changes break everything."
  - **Usable** — open–closed: a new subclass requires no changes to existing code.
    *Flip side:* impossibility of adding behaviour when new subclasses represent a *mixture of
    types* (the recumbent mountain bike); "You cannot reuse existing behavior without changing it."
  - **Exemplary** — the hierarchy teaches the next programmer how to extend it.
    *Flip side:* chaos when novices extend an inadequate hierarchy that ought to be refactored;
    lacking the skill, they duplicate code or add dependencies on class names, worsening the
    problem.
  - (Transparency is the goal inheritance does *not* claim.)
- **Rationale:** §8.5.1 in full; "Imagine reasonable, usable, and exemplary as two-sided coins."
- **Trigger:** Any argument for inheritance that cites its benefits — demand the correctness
  premise, and ask "what will happen when I'm wrong?"
- **Counter-indication:** The benefits are real when the model is right: `Integer`/`Float` under
  `Numeric` is "exactly right" — a genuinely parsimonious way to organize code.
- **Locator:** §8.5.1.

### POODR-8.12 Weigh the consequences of being wrong, not just the odds
- **Rule:** Before choosing inheritance, ask what happens when the model turns out to be wrong.
  Prefer arrangements where the cost of changing your mind is low.
- **Rationale:** Inheritance "is a place where the question 'What will happen when I'm wrong?'
  assumes special importance." Subclasses are bound "irrevocably and by design" to the classes
  above them; the built-in dependencies amplify the effects of superclass modifications —
  "enormous, broad-reaching changes of behavior can be achieved with very small changes in code.
  This is true, for better or for worse, whether you come to regret it or not" (§8.5.1). Two
  distinct fears: (a) you were fooled into using inheritance for the wrong kind of problem and
  will later be forced to duplicate or restructure code; (b) even if it fits *your* problem,
  other programmers who want your behaviour may not tolerate the dependencies inheritance
  demands.
- **Trigger:** A hierarchy proposal in a volatile domain; a domain you do not know intimately;
  code destined for a wide audience.
- **Counter-indication:** In-house code in a domain you know intimately can support a confident
  bet (§8.5.1 closing). The `Shock` example is the model: low risk of being wrong *and* low cost
  if you are (§8.5.3).
- **Locator:** §8.5.1 "Costs of Inheritance".

### POODR-8.13 Use inheritance for is-a relationships — small, static, obvious specialization
- **Rule:** Model with classical inheritance when a *small set* of real-world objects falls
  naturally into a *static, transparently obvious* specialization hierarchy: the variants are far
  more alike than different, the shared kind is at the core of their identity, and they exist in
  no more atomic category. Keep the resulting hierarchy shallow and narrow.
- **Rationale:** The six near-identical shocks: "The most accurate and descriptive statement that
  you can make about any one of the variants is that it is-a shock." The hierarchy's small size
  makes it understandable, intention revealing, easily extendable; risk of being wrong is low and
  the cost of changing your mind is also low (§8.5.3). Supporting maxims: "Inheritance is
  specialization" (Meyer); inheritance is best when you use most of the old code and add
  relatively small amounts of new code (GoF).
- **Trigger:** Several variants differing "slightly in cost and behavior"; a domain noun that is
  clearly the leaf category.
- **Counter-indication:** **Reassess if requirements change.** If the kinds explode, if modelling
  new variants requires dramatically expanding the hierarchy, or if new variants don't
  conveniently fit the existing code, reconsider alternatives at that time. Also: avoid
  frameworks that require *users* to subclass your objects to gain behaviour — their objects may
  already be in a hierarchy (§8.5.1).
- **Locator:** §8.5.3 "Use Inheritance for is-a Relationships"; §8.5.1 closing.

### POODR-8.14 Use duck types for behaves-like-a relationships
- **Rule:** When many different objects must play a common role, define the role's interface as a
  duck type and provide an implementation for every player. If the role has shared behaviour,
  put it in a module so players need not duplicate code.
- **Rationale:** Two recognition tests (§8.5.3): (1) **the role is not the object's main
  responsibility** — "a bicycle behaves-like-a schedulable but it is-a bicycle"; (2) **the need
  is widespread** — many otherwise unrelated objects want to play it. Design the role "from the
  outside", from the point of view of a *holder* of a role player: the holder expects the
  interface and the contract, and all players are alike in meeting those expectations.
- **Trigger:** Cross-cutting capability names — schedulable, preparable, printable, persistable;
  the same secondary capability appearing on classes with nothing else in common.
- **Counter-indication:** Some roles consist only of their interface — don't add a module with no
  shared behaviour to share.
- **Locator:** §8.5.3 "Use Duck Types for behaves-like-a Relationships"; cf. Ch 7.

### POODR-8.15 Use composition for has-a relationships — and follow part-count as the signal
- **Rule:** Model an object that contains numerous parts, and has behaviour separate from and in
  addition to theirs, via composition. Use the part count as the heuristic: **the more parts an
  object has, the more likely it should be composed; the deeper you drill into an individual
  part, the more likely you'll find a specific part with a few specialized variants that is a
  reasonable candidate for inheritance.**
- **Rationale:** "This is-a versus has-a distinction is at the core of deciding between
  inheritance and composition." Booch, paraphrased: "Use composition when the behavior is more
  than the sum of its parts" (§8.5.3). The Bicycle/Parts/Part/Shock arrangement shows both ends
  of the heuristic coexisting in one design.
- **Trigger:** A class accumulating heterogeneous collaborators; a hierarchy whose leaves differ
  by *which things they contain* rather than by *what they are*.
- **Counter-indication:** For every problem, assess the costs and benefits of alternatives and use
  judgment and experience — the heuristic is a bias, not a law.
- **Locator:** §8.5.3 "Use Composition for has-a Relationships".

### POODR-8.16 Accept composition's costs deliberately: explicit delegation, and an opaque whole
- **Rule:** When choosing composition, budget for (a) writing and maintaining explicit delegation
  in every composed object — composition provides **no way to share identical delegation code**;
  and (b) a whole whose combined operation may be less than obvious even though every part is
  transparent.
- **Rationale:** "The benefits of structural independence are gained at the cost of automatic
  message delegation. The composed object must explicitly know which messages to delegate and to
  whom. Identical delegation code may be needed by many different objects; composition provides
  no way to share this code" (§8.5.2). And: "While every individual part may indeed be
  transparent, the whole may not be" (§8.5.2, echoed §8.6). Summary framing: composition "is
  excellent at prescribing rules for assembling an object made of parts but doesn't provide as
  much help for the problem of arranging code for a collection of parts that are very nearly
  identical."
- **Trigger:** The same forwarding methods appearing in several composed objects; onboarding
  complaints that no single file explains what the system does; a set of *nearly identical* parts
  — that is inheritance's problem, not composition's.
- **Counter-indication:** These costs are usually worth paying (POODR-8.1); the point is to name
  them, not to avoid composition.
- **Locator:** §8.5.2 "Costs of Composition"; §8.6.

### POODR-8.17 Claim composition's benefits by keeping parts small and interface-addressed
- **Rule:** Build composed systems from many small objects with straightforward, single
  responsibilities reachable through clearly defined interfaces, and always address parts through
  the role interface.
- **Rationale:** Such objects are **transparent** (easy to understand what changing them does),
  independent of the hierarchy so "generally immune from suffering side effects as a result of
  changes to classes above it", **reasonable** (adding a new variant of a part requires no
  changes to the composed object's code), and **usable** in new and unexpected contexts because
  they are small, structurally independent and well-interfaced — "pluggable, interchangeable
  components" (§8.5.2).
- **Trigger:** A composed object reaching past the role interface into a part's concrete type.
- **Counter-indication:** Balanced by POODR-8.16 — more objects is itself a cost.
- **Locator:** §8.5.2 "Benefits of Composition".

### POODR-8.18 Distinguish delegation, composition, and aggregation — but don't over-invest
- **Rule:** Use the terms precisely when precision helps: **delegation** = receiving a message and
  forwarding it elsewhere; **composition** (broad sense) = a has-a relationship where the whole
  interacts with its parts through well-defined interfaces; **composition (strict)** = has-a where
  the contained object has no life independent of its container (university–department);
  **aggregation** = exactly like composition except the contained object has an independent life
  (department–professor). Otherwise, say "composition" for both and be explicit only if the need
  arises.
- **Rationale:** The sidebar's own conclusion: the distinction "may have little practical effect
  on your code" (§8.4 sidebar). Note also that **delegation creates dependencies** — the receiving
  object must recognise the message and know where to send it — and composition "often involves
  delegation but the term means something more."
- **Trigger:** A design conversation stalling on lifecycle ownership; deciding whether deleting the
  whole should delete the part.
- **Counter-indication:** None; the rule is calibrated modesty about the vocabulary.
- **Locator:** §8.4 sidebar "Aggregation: A Special Kind of Composition".

### POODR-8.19 Reclaim the word "factory"
- **Rule:** Use "factory" plainly to mean an object that creates other objects. Do not avoid the
  concept because of heavyweight connotations from other languages.
- **Rationale:** "The word factory does not mean difficult, or contrived, or overly complicated;
  it's merely the word OO designers use to concisely communicate the idea of an object that
  creates other objects." Factories here are simple, so there's no reason to avoid this
  intention-revealing word (§8.3.1).
- **Trigger:** A reviewer objecting to a factory on the grounds of "enterprise" style.
- **Counter-indication:** None. (Simplicity is part of the claim: the whole `PartsFactory` is a
  module with two short functions.)
- **Locator:** §8.3.1.

### POODR-8.20 Treat these techniques as tools; refactor mercilessly and stay detached
- **Rule:** Composition, classical inheritance, and module-based behaviour sharing are competing
  arrangements of code, each best at a slightly different problem. Practise all three; attempt
  them, accept errors cheerfully, remain detached from past design decisions, and refactor
  mercilessly.
- **Rationale:** "Learning to use them properly is a matter of experience and judgment, and one of
  the best ways to gain experience is to learn from your own mistakes" (§8.6). Skill lowers cost
  because you choose correctly the first time more often.
- **Trigger:** Sunk-cost arguments defending an existing arrangement; reluctance to convert a
  hierarchy that has stopped fitting.
- **Counter-indication:** Merciless refactoring is not license for churn without a design reason.
- **Locator:** §8.6.

## Vocabulary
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

## Smells and diagnostics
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

## Procedures

### P8.A Converting an inheritance hierarchy to composition (the chapter's path)
1. Ignore the existing code and ask how the object *should be composed* — what does it have?
2. Create the collection object; inject it; delegate the relevant message to it. Tighten the
   constructor to explicit keywords (POODR-8.2, POODR-8.3).
3. Move the old hierarchy wholesale into the new collection class, even if it's barely an
   improvement — it isolates the problem (POODR-8.4).
4. Introduce a member class for a single element; the collection becomes a wrapper that filters
   its members (`spares = parts.filter(p => p.needsSpare)`). Name collection and member with care
   (POODR-8.5).
5. Decide how collection-like the collection object should be; delegate a deliberate subset and
   add a traversal protocol; do not subclass the built-in (POODR-8.7).
6. Notice assembly knowledge leaking; write a terse config per variant and a factory that decodes
   it (POODR-8.8, POODR-8.9).
7. Push defaults into the factory; if the member class is then empty, delete it and let the factory
   emit role-playing attribute bundles (POODR-8.10).
8. Verify: a new variant should now cost a few lines of configuration, not a new class.

### P8.B Choosing the relationship (§8.5.3 decision framework)
1. **is-a?** Is the candidate a *specialization* — variants far more alike than different, the kind
   at the core of their identity, no more atomic category, small and static set, hierarchy shallow
   and narrow, and *you* control it? → **classical inheritance**. Re-assess if the variants
   explode (POODR-8.13).
2. **behaves-like-a?** Is it a secondary capability, not the object's main responsibility, wanted
   by many otherwise unrelated objects, and best described from the holder's point of view?
   → **duck type**; add a **module** only if there is shared behaviour (POODR-8.14).
3. **has-a?** Does the object contain numerous parts and have behaviour beyond theirs?
   → **composition** (POODR-8.15).
4. Apply the tie-break: if you cannot explicitly defend inheritance, compose (POODR-8.1).
5. Price the choice both ways: inheritance's benefits are contingent on a correct model and flip
   into equal detriments when wrong (POODR-8.11); composition costs explicit delegation and an
   opaque whole (POODR-8.16).
6. Ask "what will happen when I'm wrong?" — prefer the arrangement with the lower cost of reversal,
   and weigh how well you know the domain and how wide the audience for the code is (POODR-8.12).
7. Expect the answer to be *both*: compose the whole, and let an individual part with a few
   specialized variants use inheritance internally (POODR-8.15, §8.5.3 Shock).

## TypeScript translation notes
- **Composition is the natural TS default.** Constructor-injected collaborators plus interfaces
  cover almost everything the chapter does; the pressure to use `extends` is lower than in Ruby.

```ts
interface Part { name: string; description: string; needsSpare: boolean }

class Parts implements Iterable<Part> {
  constructor(private readonly parts: readonly Part[]) {}
  get size() { return this.parts.length }                 // deliberate subset (POODR-8.7)
  [Symbol.iterator]() { return this.parts[Symbol.iterator]() }
  spares(): Part[] { return this.parts.filter(p => p.needsSpare) }
}

class Bicycle {
  constructor(readonly size: string, readonly parts: Parts) {}  // explicit keywords (POODR-8.3)
  spares() { return this.parts.spares() }                       // explicit delegation (POODR-8.16)
}
```
- **`class Parts extends Array` has the identical trap in JS**, and worse: `map`, `filter`,
  `slice`, `concat` return values built via `Symbol.species` — subclass-preserving in modern
  engines but easy to break, and the `length`-as-magic-property semantics leak. Follow POODR-8.7:
  wrap, expose a chosen subset, implement `Symbol.iterator` (the `Enumerable` analogue) so
  `for...of`, spread and `Array.from` work.
- **`Forwardable`/`def_delegators`** has no built-in equivalent. Write the forwarding methods
  explicitly (that *is* composition's cost) rather than reaching for `Proxy` — a Proxy restores
  automatic delegation and with it the invisibility the chapter is trying to avoid.
- **`OpenStruct` → a plain object typed by the role interface**, or `Record<string, unknown>` at
  the boundary. Note the tradeoff POODR-8.10 doesn't face in Ruby: deleting the `Part` class in TS
  costs you nothing *if* you keep the `interface Part` — keep the interface, drop the class. That
  preserves compile-time checking while gaining the simplicity.
- **Factory** → a module-level function (`export function buildParts(config: PartConfig[]): Parts`)
  or a static method; no class needed, matching the book's `module PartsFactory`.
- **Config typing:** the book's positional array trades safety for terseness *because one object
  decodes it*. In TS prefer a tuple type so the positions are checked:
  `type PartConfig = readonly [name: string, description: string, needsSpare?: boolean]`.
  This keeps the terseness and the single-decoder rule while recovering type safety.
- **Roles → interfaces.** Structural typing makes "plays the Part role" literally true: any object
  with the right shape is accepted, including an instance of a `Shock` class that uses inheritance
  internally — exactly §8.5.3's point.
- **Aggregation vs strict composition** maps to ownership/lifecycle in TS mostly as a question of
  who disposes/persists what; as the sidebar says, usually little practical effect. It does matter
  for `dispose()` chains, subscription teardown, and ORM cascade settings.
- (inference) In TS, "prefer composition over inheritance" also avoids the `extends` slot being
  consumed, decorator/metadata coupling, and awkward `super()` ordering in constructors — all
  extra weight on the inheritance side of the ledger the chapter draws.

## Quotable
- "In composition, the larger object is connected to its parts via a has-a relationship." — §8.0
- "If you cannot explicitly defend inheritance as a better solution, use composition." — §8.5
- "The composed object must explicitly know which messages to delegate and to whom." — §8.5.2
- "While every individual part may indeed be transparent, the whole may not be." — §8.5.2
- "The more parts an object has, the more likely it is that it should be modeled with
  composition." — §8.5.3

## Cross-references
- **Ch 2 (Single Responsibility)** — supplies transparent/reasonable/usable/exemplary, the rubric
  §8.5.1–8.5.2 uses to price both techniques.
- **Ch 3 (Managing Dependencies)** — the factory concept originates there; injection of `parts`
  into `Bicycle` and of `parts_class` into the factory are Ch 3 moves.
- **Ch 5 (Duck Typing)** — the Part and Parts roles; §8.5.3's behaves-like-a branch.
- **Ch 6 (Inheritance)** — the hierarchy being replaced (Listing 6.27); the recumbent-mountain-bike
  failure that §8.5.1 cites as the flip side of the "usable" coin; 66 lines → 54, and 19 lines for
  a new bike → 3 lines of config.
- **Ch 7 (Modules/Roles)** — the middle branch of the decision framework; POODR-7.17 (shallow
  hierarchies) is the same constraint §8.5.3 places on the Shock hierarchy; POODR-8.16's
  "no way to share delegation code" is precisely the gap a role module fills.
- **Ch 9 (Cost-Effective Tests)** — how to test the Part/Parts roles rather than their classes
  (implied by the role-not-class framing of §8.2.1).
- **Forward:** POODR-8.20's "refactor mercilessly / stay detached" is the book's bridge to
  practising all three arrangements.
