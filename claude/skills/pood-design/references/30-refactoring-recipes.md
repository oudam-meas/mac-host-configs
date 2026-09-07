# Refactoring recipes

The mechanical half of the knowledge base. Once you have named a smell and decided to act, this is the step sequence. The full set (59 procedures, keyed by chapter) is in `43-procedures.md`; these are the load-bearing ones.

The premise of 99 Bottles: **good design follows from applying rules mechanically, not from taste.** (`99B-8.1`) Name a smell, look up its recipe, execute the steps. Fall back on judgement only where no recipe applies. Several programmers starting from the same code and following the Flocking Rules produce identical results, differing only in names chosen. (`99B-4.27`)

---

## 0. The safety discipline — non-negotiable

These govern every recipe below.

- **Refactoring does not change behaviour, and the tests prove it.** (`99B-3.10`) Existing tests must pass at every step.
- **Never change tests during a refactoring.** (`99B-3.11`) If tests are so coupled to the implementation that they obstruct you, stop. Improve the tests as separate work, get green, then start the refactoring over.
- **One line at a time; run the tests after every change.** (`99B-3.14`) Later, once a pattern is proven, a step may grow to *one undoable editor operation* — a find/replace across many lines counts. (`99B-8.27`)
- **On red: undo.** (`99B-3.14`, `99B-4.17`) Do not debug forward. Do not refactor under red. Red means you have discovered something you do not understand; return to green and take smaller steps until clarity returns.
- **A failing recipe means you misunderstand the code, not that the recipe is wrong.** (`99B-5.12`) Read the failure as evidence that a step is incomplete, and look at the code the failure names.
- **Copy, never cut.** (`99B-5.9`, `99B-6.8`, `99B-8.10`) When moving code into a new class or subclass, *copy* it, wire it up fully so existing tests exercise it, and only then edit or delete the original. Never edit copied code mid-extraction.
- **Seek stable landing points.** (`99B-4.12`) A stable state is: every extracted abstraction the same shape, all tests green, no temporary scaffolding. Those are the places to rest, plan, hand off, ship, or stop. Everything between is a slippery rock — cross it fast, do not linger, do not leave it there overnight.
- **Finish horizontal before going vertical.** (`99B-3.16`, `99B-5.20`) Note the tangent, finish the sweep. Shameless interim code is fine.
- **Passing tests do not prove the abstraction is correct.** (`99B-4.18`) Green is necessary, not sufficient. Validate against the responsibility and against the shape of sibling abstractions.

### The four sub-steps inside any single change (`99B-3.13`)

Every change that introduces new code decomposes into four, tests green after each:

1. **Parse** — write the new code (an empty method). Green proves it is syntactically valid.
2. **Parse and execute** — make it run: give it a return value, call it from one place, discard the result. Green proves it does not blow up.
3. **Parse, execute, use the result** — make the caller actually depend on what it returns. Green proves the result is correct.
4. **Delete unused code** — the scaffolding, the temporary default, the subsumed branch.

This is the single most transferable idea in the book. Steps 1–3 are all green, so you are never more than one undo from safety.

---

## 1. The Flocking Rules — finding an abstraction you cannot see

The core loop. (`99B-3.12`)

> 1. Select the things that are most alike.
> 2. Find the smallest difference between them.
> 3. Make the simplest change that will remove that difference.

Executed:

1. **Select the two closest variants.** Among branches, methods, or subclasses, pick the pair that is most alike — even if that means skipping a branch that comes first in the source. (`99B-4.2`) Treat a hard-coded literal and a variable that equals it as *similar*, not different.
2. **Find the smallest difference.** Scan in one direction — left to right within a line, phrase by phrase across a template. Skip runs of identical characters. **Skip any difference that is already an instance of a concept you have extracted** — that is sameness now, and you replace it with the existing message send rather than treating it as the next difference. (`99B-4.4`)
3. **Remove that difference** (recipe §2 below).
4. Repeat 2–3 until the two variants are **character-for-character identical**.
5. Prove the template before deleting: copy the now-identical body and place it *after* the conditional so its value is what the method returns. Run the tests. Green proves the single template works for every case. **Only then** delete the conditional wholesale. (`99B-4.25`)
6. Repeat from 1 with the remaining variants.

