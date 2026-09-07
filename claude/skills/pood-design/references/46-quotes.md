# Quotable lines with locators (consolidated)

Short canonical statements with book locators, for when the exact wording matters or you need to point someone at the source.


## POODR Ch1 — Object-Oriented Design  `notes/poodr-ch1.md`

- "Object-oriented design is about managing dependencies." — 1.1.2 Why Change Is Hard
- "Design is thus an art, the art of arranging code." — 1.1.3 A Practical Definition of Design
- "The purpose of design is to allow you to do design later, and its primary goal is to reduce the cost of change." — 1.1.3 A Practical Definition of Design
- "It doesn't guess the future; it preserves your options for accommodating the future." — 1.1.3 A Practical Definition of Design
- "When the act of design prevents software from being delivered on time, you have lost." — 1.3.3 Judging Design

## POODR Ch2 — Designing Classes with a Single Responsibility  `notes/poodr-ch2.md`

- "A class should do the smallest possible useful thing; that is, it should have a single responsibility." — 2.2 Creating Classes That Have a Single Responsibility
- "Design is more the art of preserving changeability than it is the act of achieving perfection." — 2.1.1 Grouping Methods into Classes
- "Always wrap instance variables in accessor methods instead of directly referring to variables." — 2.3.1 Hide Instance Variables
- "If you are compelled to take a messy structure, hide the mess even from yourself." — 2.3.1 Hide Data Structures
- "Good practices reveal design." — 2.3.2 Extract Extra Responsibilities from Methods

## POODR Ch3 — Managing Dependencies  `notes/poodr-ch3.md`

- "An object depends on another object if, when one object changes, the other might be forced to change in turn." — §3.1 Understanding Dependencies
- "a class should know just enough to do its job and not one thing more" — §3.1.1 Recognizing Dependencies
- "It is not the class of the object that's important, it's the message you plan to send to it." — §3.2.1 Inject Dependencies
- "Gear is now smarter because it knows less." — §3.2.1 Inject Dependencies
- "Depend on things that change less often than you do" — §3.3.2 Choosing Dependency Direction

## POODR Ch4 — Creating Flexible Interfaces  `notes/poodr-ch4.md`

- "You don't send messages because you have objects, you have objects because you send messages." — §4.3.3 Using Sequence Diagrams
- "I know what I want, and I trust you to do your part." — §4.3.6 Trusting Other Objects
- "only talk to your immediate neighbors" / "use only one dot" — §4.5.1 Defining Demeter
- "Using delegation to hide tight coupling is not the same as decoupling the code." — §4.5.3 Avoiding Violations
- "It is more important that a well-defined interface exists than that it be perfect." — §4.4 Writing Code That Puts Its Best (Inter)Face Forward

## POODR Ch5 — Reducing Costs with Duck Typing  `notes/poodr-ch5.md`

- "Duck types are public interfaces that are not tied to any specific class." — §5 (chapter intro)
- "It's not what an object is that matters, it's what it does." — §5.1
- "Polymorphism in OOP refers to the ability of many different objects to respond to the same message." — §5.1.4 (Polymorphism sidebar)
- "The ability to tolerate ambiguity about the class of an object is the hallmark of a confident designer." — §5.1.4
- "If your problem needs static typing, pick a language that enforces it; don't try to add static typing to Ruby." — §5.3.3

## POODR Ch6 — Acquiring Behavior through Inheritance  `notes/poodr-ch6.md`

- "Inheritance is, at its core, a mechanism for automatic message delegation." — §6.1
- "Subclasses are thus specializations of their superclasses." — §6.2.4
- "The general rule for refactoring into a new inheritance hierarchy is to arrange code so that you can promote abstractions rather than demote concretions." — §6.4.2
- "Any class that uses the template method pattern must supply an implementation for every message it sends." — §6.4.5
- "Always document template method requirements by implementing matching methods that raise useful errors." — §6.4.5

