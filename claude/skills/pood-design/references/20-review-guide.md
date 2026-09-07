# Review-time diagnostic guide

For looking at code that already exists and answering *what is wrong with this, and what does the book prescribe*. The full catalogue of 197 named smells with detection criteria lives in `41-smells.md`; this document is the ordered procedure and the high-yield subset.

---

## 0. Before you diagnose anything

**A smell is not a mandate.** (`99B-3.1`, `99B-8.3`) Do not restructure working code on aesthetic grounds. A change nobody asked for is a bet: you are asserting this rearrangement matters more than everything else on the backlog, and that its cost will be repaid. Diagnose freely; act when a requirement authorises it, or when you are already in the file for another reason.

**Put words on the feeling before acting on it.** (`99B-8.2`) Never advocate a change on the basis of a feeling you cannot articulate. Convert it into a named smell or a stated principle first. If you cannot name the smell, write a plain list of what you object to, then map each item onto a name. (`99B-3.7`)

**Two failure modes are equally real.** Under-design and over-design. (`POODR-1.6`) "Lots of small methods" is not evidence of quality — check whether the parts add up to the whole. (`99B-1.14`) Speculative indirection is a defect with the same standing as duplication.

---

## 1. The fast passes, in order

Run these before reading the code closely. They are cheap and they usually find the real problem.

### The squint test (`99B-5`, procedure P2)

Put the code on screen, lean back, squint until you can see shape and colour but not read words. Look for:

- **Changes in shape** — indentation and nesting patterns. Same-shaped methods side by side mean a hidden common abstraction. A shape that changes abruptly means a change of responsibility.
- **Changes in colour** — syntax highlighting. Rapidly alternating colours mean the code changes topic constantly, which is the signature of procedural code. Tightly grouped like-with-like is the signature of object-oriented code. (`99B-7.18`)

### The one-sentence test (`POODR-2.6`, `99B-8.6`)

Describe the class in one sentence, then each method. "And" means more than one responsibility. "Or" means more than one *and* they are unrelated. A blank line inside a method body is the same signal in miniature — it marks a change of topic. (`99B-6.3`, `99B-8.5`)

### Interrogation (`POODR-2.5`)

Rephrase every method of the class as a question addressed to the class. Every question must make sense. A question that is absurd to ask the object is behaviour on the wrong object.

### Grep for the mechanical tells

| Search for | Usually means |
|---|---|
| `instanceof`, `.constructor.name`, `typeof x === 'object'` on domain objects | Missing duck type (`POODR-5.6`) |
| `switch` / `if-else if` chains on a `type`/`kind`/`status`/`style` field | Missing subclasses, or missing factory (`POODR-6.7`) |
| The *same* discriminator switched on in more than one module | Variant selection is not isolated |
| `new ConcreteThing(` inside a class that only sends it messages | Hidden instantiation; injection missing (`POODR-3.4`) |
| `a.b.c.d` where the intermediates have different APIs | Demeter violation (`99B-8.18`) |
| A comment explaining a block inside a method | A method wanting to be extracted (`POODR-2.18`) |
| Long positional argument lists at call sites | Argument-order dependency (`POODR-3.8`) |
| A public method with no callers anywhere | Speculative interface — delete it (`POODR-9.6`) |

---

## 2. The nine questions — should this class be split?

99B ch5's checklist, the highest-value diagnostic in either book. Answer all nine. Each "yes" is a **vote**, not a verdict; the votes combine to name the dominant smell — in the worked example, Primitive Obsession — and that smell's recipe is what tells you where to cut. The book does not rank the questions.

1. Do any methods have the same **shape**?
2. Do any methods take an **argument of the same name**?
3. Do arguments of the same name always mean the **same thing**?
4. If you added `private` to this class, **where would it go**?
5. If you had to break this class into two pieces, **where's the dividing line**?
6. Do the tests in the conditionals have anything **in common**?
7. How many **branches** do the conditionals have?
8. Do the methods contain any code **other than** the conditional?
9. Does each method depend more on **the argument that got passed**, or on **the class as a whole**?

Before answering, normalise the code: strip non-essential stylistic variation (verbose `if/else` vs guard clause vs ternary) so that logically-identical methods look identical. (`99B-5.2`) Otherwise style hides sameness.

Question 3 is subtler than it reads: "same argument" means *same concept*, not identical spelling. Trace the parameter from origin through every send. One name carrying two concepts is itself the smell. (`99B-5.3`)

Question 9 is the sharpest. A method that depends more on its argument than on `this` is on the wrong object — that is Feature Envy, and the cure is to move the behaviour onto the argument's class and send it a message. (`99B-5.5`)

---

## 3. Diagnosis by the four properties of open code

The most useful top-down frame. Ask which of the four is absent; that names the defect and points at the cure.