**Focus on difference, not sameness.** (`99B-3.15`) What differs between the variants is where the abstraction hides. Name the difference; that name is the smaller concept inside the larger one.

**Solve the easy difference first.** (`99B-3.17`) When several differences separate two variants, resolve the boring, obvious ones first and leave the interesting one for last. The interesting one usually becomes obvious once the noise is gone.

**When you cannot see it at all, nibble.** (`99B-4.19`) Do not try to understand the whole difference at once. Look for any change — using code you have already written — that makes the two sides *more* alike, even if not identical. The remaining difference then becomes visible. If an abstraction seems to be overreaching, ask: what is this method's responsibility? Is there a way to make the two sides more alike even if not identical? (`99B-4.20`)

*The starling analogy:* birds in a flock follow three local rules — alignment, separation, cohesion — with no global plan, and coherent flock behaviour emerges. The Flocking Rules work the same way: local, mechanical, no architecture decided in advance.

---

## 2. Extract a concept from a difference

The canonical eight steps. (`99B-4`, procedure PROC-4.D) Tests after every one.

1. Define an **empty method** with the concept's name. *(parse)*
2. Alter it to return **one** of the two differing values — by default the value from the `else`/general branch.
3. Replace that difference at its call site with a **send** of the new message. *(execute + use)*
4. Add the parameter to the new method as an **optional parameter with a conspicuously wrong default**.
5. Implement the **conditional inside** the method so it can also return the other value. The new branch is parsed but not yet executed — this is Open/Closed in miniature, and is legitimate. (`99B-3.23`)
6. **Pass the argument** from the current sender.
7. Send the message **from the other branch too**, with the argument. The branches are now identical.
8. **Clean up**: remove the temporary default; delete the subsumed branch.

### Choosing the temporary default (`99B-3.21`, `99B-4.10`, `99B-4.11`)

The default is a shim for a gradual cutover, and its value is not arbitrary.

- Use a **conspicuous sentinel** — not `null`, not a plausible number. Something that will visibly explode. (The book uses the symbol `:FIXME`; in TypeScript, a sentinel string or a value the type system rejects at the boundary.)
- **The default must route execution to the branch you have already implemented.** If you seeded the method with the `else` value, a wrong sentinel is always safe. If you seeded it with the *non*-else value, the sentinel routes execution to the unimplemented branch and leaks — so you must choose a real value that satisfies the conditional and lands on the implemented branch.
- Therefore: **prefer implementing the `else` branch first**, so the sentinel stays usable.
- Delete every default when the cutover is complete. (`99B-9.22`)

### Naming the concept

Write a sentence describing what the method is **responsible for**, as you understand it right now; name it after the sentence. (`99B-4.8`) One level of abstraction above the instances, in domain language. (`99B-3.19`) If the name will not come in five to ten minutes, take a deliberately meaningless placeholder and move on — you will never know less than you know right now. (`99B-4.7`)

**Consistency among siblings is a design asset.** (`99B-4.13`) Methods extracted by the same refactoring should end up identical in shape: same single responsibility, same parameter, a conditional testing that parameter for *equality* against a specific value. A sibling that deviates is a signal, not an accident.

---

## 3. Extract Class

For Primitive Obsession, Data Clumps, and a class the nine questions say should split. (`99B-5`, procedure P3)

Preconditions: the existing class's tests are green and will serve as the new class's safety net — they become integration tests. **Save and run tests after every step.**

1. Create the new class, **empty**.
2. **Copy** (do not move) the group of related methods into it. Nothing about the old class changes yet; green only proves the new code parses.
   - Exclude any method whose same-named argument means something *else*.
3. Give the new class a **constructor storing the primitive**, and a reader for it.
4. For each copied method, **in the old class**:
   - a. Add a line that constructs the new object and calls the corresponding method, **discarding** the result. Green ⇒ the new code executes.
   - b. Move that line to the end so its value is returned; the old body still runs above it. Green ⇒ the new code returns the right result.
   - c. Delete the old body. The old method is now a forwarder.