## POODR Ch7 — Sharing Role Behavior with Modules  `notes/poodr-ch7.md`

- "Use of classical inheritance is always optional; every problem that it solves can be solved
  another way." — §7.0
- "The code in a module must apply to all who use it." — §7.2.2
- "When subclasses override a method to declare that they do not do that thing, they come
  perilously close to declaring that they are not that thing." — §7.2.2
- "If you cannot correctly identify the abstraction, there may not be one." — §7.2.2
- "Deep, wide hierarchies are difficult to understand, costly to maintain, and should be
  avoided." — §7.2.6

## POODR Ch8 — Combining Objects with Composition  `notes/poodr-ch8.md`

- "In composition, the larger object is connected to its parts via a has-a relationship." — §8.0
- "If you cannot explicitly defend inheritance as a better solution, use composition." — §8.5
- "The composed object must explicitly know which messages to delegate and to whom." — §8.5.2
- "While every individual part may indeed be transparent, the whole may not be." — §8.5.2
- "The more parts an object has, the more likely it is that it should be modeled with
  composition." — §8.5.3

## POODR Ch9 — Designing Cost-Effective Tests  `notes/poodr-ch9.md`

Six short verbatim statements, with locators.

1. "Tests are the canary in the coal mine; when the design is bad, testing is hard." — §9.1.1, "Exposing Design Flaws"
2. "The most stable thing about any object is its public interface" — §9.1.2
3. "Incoming messages should be tested for the state they return. Outgoing command messages should be tested to ensure they get sent." — §9.1.2 (the next sentence adds that outgoing query messages should not be tested)
4. "Unused code costs more to keep than to recover." — §9.2.1
5. "Never write them, and if you do, never ever test them, unless of course it makes sense to do so." — §9.3.3, on private methods
6. "objects are defined not by what they do but by the messages that pass between them" — Afterword

**On the "only design metric" claim, stated precisely.** The chapter does not say tests are the only valuable design metric. It says two adjacent things: (a) *changeability* is, practically speaking, the only design metric that matters — code that's easy to change is well-designed (§9.1, opening); and (b) *tests provide the only reliable documentation of design*, remaining true after paper docs are obsolete and memory fails (§9.1.1). Combined with "tests are the canary in the coal mine," the working synthesis an agent should carry is: **the observable difficulty of testing is the most trustworthy available readout of design quality — but only in one direction** (hard tests indicate bad design; easy tests do not guarantee good design, and costly tests may just be badly written).

---

## 99B Ch1 — Rediscovering Simplicity  `notes/99b-ch1.md`

- "you should not reach for abstractions, but instead, you should resist them until they absolutely insist upon being created" — §1.0.
- "you should name methods after the concept they represent rather than how they currently behave" — §1.1.3.
- "DRY makes sense when it reduces the cost of change more than it increases the cost of understanding the code." — §1.1.3.
- "complexity is not forbidden, it is required to pay its own way" (paraphrase of: "while complexity is not forbidden, it is required to pay its own way") — §1.1.2.
- "it is cheaper to manage temporary duplication than to recover from incorrect abstractions" — §1.3.

## 99B Ch2 — Test Driving Shameless Green  `notes/99b-ch2.md`

- "It's better to tolerate duplication than to anticipate the wrong abstraction." — §2.4.
- "Tests are not the place for abstractions—they are the place for concretions. Abstractions belong in code." — §2.11.
- "DRY is a very good idea in code, but much less useful in tests." — §2.11.
- "Code longs to be as ignorant as possible." — §2.6.
- "as the tests get more specific, the code gets more generic" — §2.3.

## 99B Ch3 — Unearthing Concepts  `notes/99b-ch3.md`