| Property | Absent when you see | Cure |
|---|---|---|
| **1. Variants are isolated** | A conditional inside a method that *supplies behaviour* for several cases; a `switch` whose branches contain logic rather than selection | Extract a class per variant. Replace Conditional with Polymorphism / State / Strategy (`99B-6.4`) |
| **2. Variant selection is isolated** | The same `if`/`switch` over a discriminator in more than one module; callers constructing concrete classes by name | Move selection into one factory; then no other code may name those classes (`99B-6.9`) |
| **3. Senders and receivers are loosely coupled** | A class that constructs its own collaborators; an import of a concrete class inside a class that only sends it messages; a default parameter naming a concrete collaborator | Inject the dependency; name and depend on the role (`99B-8.14`, `99B-8.15`) |
| **4. Variants are interchangeable** | A sender that type-checks what it was given; "role" players whose signatures or return types differ; a fake that no longer matches production | Fix the contract in the receivers (Liskov), not at the call site (`99B-4.15`) |

---

## 4. High-yield smells, grouped by cure

The full list with detection criteria is in `41-smells.md`. These are the ones that recur.

### Conditionals that should be objects

- **Switch Statement** — conditionals characterise the class; the same branches recur across methods. → Replace Conditional with Polymorphism (inheritance) or with State/Strategy (composition). (`99B-6.4`)
- **Case statement that switches on class** / **`instanceof` chain** / **capability probe** — three disguises for the same defect. → Name the role; one message; delete the conditional. (`POODR-5.3`, `POODR-5.6`, `POODR-5.7`)
- **Category attribute driving behaviour** — the object branches on its own `type`/`style`/`kind`. → Extract subclasses. (`POODR-6.7`)
- **Callers reading the category field** — the leak already escaped the object. → Fix the model, not the callers. (`POODR-6.8`)
- **Value fixation** — conditionals key on particular values (0, 1) rather than the type. → A class per value. (`99B-6.6`)
- **Conditionals breeding** — a new requirement means adding a branch. → Emergency: the code is closed. Stop and open it. (`99B-3.3`)

### Behaviour on the wrong object

- **Feature Envy** — a method depends more on its argument than on `this`. → Move it; send a message. (`99B-5.5`)
- **Data-dumb dependency** — a method inspects a primitive argument and supplies behaviour for it. → Extract a class for the primitive. (`99B-5.6`)
- **Primitive Obsession** — a built-in type stands for a domain concept and code everywhere supplies its behaviour. → Extract Class. (`99B-5.6`)
- **Utility class about someone else's object** — `StringUtils.isBlank(s)`. → Put the question on the object's own interface. (`POODR-7.6`)
- **Message with no good receiver** — the message is clearly right but no class should own it. → The receiver is an object you have not created. (`POODR-4.18`)
- **Domain behavior on the class/static side** — moved there to avoid constructing an object. → Put it on instances. (`99B-8.23`)

### Coupling

- **Message chain / train wreck** — messages sent to results with a different API. → Add the message the sender actually wants to its immediate neighbour. (`POODR-4.25`)
- **Hidden instantiation** — a class constructs a collaborator internally. → Inject. Also the reason its tests drag in other objects. (`POODR-3.4`, `POODR-9.7`)
- **Hard-coded class name in a method** / **Concrete class name outside the factory** → Isolate creation; route through the factory. (`POODR-3.6`, `99B-6.9`)
- **Concrete class with many dependents** — the Danger Zone. Do not read many dependents as proof of stability. → Make it abstract, reduce dependents, or reverse the direction. (`POODR-3.16`)
- **Positional-argument call sites** — order is knowledge the caller must carry. → Named arguments; explicit defaults; a factory you own for external types. (`POODR-3.8`, `POODR-3.10`)
- **Telling how** — the sender scripts the receiver's procedure with a sequence of messages. → One message asking for what the sender wants. (`POODR-4.14`)
- **Injected object messaged twice to reach the real question** — you injected a class and must construct before asking. → Inject the instance. (`99B-8.21`)

### Structure and data

- **Divergent Change** — one class changes for unrelated reasons. → Split along the reasons. (`POODR-2.6`)
- **Large Class** / **Private-method thicket** — so many private methods you are afraid to leave them untested. → Extract; they become another object's public interface. (`POODR-9.11`)
- **Direct instance-variable reference in behavior** → Wrap in an accessor; send yourself a message. (`POODR-2.11`)
- **Index-into-structure with an explanatory comment** → Convert at the boundary into named objects. (`POODR-2.13`)
- **Data Clump** — three or more fields that routinely occur together (the book stretches it to a recurring pair). → Name the concept; a true clump wants a class, a pair may want only a method. (`99B-6.1`)
- **Iteration mixed with per-element computation** → Split the iterating method from the single-element method. (`POODR-2.16`)
- **Temporary Field** — a field set only in some circumstances. → Usually a missing variant class.