5. Repeat until every copied method forwards. The conditionals have *moved*, not vanished — that is expected at this stage.
6. **Remove the now-redundant arguments** (§4).
7. In the caller, cache one instance in a local and send messages to it directly (`99B-5.17`); then **delete the forwarders** (`99B-5.18`).

An extracted class need not be built test-first — you are following a proven recipe, not designing. It still needs its own tests eventually. (`99B-8.11`)

---

## 4. Remove a now-redundant argument — three one-line steps

(`99B-5.11`) After Extract Class, methods often take an argument that duplicates the object's own state.

1. In the definition, **rename** the parameter to something disposable and **give it a default**: `quantity(number)` → `quantity(deleteMe = null)`. The rename is what turns in-body references into sends to the object itself; the default keeps existing senders working.
2. **Change every sender** to stop passing it. "Every sender" includes self-sends *inside the new class*, not only calls from the original. (`99B-5.13`) If a forwarder in the old class turns out to be dead, confirm by deleting it and running the tests.
3. **Delete the parameter** from the definition.

An arity error at step 3 means step 2 was incomplete. Find the missed sender.

> **TypeScript note:** step 1 works in Ruby because renaming the parameter makes the bare identifier resolve to the method on `self`. In TypeScript, in-body references are `this.number` already, so the rename does not do the same work — you get the same effect by making the parameter optional and, in the same step, switching the body to read `this.number`. Then steps 2 and 3 proceed unchanged.

---

## 5. Replace Conditional with Polymorphism

(`99B-6`, procedure P1) The enumerated recipe. Tests after every step.

1. **Create a subclass to stand in for the value you switch on.** Name it after the value (`BottleNumber0`) — the naming pays off later.
   - a. **Copy** (do not cut) one method that switches on that value into the subclass.
   - b. In the **subclass**, remove everything but the **true** branch.
     - i. Create a **factory** if one does not exist, and
     - ii. **add this subclass to the factory**.
   - c. In the **superclass**, remove everything but the **false** branch.
   - d. Repeat a–c until every method that switches on that value is dispersed.
2. **Iterate until a subclass exists for every value you switch on.**

Failure symptoms and what they mean:
- A failure after 1c → the factory does not yet return the subclass; 1b-i/ii is incomplete.
- An **unchanged** failure message after adding a subclass method → the new class is never instantiated. Check the factory. (`99B-6.22`)

Read the failure diff as a **list of concepts**: map each difference in the output to a named domain concept and implement one at a time, re-running after each. (`99B-6.21`)

Override the **domain concepts**, not the presentation. (`99B-6.23`) A variant class should override `quantity` and `container`, not the `toString` that happens to render them for the current caller.

---

## 6. Introduce a factory

(`99B-6`, procedure P2)

1. **Extract existing construction into one method** that only constructs the current class. Behaviour unchanged. This is the seam. (`99B-6.10`)
2. **Point every caller at it.**
3. **Extend it to choose**, isolating only what varies — the class — and applying the common part once to the result: (`99B-6.11`)
   ```ts
   static for(n: number): BottleNumber {
     const cls = n === 0 ? BottleNumber0 : BottleNumber;  // only the class varies
     return new cls(n);
   }
   ```
4. At three or more values, switch from chained `if` to `switch` or a lookup table. (`99B-6.12`)
5. **From now on**: no other code names the concrete classes, and no other code duplicates the choosing logic. (`99B-6.9`)
6. If implementors of the role must themselves manufacture role-players, **relocate the factory so they can reach it** — cheapest is a static method on the role's base class — and shorten its name to the generic request (`for`). (`99B-6.15`, `99B-6.16`)

---

## 7. Change the type of a value across many implementors and senders

(`99B-6`, procedure P3; also `99B-8.26`) The general technique: **make the receiver tolerate both types temporarily, migrate, then remove the tolerance.**

Goal state: the factory is reachable by the implementors, the implementors invoke it, the senders expect the new type.