- The Flocking Rules, §3.6 (canonical list, stated by the book): "1. Select the things that are most alike. 2. Find the smallest difference between them. 3. Make the simplest change that will remove that difference." — later elaborated so that rule 3 decomposes into: parse the new code; parse and execute it; parse, execute and use its result; delete unused code.
- "Code is open to a new requirement when you can meet that new requirement without changing existing code." — §3.2
- "Tests are the wall at your back. Successful refactorings lean on green." — §3.5
- "the name of a thing should be one level of abstraction higher than the thing itself" — §3.7.3
- "Making a slew of simultaneous changes is not refactoring—it's rehacktoring." — §3.7.4

## 99B Ch4 — Practicing Horizontal Refactoring  `notes/99b-ch4.md`

- "subtypes must be substitutable for their supertypes" — §4.6 (the book quoting the formal definition of Liskov)
- "Liskov, in straightforward language, requires that objects be what they promise they are." — §4.6
- "Every piece of knowledge is a dependency" — §4.6
- "The more confused you are, the more important it is to nibble." — §4.8
- "You'll never know less than you know right now" — §4.2 (quoted by the book as a dictum, on placeholder names)

## 99B Ch5 — Separating Responsibilities  `notes/99b-ch5.md`

1. "Code should be open for extension and closed for modification." — §5.1
2. "there's a big difference between a conditional that selects the correct object and one that supplies behavior." — §5.1.4
3. "Code is striving for ignorance, and preserving ignorance requires minimizing dependencies." — §5.1.4
4. "while you should continue to name methods after what they mean, classes can be named after what they are." — §5.2.2
5. "The first solution to any problem should avoid caching, use immutable objects, and treat object creation as free." — §5.4

## 99B Ch6 — Achieving Openness  `notes/99b-ch6.md`

1. "Having a clump of data usually means you are missing a concept." — §6.1
2. "Senders don't care what receivers are; instead, they depend on what receivers do." — §6.3
3. "The factory's purpose is to isolate the names of the concrete classes, and to hide the logic needed to choose the correct one." — §6.3.2
4. "make the change easy (warning: this may be hard), then make the easy change" — Kent Beck, quoted §6.5
5. "Clever shortcuts are a false economy. Invest in code that tells the truth. Just write it down." — §6.6

## 99B Ch7 — Manufacturing Intelligence  `notes/99b-ch7.md`

- "Factories don't know what to do: instead, they know how to choose who does." — 7.1 Contrasting the Concrete Factory with Shameless Green
- "Thus, factories are where conditionals go to die." — 7.2 Fathoming Factories
- "Relative to this responsibility, its openness is a trivial concern that can be tweaked over time." — 7.3 Opening the Factory
- "If your choosing logic is more closely related to the class being chosen than to the factory, the choosing logic should be co-located." — 7.5 Dispersing The Choosing Logic
- "It can manufacture instances of classes whose names it does not know, for reasons of which it is unaware." — 7.6 Self-registering Candidates

## 99B Ch8 — Developing a Programming Aesthetic  `notes/99b-ch8.md`

- "One of the most fundamental concepts in OO is to isolate the behavior you want to vary." — 8.5.2 Isolating Variants
- "an object may talk to its neighbors but not to its neighbor's neighbors" — 8.6.1 Understanding the Law
- "If you want something, just ask for it. If the receiver doesn't know how to comply, teach it." — 8.7 Identifying What The Verse Method Wants
- "Part of your programming aesthetic is to reflexively put domain behavior on instances." — 8.7 Identifying What The Verse Method Wants
- "Uncertainty about the future is not a license to guess; it's a directive to decouple." — 8.9 Summary

## 99B Ch9 — Reaping the Benefits of Design  `notes/99b-ch9.md`

- "Every class should have its own unit test, unless doing otherwise saves money." — 9.1
- "Unit tests ought not test collaborators." — 9.1.1
- "While all code needs to be tested, some tests aren't worth writing." — 9.1.2
- "Paradoxically, now that it knows less, it can do more." — 9.3.4
- "Tests are a form of reuse." — 9.3.4
- "This book wants you to fall in love with polymorphism." — Afterword