### Inheritance and roles gone wrong

- **Subclass of a concrete class** — inheriting from something not written to be inherited. → Separate general from specific first. (`POODR-6.4`)
- **Abstract class with one subclass** → You abstracted on one example. (`POODR-6.9`)
- **Required `super`** — subclasses must call `super` to work. → Hook methods. (`POODR-6.15`)
- **Subclass containing sequencing** — the subclass knows *when*, not just *what*. → Push ordering back to the superclass. (`POODR-6.16`)
- **Subclass overriding to disable** / **"does not implement" override** / **Nonsense inherited behaviour** → The is-a relationship is false. Liskov is broken. Use composition or a duck type. (`POODR-7.14`)
- **Unimplemented template method** — the superclass sends a message it does not define. → Implement it, at minimum as an explicit throw naming the class. (`POODR-6.14`, `POODR-7.9`)
- **Deep/wide hierarchy** → Flatten. Deep-and-wide is the one to avoid outright. (`POODR-7.17`)
- **Invisible role / Undocumented role / Unverified duck type** — a role exists in the design but nothing in the code says so. → Write the shared role test. (`POODR-5.10`, `99B-9.24`)
- **Inconsistent return types (Liskov violation)** — a method returns different types from different branches, forcing senders to test the result. → Fix in the receiver and delete the repair from every sender. (`99B-4.14`, `99B-4.15`)
- **Wrapping a transformer's result** — a `successor`-style method returns the raw primitive, and callers re-wrap it. → It must return its own type. (`99B-5.19`)

### Naming

- **Named after implementation** → Name for meaning, one level up, in domain language. (`99B-1.10`)
- **Name that fits only one call site** / **Name that constricts** → Derive from responsibility, not from the current caller. (`99B-4.8`, `99B-9.15`)
- **Pattern name in a class name** — `NumberDecorator`, `UserManagerFactoryImpl`. → Name the domain concept. (`99B-9.16`)
- **Over-abstract naming** — `thing`, `data`, `info`, `handle`. → Between too broad and too narrow. (`99B-4.6`)
- **One name, two concepts** → Two names. (`99B-9.21`)

### Cleverness

- **Cleverness** — you were capable of the clever solution, so you wrote it. → Take the harder assignment: write the simple one. (`99B-1.12`)
- **Nested ternary**, **Inconsistent conditional style** (`99B-1.5`, `99B-1.4`)
- **Logic embedded in strings** — decisions inside template interpolations. → Send messages. (`99B-1.7`)
- **Unfindable class** — a class instantiated only via a name derived at runtime, so search cannot find it. (`99B-7.6`)
- **Exception as the common path** (`99B-7.8`)
- **Silent convention miss** — a candidate that breaks the naming convention is skipped with no diagnostic. (`99B-7.9`)
- **Correct by accident** — output is right for reasons unrelated to intent. Treat as a defect even though tests pass. (`99B-4.24`)
- **Speculative indirection** — a layer whose reason a reader cannot reconstruct. (`99B-1.21`)

### Test smells that are really design smells

See `40-testing-guide.md`. The short version (`POODR-9.28`, `99B-9.19`): painful setup → the object expects too much context; testing one object drags in others → too many dependencies; hard to write at all → the code will be hard to reuse. **Fix the code, not the test.**

---

## 5. Choosing what to attack

When several smells are present:

1. **Attack the most straightforward one first** — the one whose removal is most obvious and mechanical. Not the biggest, not the most interesting, not the most architecturally significant. (`99B-3.8`)
2. **You do not need to prove the link.** You will usually be unable to demonstrate that removing *this* smell leads to openness for *this* requirement. Nibble anyway; the path reveals itself. (`99B-3.9`)
3. **One at a time.** Identify one named smell, apply its recipe, land it, look again. (`99B-3.6`)
4. **Finish horizontal before going vertical.** (`99B-3.16`, `99B-5.20`) When you spot a second, unrelated problem mid-refactoring, note it and finish the current sweep. Write shameless interim code — an extra temp variable, a manual conversion — to keep moving.
5. **When intuition is absent, experiment.** Tentatively name the smell, look up *all* its curative refactorings, try each speculatively, evaluate, then choose one — or revert them all and try again. (`99B-6.5`)

Then go to `30-refactoring-recipes.md` for the safe step sequence.

---

## 6. Reporting a finding

A useful review finding has four parts:

1. **The named smell** — from the catalogue, not an improvised description.
2. **The observable** — the specific line or shape that triggered it.
3. **The consequence** — what change becomes expensive, or what breaks, because of it. If you cannot name a consequence, you have found a preference, not a defect.
4. **The prescribed cure and its cost** — the recipe, plus what the abstraction buys and what it costs. (`99B-1.1`)

Rank by consequence, not by tidiness. A concrete class with many dependents outranks a badly named private method, however much the name grates.