1. **Make the factory reachable.** Copy it to a static method on the role's base class with a generic name. Update senders. Delete the old one once unused.
2. **Migrate implementors, one at a time.**
   - a. Add a **temporary guard** at the top of the factory: if the argument is already the new type, return it unchanged. (Mentally read the parameter as `numberOrBottleNumber`; do not actually rename it, since it reverts at the end.)
   - b. Change **one** implementor to return `Factory.for(...)` instead of the primitive. Tests stay green even though its siblings still return the old type.
   - c. Repeat for every implementor.
3. **Migrate senders.** For each, add the new line *beneath* the old one, both assigning the same variable; run tests; then delete the old line. (`99B-6.18`) Running old and new side by side keeps both variants under your eye if it blows up.
4. **Delete the temporary guard.**
5. **Clean up:** inline any temp now read in exactly one place. (`99B-6.19`)

---

## 8. Coding by wishful thinking

(`99B-8.12`) For when the mechanical output is technically correct but clumsy.

1. **Notice the friction** — a clumsy call, a redundant argument, a name describing mechanism rather than intent.
2. **Ask, from the message sender's point of view, what it actually wants.** State it as a request, not a mechanism.
3. **Write that line at the call site and comment it out**, leaving the working implementation beside it.
4. **Go to the collaborator and make the wish true** — add or rename the method so it answers that message. If it does not know how, teach it; do not let what is currently true dictate the conversation. (`99B-8.22`)
5. Run tests. While the wish is commented out this proves only syntactic correctness. *(parse)*
6. **Uncomment the wish**, keeping the old implementation below so the result is still ignored; run tests. *(execute)*
7. **Delete the old implementation**; run tests. *(use)*
8. If step 7 fails, undo — then either drop to smaller mechanical steps or TDD the collaborator from scratch.

### The stuck variant (`99B-8.7`)

When a requirement arrives and you do not know how to open the code:

1. Run the Open/Closed flowchart.
2. If all three answers fail, **write the conditional you would otherwise have to add — as commented-out pseudocode.**
3. Read the smells it creates.
4. **Discard smells that are consequences of other smells** (a Long Function caused by a Switch Statement is not a separate finding).
5. Choose the remaining smell and apply its recipe. Unrelated branches ⇒ Extract Class. (`99B-8.8`)
6. Delete the pseudocode. Treat the existing implementation as one branch of the imaginary conditional and extract it.

---

## 9. Inject a role (Dependency Inversion, executable)

The five steps. (`99B-8.16`)

1. **Identify the code you want to vary.**
2. **Name the underlying concept** — the role.
3. **Extract the identified code into its own class.**
4. **Inject that new role-playing object back into** the object it came from.
5. **Forward messages** from the original class to the injected object.

Mechanically, in order: extract the class; name the role; *wish* for a role-named variable in place of the class name and comment the wish out; add a constructor parameter for the role **defaulted to the concrete class**, plus a reader; uncomment the wish; delete the old line. (`99B-8.15`)

The result: the original class is composed of role-players and can produce new behaviour for every collaborator injected, without itself changing.

Separate, for each dependency, **the abstraction the class must know** (that a collaborator of some kind exists, and how to talk to it) from **the concretion it need not** (that collaborator's class name). Keep the first; inject the second. (`99B-8.13`)

---

## 10. Cure a Demeter violation

(`99B-8`, and `POODR-4.25`. *Derived:* 99B §§8.6–8.7 narrate this rather than numbering it; the steps below reconstruct the narrative.)

1. **Add a forwarding method to each intermediate**, so each hop is supplied by the object that owns it and the sender messages only its direct collaborator.
2. **Check the resulting name.** If it concatenates the traversal (`xOfYOfZ`), it still encodes the structure — continue.
3. **Ask why the sender wanted the value.** Name that reason.
4. **Rename the message on the sender and on the direct collaborator** to the reason-name. Intermediates need not change.
5. **Verify:** imagine a differently-structured collaborator. If it can satisfy the same message without the sender changing, the abstraction is right.

### When you cannot fix it by injecting an instance

1. Recognise that a **class is just an object that answers a construction message** — so construction counts as a hop.
2. Check whether an instance could be injected. If the discriminating value is computed *inside* the injecting object, outsiders cannot build the instance and the class must be passed instead.
3. **Wish** for the single message you want to send to the object you actually hold, taking the discriminator as an argument. Comment it out.
4. **Add that message to the collaborator as a class-side forwarder**: construct an instance and delegate. Name it for the sender's want, never for the chain. (`99B-8.20`)
5. Uncomment the wish; delete the old chain.
6. Note the extra gain: this message is now the **API definition of the role**, and the collaborator's instance methods become private implementation detail.

---

## 11. Push object creation to the edge

(`99B-8.24`. *Derived:* reconstructed from the narrative of 99B §8.8, which gives no numbered recipe.)

1. Find the instance method that **names a concrete class**, and check for the converging symptoms — a blank line, and a parameter used only to be converted.
2. Identify a point **higher in the stack** where the conversion could happen — often the entry point created while fixing a Demeter violation.
3. **Wish**: perform the conversion at that outer point and pass the resulting object in. Comment the wish out.
4. Make the receiving code **tolerate both types** (§7).
5. **Activate the wish beside the old line** so both run; test; then delete the old line; test.
6. **Remove the type tolerance.**
7. **Rename the now-misnamed field**: add a second reader and assign both fields from the injected value; delete the local conversion and its blank line; introduce an alternate initializer taking the new name; once tests prove it parses, delete the old initializer and the obsolete reader.
8. *Optional, and deferred in the book:* split creation from use entirely with a named-constructor entry point that builds the object and a separate one that builds-and-asks. This may be more abstract and indirect than the aesthetic requires; it can wait until someone needs the object rather than its result.

---

## 12. Add a required parameter without breaking senders

(`99B-3.20`) The gradual cutover, generalised.

1. Add it as an **optional** parameter with a deliberately wrong sentinel default.
2. **Migrate senders one at a time**, tests green after each.
3. **Remove the default.**

Corollary: when both a sender change and a receiver change are available, pick the one that actually advances the code. If the receiver does not yet reference the new argument, passing it changes nothing — **expand the receiver's logic first.** (`99B-3.22`)

---

## 13. Extract an abstract superclass from a concrete class

(`POODR-6.10`) The direction is what matters.

1. **Rename** the concrete class to its true specific name. Give the generic name to the new abstraction. (`POODR-6.11`)
2. Create the new superclass **empty**, and make the renamed class a subclass of it — with *all* of the old code still in the subclass.
3. **Promote abstractions upward, one at a time.** Before promoting a method that mixes universal structure with specific values, first replace the embedded literals with accessors and default-supplying methods; then promote the structure and leave the specifics behind. (`POODR-6.12`)
4. As you go, convert points of variation into **template method sends**, and give the superclass an implementation of every message it sends — at minimum an explicit throw naming the offending class. (`POODR-6.13`, `POODR-6.14`)
5. Replace any requirement that subclasses call `super` with **hook methods** having harmless no-op defaults. (`POODR-6.15`)

**Why this direction:** promoting a thing you forgot leaves a subclass with a missing method — loud and local. Demoting a thing you forgot leaves every subclass silently inheriting behaviour that is wrong for it.

**Acceptance test:** can a stranger write a correct new subclass by implementing the template methods alone? (`POODR-6.17`)

---

## 14. Taking bigger steps

(`99B-4.17`) Permission, with a condition.

After you have executed a pattern several times by the smallest possible steps, and can **predict both the intermediate states and the resulting code**, you may collapse those steps into a single change.

If the tests then go red, you have discovered something you do not understand. **Do not push forward. Do not refactor under red.** Undo, return to green, resume incremental changes until clarity returns.

A step may be as large as **one undoable editor operation** — a find/replace across many lines qualifies. (`99B-8.27`)

---

## 15. What to expect while you are doing this

- **Metrics get worse before they get better.** (`99B-4.26`) One conditional becomes several; the code grows substantially. Do not judge the refactoring by line count or cyclomatic complexity. Judge it by whether previously invisible concepts are now revealed and isolated.
- **Trust the process.** (`99B-5`, §5.2.5) The intermediate states look worse than where you started. The recipes are designed so that every state is green and every step is one undo from safety; the payoff arrives at the end, not partway.
- **Once the code is open, switch back to TDD.** (`99B-6.20`) Refactor under green until the code is open to the requirement; *then* write the failing test and implement.
