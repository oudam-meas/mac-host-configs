# POODR Ch4 — Creating Flexible Interfaces
Source: chapters/poodr-ch4.txt

## Thesis
An object-oriented application is made of classes but *defined* by messages, so design must concern itself with how objects talk, not only with what they know and who they know. Each class should expose a small, stable public interface (its "menu") and keep everything else private, so that other objects can depend only on the parts that will not change. Messages should ask for *what* the sender wants and trust the receiver to decide *how*, which minimizes the context an object requires and lets messages — rather than pre-existing domain nouns — lead you to discover the objects your application actually needs.

## Section map
- 4.1 Understanding Interfaces — two applications with the same techniques differ in what each class *reveals*; the exposed methods are the public interface.
- 4.2 Defining Interfaces — the restaurant-kitchen metaphor: a menu (public) versus the cooking (private).
- 4.2.1 Public Interfaces — the five criteria for public methods.
- 4.2.2 Private Interfaces — the five criteria for private methods.
- 4.2.3 Responsibilities, Dependencies, and Interfaces — public methods read like a description of responsibilities; "depend on less-changeable things" applies within a class too.
- 4.3 Finding the Public Interface — art, not rules; maximize future flexibility while writing only enough for today.
- 4.3.1 An Example Application: Bicycle Touring Company — FastFeet; the use case that drives the chapter.
- 4.3.2 Constructing an Intention — domain objects are easy to find but are a trap; form an intention before typing.
- 4.3.3 Using Sequence Diagrams — a cheap, disposable tool for experimenting with objects and messages; inverts the design question.
- 4.3.4 Asking for "What" Instead of Telling "How" — the Trip/Mechanic example; smaller public interfaces follow.
- 4.3.5 Seeking Context Independence — context is what an object knows about others; minimize it.
- 4.3.6 Trusting Other Objects — the three-stage progression of designer maturity; blind trust as a keystone.
- 4.3.7 Using Messages to Discover Objects — the message is right, the receiver is missing; TripFinder.
- 4.3.8 Creating a Message-Based Application — sequence diagrams are transient tools that produce an intention.
- 4.4 Writing Code That Puts Its Best (Inter)Face Forward — rules of thumb; existence beats perfection.
- 4.4.1 Create Explicit Interfaces — declare public/private; the four criteria for public methods; keywords are advisory not enforcing.
- 4.4.2 Honor the Public Interfaces of Others — depending on someone's private method is technical debt.
- 4.4.3 Exercise Caution When Depending on Private Interfaces — if forced, isolate it (Ch3 techniques).
- 4.4.4 Minimize Context — build interfaces that require little context; if a class has none, create one for it.
- 4.5 The Law of Demeter — coding rules for loose coupling; some violations harmless, some symptomatic.
- 4.5.1 Defining Demeter — "only talk to your immediate neighbors" / "use only one dot"; train wrecks.
- 4.5.2 Consequences of Violations — judged against TRUE; attributes vs. behavior; the type-of-intermediates test.
- 4.5.3 Avoiding Violations — delegation removes the evidence, not necessarily the coupling.
- 4.5.4 Listening to Demeter — train wrecks are clues that a public interface is missing.
- 4.6 Summary — trusting messages that ask for what the sender wants produce flexible, reusable interfaces.

## Rules

### POODR-4.1 Design in terms of messages, not classes
- **Rule:** Treat the messages passing between objects as the primary design artifact; decide on a message and then find who should receive it, rather than deciding on a class and then figuring out what it should do.
- **Rationale:** An application is made of classes but defined by messages: classes control the source repository, messages reflect the living application. The message-based perspective yields more flexible applications than the class-based one, and changing the design question from "I need this class, what should it do?" to "I need to send this message, who should respond?" is called the first step and a turning point in a design career.
- **Trigger:** You are about to create a new class, or you are asked "where should this code go?" Reframe as: what message does the caller want to send, and what would a good receiver of it look like? Also triggers when a design conversation is entirely about class names and their fields.
- **Counter-indication:** None stated.
- **Locator:** §4.1 Understanding Interfaces; §4.3.3 Using Sequence Diagrams

### POODR-4.2 Give every class an explicit public interface and keep the rest private
- **Rule:** Divide every class's methods into a public interface (the menu others may use) and a private interface (the implementation), and mark the division explicitly.
- **Rationale:** Design pain is caused not only by what a class *does* but by what it *reveals*. When every method of every object is fair game to be invoked by anyone, objects become finely tuned to only what they do right now: to reuse one you need all of them, to change one thing you must change everything. Not all methods in a class are alike — some are more general or more likely to change — and an application that ignores this produces a woven mat instead of islands with bridges.
- **Trigger:** A class where every method is exported/public; a module whose `export` list is its whole file; a class with no visibility markers, naming convention, or documentation distinguishing stable from unstable methods.
- **Counter-indication:** Perfection is not required — see POODR-4.9. Also, visibility keywords cannot actually *enforce* anything (POODR-4.10).
- **Locator:** §4.1 Understanding Interfaces; §4.2 Defining Interfaces; §4.4.1 Create Explicit Interfaces

### POODR-4.3 Apply the five public-interface criteria
- **Rule:** A method belongs in the public interface if and only if it: reveals the class's primary responsibility; is expected to be invoked by others; will not change on a whim; is safe for others to depend on; and is thoroughly documented in the tests.
- **Rationale:** Public methods are the contract that articulates the responsibilities of the class; they should read like a description of those responsibilities. Marking a method public is a promise of stability to everyone who depends on it.
- **Trigger:** Deciding the visibility of any method. Test each of the five criteria; failing any one means it is private. Detectable retroactively: a public method that has churned in signature repeatedly was never really public.
- **Counter-indication:** None stated.
- **Locator:** §4.2.1 Public Interfaces

### POODR-4.4 Apply the five private-interface criteria
- **Rule:** Everything else is private: methods that handle implementation details, are not expected to be sent by other objects, can change for any reason whatsoever, are unsafe for others to depend on, and may not even be referenced in the tests.
- **Rationale:** The private parts are the changeable parts. Naming them as private tells users of your class where it is *not* safe to depend, which is the same information as where it is.
- **Trigger:** A helper method, a computation step, a formatting detail, an internal cache accessor — anything whose existence would change if you reimplemented the class.
- **Counter-indication:** None stated. Note the "may not even be referenced in the tests" is permission, not prohibition — see POODR-4.8.
- **Locator:** §4.2.2 Private Interfaces

### POODR-4.5 Extend "depend on less changeable things" down to the method level
- **Rule:** When choosing which methods of another object to call, prefer its public (stable) methods; treat its private methods as the changeable parts.
- **Rationale:** Ch3's rule — depend only on things that change less often than you do — applies within a class as well as between classes. Public parts are the stable parts, private parts the changeable ones. Depending on a private method means knowingly relying on something inherently unstable, increasing your risk of being affected by a distant, unrelated change.
- **Trigger:** Any call into another module that reaches a method not in its documented/exported surface; imports from a package's `dist/`, `lib/internal`, or `src/` deep paths; use of `@ts-ignore` or a cast to reach a non-public member.
- **Counter-indication:** Sometimes unavoidable — then isolate it (POODR-4.13).
- **Locator:** §4.2.3 Responsibilities, Dependencies, and Interfaces

### POODR-4.6 Do not let domain objects drive the design
- **Rule:** Notice the obvious domain nouns, but do not organize the design around them; look for the objects that the messages imply.
- **Rationale:** Domain objects (Customer, Trip, Route, Bike, Mechanic) spring to mind because they are persistent, visible real-world things that end up in the database. They are easy to find but are *not* at the design center of the application; they are a trap for the unwary. If you fixate on them, you tend to coerce behavior into them. Design experts notice domain objects without concentrating on them, and focus instead on the messages passing between them — those messages lead to other objects that are just as necessary but far less obvious.
- **Trigger:** A design (or a request) in which every class corresponds to a database table; behavior being added to an entity class because "it's about trips, so it goes on Trip"; a codebase with only model classes plus a controller.
- **Counter-indication:** None stated — the book says notice them, just do not concentrate on them.
- **Locator:** §4.3.2 Constructing an Intention

### POODR-4.7 Use sequence diagrams to form an intention before writing code or tests
- **Rule:** Before implementing a new use case, sketch a sequence diagram of the objects and the messages between them; alter it freely, then throw it away.
- **Rationale:** Test-first is hard for novices because writing the first test requires an idea of what to test; experts can start because they have already formed an intention. Sequence diagrams are a cheap, low-commitment way to acquire that intention without writing code: they make convoluted interaction conversations comprehensible, they explicitly specify the messages between objects, and because objects should only communicate via public interfaces, they are a vehicle for exposing, experimenting with, and ultimately defining those interfaces. Their disposability is a feature: the cost of being wrong is very low and there is nothing to stop you changing your mind.
- **Trigger:** Starting a new feature or a new application; not knowing what the first test should assert; a design argument that cannot be settled in prose.
- **Counter-indication:** Lightweight agile design does not require creating and maintaining piles of artifacts. Diagrams are transient tools, not deliverables; do not keep or maintain them. Do not worry about UML conformance — do what works.
- **Locator:** §4.3.3 Using Sequence Diagrams; §4.3.8 Creating a Message-Based Application

### POODR-4.8 Segregate or omit tests of private methods
- **Rule:** Either do not test private methods at all, or if you must, keep those tests clearly separated from the tests of public methods.
- **Rationale:** Tests serve as documentation, and public methods should be thoroughly documented in them. A test of a private method tells a reader that method is depended-upon and safe, fooling them into unintentionally depending on the changeable part.
- **Trigger:** A test file that exercises helpers alongside the public API with no visible distinction; tests that force a method to be exported solely so they can call it.
- **Counter-indication:** The book permits testing private methods ("if you must") — it prohibits mixing them in undifferentiated with public-method tests.
- **Locator:** §4.4.1 Create Explicit Interfaces

### POODR-4.9 Create the interface even if it is imperfect
- **Rule:** Every time you create a class, declare its interfaces — intentionally, and without waiting to get them right.
- **Rationale:** Interfaces are difficult to get perfect: design skills always improve but are never perfected, and today's beautiful design may look ugly under tomorrow's requirement. But interfaces evolve, and to evolve they must first exist. It is the interfaces, more than the tests or the code, that define an application and determine its future.
- **Trigger:** Hesitating to commit to an API shape; leaving a module with no declared surface "until we know more."
- **Counter-indication:** None stated — this rule *is* the counter-indication to perfectionism.
- **Locator:** §4.4 Writing Code That Puts Its Best (Inter)Face Forward; §4.4.1

### POODR-4.10 Public methods should be about *what*, be explicitly marked, have durable names, and prefer keyword arguments
- **Rule:** Every public method should be (1) explicitly identified as public, (2) more about what than how, (3) named so the name will not need to change as far as you can anticipate, and (4) declared with keyword/named arguments.
- **Rationale:** Other people will invoke your methods, and it is your obligation to communicate which ones are dependable. The four criteria together make a method safe to depend on across time. (4) carries Ch3's argument-order rule forward into interface design.
- **Trigger:** Writing or reviewing any exported function. Detectable failures: a name containing an implementation detail or algorithm (`sortAndFilterByIndexMap`); a method whose name would have to change if the internals changed; positional argument lists on public functions.
- **Counter-indication:** Ch3 notes keywords are overkill for short, obvious, stable argument lists.
- **Locator:** §4.4.1 Create Explicit Interfaces

### POODR-4.11 Treat visibility keywords as communication, not enforcement
- **Rule:** Use whatever mechanism your language offers — visibility keywords, naming conventions, or comments — to communicate which methods are stable; do not rely on it to prevent access, and do not skip the communication because enforcement is impossible.
- **Rationale:** Ruby's `public`/`protected`/`private` serve two distinct purposes — indicating stability, and controlling visibility — and the two are very different things. Ruby supplies mechanisms for circumventing the restrictions anyway; the keywords are flexible barriers, not concrete restrictions, and anyone can get past them with effort. Any notion that you can prevent access this way is an illusion. Using them asserts two beliefs: that you know better today than future programmers will, and that they must be prevented from accidentally using something you currently consider unstable. Those beliefs may be right, but the most apparently stable methods may change regularly and the most initially unstable may survive. Many competent programmers omit the keywords and use comments or naming conventions instead, which supply the stability information without imposing restrictions and trust future programmers to choose well with better information. What matters is that the information is conveyed *somehow*.
- **Trigger:** Debating whether to use `private` vs `#private` vs `_underscore` vs a comment. The rule: pick one, apply it consistently, and stop worrying about whether it is enforceable.
- **Counter-indication:** The book explicitly permits using the keywords "if the illusion of control is a comfort." It does not permit conveying nothing.
- **Locator:** §4.4.1 → Public, Protected, and Private Keywords

### POODR-4.12 Honor other classes' public/private distinctions
- **Rule:** Interact with other classes using only their public interfaces; if your design forces you into a private method, rethink the design first and try hard to find an alternative.
- **Rationale:** Assume the authors of those classes were as intentional as you are and are trying, across time and space, to communicate which methods are dependable; their distinctions are intended to help you. Depending on a private interface increases your risk of being forced to change. When the private interface belongs to an external framework with periodic releases, the dependency is a time bomb: the person who created it leaves, the framework updates, the private method changes, and the application breaks in a way that baffles current maintainers. Such a dependency is a form of technical debt.
- **Trigger:** Reaching into a dependency's internals — deep import paths, undocumented options, monkey-patching, `as any` casts to access non-exported members, relying on a library's internal file layout.
- **Counter-indication:** POODR-4.13 covers the case where it turns out to be unavoidable.
- **Locator:** §4.4.2 Honor the Public Interfaces of Others

### POODR-4.13 If you must depend on a private interface, isolate the dependency
- **Rule:** When depending on a private interface is genuinely unavoidable, confine it to a single place using the Ch3 isolation techniques rather than letting it appear throughout the application.
- **Rationale:** You cannot always avoid the dependency, but you can prevent it from being referenced in many places. Depending on a private interface increases risk; isolating it keeps the risk minimal — and gives you exactly one place to change when the time bomb goes off.
- **Trigger:** More than one call site reaching into a dependency's internals.
- **Counter-indication:** None stated; this is the fallback, not the preference.
- **Locator:** §4.4.3 Exercise Caution When Depending on Private Interfaces

### POODR-4.14 Ask for what you want; do not tell the receiver how to do it
- **Rule:** Send one message that states the sender's goal, and let the receiver decide the steps; do not send a sequence of messages that scripts the receiver's procedure.
- **Rationale:** When Trip calls `clean_bicycle`, `pump_tires`, `lube_chain`, `check_brakes` on Mechanic, Trip knows many details about what Mechanic does and must change whenever Mechanic adds a step to bicycle preparation. Replacing the four with `prepare_bicycle` cedes the responsibility for knowing *how* to Mechanic, so Trip always gets correct behavior regardless of future improvements to Mechanic. A side effect is that Mechanic's public interface shrinks dramatically — from many methods to one — which means fewer methods for others to depend on, and therefore lower likelihood that Mechanic will someday change its public interface, break its promise, and force changes on many classes.
- **Trigger:** Highly mechanical: a caller invoking two or more methods on the *same* receiver in a fixed order; a comment or docstring describing a required call sequence; a receiver whose public methods are all verbs a caller must sequence; a change to the receiver that required editing every caller.
- **Counter-indication:** None stated. (The book's own progression shows this is a *step*, not the endpoint — POODR-4.16 goes further.)
- **Locator:** §4.3.4 Asking for "What" Instead of Telling "How"

### POODR-4.15 Minimize the context an object requires
- **Rule:** Design public interfaces so that senders can get what they want without knowing how the receiver implements it, and so that a receiver expects as little as possible from its surroundings.
- **Rationale:** Context is everything an object knows about other objects — a coat it wears everywhere. Any use of the object, including testing, requires establishing that context. Objects with simple context are easy to use and easy to test; objects with complicated context are hard to use and hard to test, requiring elaborate setup before they can do anything. The best possible situation is complete independence of context: an object that can collaborate without knowing who others are or what they do can be reused in novel and unanticipated ways.
- **Trigger:** A test that needs many lines of setup, deep object graphs, or many mocks before it can call the method under test; a class that cannot be constructed without three other classes; a function whose parameters are all "the whole world."
- **Counter-indication:** Complete context independence is stated as ideal, and the chapter admits it seems impossible at first glance; the achievable move is reduction, via *what*-not-*how* plus dependency injection.
- **Locator:** §4.3.5 Seeking Context Independence; §4.4.4 Minimize Context

### POODR-4.16 Trust the receiver: "I know what I want and I trust you to do your part"
- **Rule:** Tell a collaborator what you want, pass along whatever it needs to work out the details (often yourself), and trust it to behave appropriately — without knowing what it is or what it will do.
- **Rationale:** The chapter's three-stage progression maps designer maturity: "I know what I want and I know how you do it" (procedural — Trip directs Mechanic step by step); "I know what I want and I know what you do" (better — Trip asks Mechanic to prepare a bicycle); "I know what I want and I trust you to do your part" (Trip sends `prepare_trip(self)` and Mechanic calls back for the bicycles). In the third, Trip knows nothing about Mechanic yet still collaborates; all knowledge of how mechanics prepare trips is isolated inside Mechanic, and both objects become easier to change, test, and reuse. This blind trust is a keystone of object-oriented design: it lets objects collaborate without binding themselves to context, and is necessary in any application that expects to grow and change.
- **Trigger:** An object that holds a reference typed to a specific collaborator role and knows what that collaborator does; an object that would need editing if the collaborator's procedure changed. Ask: could the receiver be swapped for a different kind of preparer with no change to the sender?
- **Counter-indication:** The trusting design requires the receiver to call back for what it needs, adding a reciprocal expectation (Mechanic expects the argument to respond to `bicycles`). The context does not vanish; it moves and shrinks. (inference)
- **Locator:** §4.3.6 Trusting Other Objects; §4.3.5 Seeking Context Independence

### POODR-4.17 Exploit trust to extend without modifying
- **Rule:** When a sender trusts receivers rather than directing them, collect the receivers in a list and send each the same message, so new kinds of receiver can be added without changing the sender.
- **Rationale:** Once Trip merely sends `prepare_trip` and trusts each receiver to do whatever it does because of the kind of thing it is, Trip can hold many preparers or few. Newly introduced preparers can be added without changing any of Trip's code — you can extend Trip without modifying it.
- **Trigger:** A conditional dispatching on collaborator type; a method that must be edited every time a new kind of participant is added; a sequence of `if (x) doA(); if (y) doB();` over categories of collaborator.
- **Counter-indication:** None stated. (This is the Open/Closed Principle arrived at via message design rather than inheritance. (inference))
- **Locator:** §4.3.6 Trusting Other Objects

### POODR-4.18 Let a needed message reveal a missing object
- **Rule:** When a message feels innately correct to send but no existing object should reasonably receive it, do not force it onto an existing class — conclude that the receiver is an object you have not yet created, and create it.
- **Rationale:** In the FastFeet use case, `suitable_trips` is exactly what Customer wants and repeats across every sequence diagram because it feels right; the problem is not the sender but that no object's responsibility is to implement it. Putting it on Trip makes Trip know too much; putting the orchestration in Customer makes Customer know too much, tell others how to behave, and require too much context — both are Single Responsibility violations, revealed inescapably in the diagrams. The application needs an object embodying the rules at the intersection of Customer, Trip, and Bicycle: a `TripFinder`, which knows the suitability rules, does whatever is necessary to answer the message, and presents a consistent public interface while hiding messy, changeable internals. Extracting it also makes the behavior available to any other caller — a future web service, another touring company — in isolation. You do not send messages because you have objects; you have objects because you send messages.
- **Trigger:** Highly mechanical: (a) a caller orchestrating two or more other objects to answer one question; (b) a method whose natural home is disputed between two classes; (c) business rules that sit at the intersection of several entities; (d) a class accumulating behavior that is "about" several other classes. Any of these means a service/policy/finder object is missing.
- **Counter-indication:** None stated. The book notes you can arrive at the missing object by many routes; sequence diagrams are just the cheapest.
- **Locator:** §4.3.7 Using Messages to Discover Objects

### POODR-4.19 Create a public interface for a class that lacks one
- **Rule:** If you must use a class with an ill-defined or absent public interface, do not give up and start invoking all its methods — define an interface for it yourself.
- **Rationale:** Even if the original author defined no public interface, it is not too late to create one. Three options are offered, chosen by how often you will use it: add a new method to that class; create a new wrapper class and use it instead of the original; or place a single wrapping method in your own class. Any of these reduces your class's context, making it easier to reuse and simpler to test.
- **Trigger:** A caller invoking many methods on one third-party or legacy object; a library with a large undifferentiated surface; the situation of POODR-4.14's "before" picture where the receiver offers only fine-grained steps.
- **Counter-indication:** None stated; the choice among the three options is "do what best suits your needs."
- **Locator:** §4.4.4 Minimize Context

### POODR-4.20 Obey the Law of Demeter: talk only to immediate neighbors
- **Rule:** Do not route a message to a third object via a second object of a different type; restrict the set of objects a method sends messages to.
- **Rationale:** The Law of Demeter is a set of coding rules that results in loosely coupled objects. It is often paraphrased as "only talk to your immediate neighbors" or "use only one dot." Chained calls are colloquially train wrecks — each method name a train car, each dot a connection — and are an indication that you might be violating Demeter.
- **Trigger:** Two or more dots in an expression where the intermediate values are of different types: `customer.bicycle.wheel.rotate()`, `order.customer.address.zip`.
- **Counter-indication:** Loose coupling is nearly always a virtue but is only one component of design and must be balanced against competing needs. Some Demeter violations are harmless; see POODR-4.22 and POODR-4.23. Demeter became a "law" because a human decided so — it is more like "floss every day" than like gravity, and occasional violations will not collapse the universe. Its fixed rules are not an end in themselves; like every design principle it exists in service of your overall goals.
- **Locator:** §4.5 The Law of Demeter; §4.5.1 Defining Demeter

### POODR-4.21 Judge a chain against transparent, reasonable, usable, exemplary (TRUE)
- **Rule:** Evaluate a suspected Demeter violation by asking whether the code is transparent, reasonable, usable, and exemplary — not by counting dots.
- **Rationale:** The book runs `customer.bicycle.wheel.rotate` through all four. *Not reasonable:* if Wheel changes `tire` or `rotate`, `depart` may have to change, though Trip has nothing to do with Wheel — unnecessarily raising the cost of change. *Not transparent:* changing `tire` or `rotate` may break `depart`, and because Trip is distant and apparently unrelated the failure will be completely unexpected. *Not usable:* Trip cannot be reused unless it has access to a customer with a bicycle that has a wheel and a tire — too much context. *Not exemplary:* the pattern will be replicated by others, producing more code with the same problems; this style breeds itself.
- **Trigger:** Any chain you are deciding whether to fix. Run the four questions.
- **Counter-indication:** None stated.
- **Locator:** §4.5.2 Consequences of Violations

### POODR-4.22 Distinguish reaching for a distant attribute from reaching for distant behavior
- **Rule:** Reaching through intermediates to *read* a stable attribute may be acceptable; reaching through intermediates to invoke behavior — or to *change* the value you retrieved — is a violation that should be removed.
- **Rationale:** Even experienced designers argue about how firmly Demeter applies to chains that return attributes. It may be cheapest in a specific case to reach through intermediates for a distant attribute; balance the likelihood and cost of change against the cost of removing the violation. For example, when printing a report over a set of related objects, explicitly naming the intermediate objects and changing the report later if necessary may be the most rational and cost-efficient strategy, because the risk from Demeter violations is low for stable attributes. But this tradeoff holds only as long as you are not changing the value you retrieve: if the intent is to alter the result, the code is not retrieving an attribute, it is implementing behavior that belongs in the distant object, and the chain becomes just like a behavior chain — inherently high cost, and the violation should be removed.
- **Trigger:** Mechanical test on a chain: is the terminal call a read of a stable value, or does it invoke behavior / feed a mutation? `a.b.c.d` read into a template is one case; `a.b.c.d = x` or `a.b.c.rotate()` is the other.
- **Counter-indication:** This is itself the counter-indication to blanket Demeter enforcement; the licence is narrow (stable attributes, read-only, cost-justified).
- **Locator:** §4.5.2 Consequences of Violations

### POODR-4.23 Evaluate chains by the types of the intermediates, not by counting dots
- **Rule:** A chain is not a Demeter violation if all the intermediate objects are of the same type; check the types along the chain rather than the number of dots.
- **Rationale:** `hash.keys.sort.join(',')` is perfectly reasonable despite the abundance of dots. `keys` returns an Enumerable, `keys.sort` returns an Enumerable, `keys.sort.join` returns a String — by strict typing there is a slight violation, but if you accept that the expression returns an Enumerable of Strings, all intermediates share a type and there is no violation. Removing the dots from such a line may raise your costs instead of lowering them.
- **Trigger:** A multi-dot expression where every intermediate is the same abstraction — collection pipelines, string builders, fluent/immutable APIs, promise chains. These are not train wrecks.
- **Counter-indication:** The exemption is about *same type*, not about *fluent style*; a fluent API that hops between unrelated types is still a chain across objects. (inference)
- **Locator:** §4.5.2 Consequences of Violations

### POODR-4.24 Use delegation to remove train wrecks, but know it can hide rather than fix coupling
- **Rule:** Delegation — forwarding a message on to another object, usually via a wrapper method — removes train wrecks, but only apply it when the wrapper genuinely encapsulates knowledge rather than merely concealing the chain.
- **Rationale:** A wrapper method encapsulates, or hides, knowledge that would otherwise be embodied in the message chain. Delegation is tempting because it removes the *visible evidence* of violations, and it is sometimes useful — but beware: it can produce code that obeys the letter of the law while ignoring its spirit. Using delegation to hide tight coupling is not the same as decoupling the code.
- **Trigger:** You are about to add a forwarding method purely to make a lint rule or a dot-count pass. Ask whether the caller's knowledge of the object graph actually decreased.
- **Counter-indication:** This is the whole rule — delegation is the tempting-but-partial answer; POODR-4.25 is the real one.
- **Locator:** §4.5.3 Avoiding Violations

### POODR-4.25 Listen to Demeter: a train wreck means a public interface is missing
- **Rule:** Treat every train wreck as a signal that some object lacks a public interface; fix it by asking what the sender actually wants from its immediate neighbor and putting that message on the neighbor.
- **Rationale:** Demeter is trying to tell you something, and it isn't "use more delegation." Message chains occur when your design thinking is unduly influenced by objects you already know: familiarity with the public interfaces of known objects leads you to string them together to reach distant behavior. Reaching across disparate objects is tantamount to saying there is behavior over there that you need here and you know how to go get it — the code knows both *what* it wants and *how* to navigate to it, exactly the tight coupling that made Trip know how Mechanic prepares a bike. Beyond the obvious risk of forced change, the deeper problem is that the sender binds itself to a specific implementation and cannot be reused in any other context: customers must always have bicycles which must have wheels that rotate. Asking instead what `depart` wants from `customer` gives the obvious answer — `customer.ride` — which hides implementation details from Trip and reduces both its context and its dependencies. It also generalizes: when FastFeet starts leading hiking trips it is far easier to move from `customer.ride` to `customer.depart` or `customer.go` than to disentangle a message chain from the application. Train wrecks are clues to objects whose public interfaces are lacking; shifting to a message-based point of view turns the messages you find into public interfaces on the objects they lead you to discover. Stay bound to existing domain objects and you will assemble their existing interfaces into long chains and miss the chance to construct flexible ones.
- **Trigger:** Any chain reaching distant behavior. Procedure: name what the sender wants in one phrase; that phrase is the message; put it on the immediate neighbor.
- **Counter-indication:** None stated.
- **Locator:** §4.5.4 Listening to Demeter

## Vocabulary
- **Public interface** — the methods of a class intended to be used by others; the class's "menu"; reveals its primary responsibility, expected to be invoked, will not change on a whim, safe to depend on, thoroughly documented in tests.
- **Private interface** — all other methods; implementation details, not expected to be sent by others, may change for any reason, unsafe to depend on, may not appear in tests.
- **Interface (second sense)** — a set of messages that spans classes and is independent of any one of them; almost a virtual class — any class implementing the required methods can act like that kind of thing. Deferred to Ch5 (duck typing).
- **Context** — the things an object knows about other objects; "a coat it wears everywhere," which must be established for any use, including testing.
- **Context independence** — the ideal state in which an object collaborates without knowing who others are or what they do, enabling reuse in unanticipated ways.
- **Domain object** — a noun in the application with both data and behavior, persistent and database-backed; obvious, easy to find, and a trap for the unwary.
- **Sequence diagram** — a UML diagram showing objects and the messages passing between them; a transient, disposable design tool used to form an intention.
- **Intention** — a formed mental map of the objects and messages needed to satisfy a use case, which is what makes it possible to write the first test.
- **What vs. how** — the distinction between a message that states the sender's goal and one that scripts the receiver's procedure.
- **Trust** — the stance in which a sender knows what it wants and relies on the receiver to do its part, without knowing what the receiver is or does; described as a keystone of OO design.
- **Law of Demeter** — a set of coding rules for loose coupling; prohibits routing a message to a third object via a second object of a different type; "only talk to your immediate neighbors," "use only one dot."
- **Train wreck** — a message chain of several dots, where each method name is a train car and each dot a coupling between cars.
- **Delegation** — passing a message on to another object, often via a wrapper method that encapsulates knowledge the chain would otherwise embody.
- **TRUE** — Ch2's criteria (transparent, reasonable, usable, exemplary) used here to judge Demeter violations.
- **`protected` (Ruby)** — an unstable method that permits an explicit receiver as long as the receiver is `self` or an instance of the same class or a subclass. (Ruby-specific; no direct TS equivalent — see translation notes.)

## Smells and diagnostics
- **Everything is public** — detect: a class or module with no distinction between stable API and internals; every method exported — prescribes: declare the interfaces explicitly, by keyword, naming convention, or comment (POODR-4.2, POODR-4.11).
- **Telling how (procedural direction)** — detect: a caller invoking several methods on the same receiver in a required order — prescribes: replace with one message naming the sender's goal; the receiver's public interface shrinks (POODR-4.14).
- **Large public interface on a receiver** — detect: many fine-grained verb methods exported — prescribes: it is the mirror image of a caller telling it how; collapse to a *what* message (POODR-4.14).
- **Heavy test setup** — detect: many lines of construction or mocking before the assertion — prescribes: the object's context is too large; reduce context via injection and *what*-not-*how* (POODR-4.15).
- **Caller owns the rules** — detect: a class orchestrating two or more collaborators and holding the business rules that combine them — prescribes: a missing object exists at that intersection; extract it (POODR-4.18). In the book, Customer had become the owner of trip-suitability rules.
- **Message with no good receiver** — detect: a call you want to write but every candidate class is the wrong home — prescribes: the message is right, the object is missing; create it (POODR-4.18).
- **Design centered on database tables** — detect: every class maps to a persisted entity; behavior coerced into entities — prescribes: focus on messages, look for the non-obvious objects they imply (POODR-4.6).
- **Train wreck** — detect: two or more dots crossing objects of different types, terminating in behavior or a mutation — prescribes: ask what the sender wants from its immediate neighbor and add that message there; do not merely delegate (POODR-4.25, POODR-4.24).
- **Delegation-as-cover** — detect: forwarding methods added only to satisfy a dot-count rule, with the caller's knowledge of the object graph unchanged — prescribes: real decoupling, not letter-of-the-law compliance (POODR-4.24).
- **Reaching into another module's internals** — detect: deep imports, casts, monkey patching, use of undocumented options — prescribes: rethink the design; if truly forced, isolate to one place (POODR-4.12, POODR-4.13).
- **Tests documenting private methods** — detect: tests exercising helpers indistinguishably from public API — prescribes: omit or segregate them (POODR-4.8).
- **Woven-mat message pattern** — detect: no visible pattern in which object sends what to whom; any object may send any message to any other — prescribes: constrain communication to declared public interfaces; the target shape is islands with occasional bridges (§4.1).

## Procedures

### P4-A: Design a new use case from messages
1. Write the use case as one sentence naming the actor, the goal, and the constraints.
2. Sketch a sequence diagram translating the nouns to objects and the action to a message.
3. For the receiver of each message ask: "should this receiver be responsible for responding to this message?"
4. For each participant, list what it has to know for this design to work. Compare designs by that list — shorter is better.
5. If a message feels right but no receiver should own it, name a new object for it (P4-D).
6. Discard the diagram. Keep the intention, and use it to write the first test.

### P4-B: Classify a method as public or private
1. Does it reveal the class's primary responsibility?
2. Do you expect others to invoke it?
3. Will its name and signature survive foreseeable change?
4. Is it safe for others to depend on?
5. Is it (or should it be) thoroughly documented by tests?
6. All five yes → public, marked explicitly, named for *what*, with keyword arguments. Any no → private, marked, and either untested or tested separately.

### P4-C: Convert "telling how" into "asking for what"
1. Find a caller invoking multiple methods on one receiver.
2. Name, in one phrase, the outcome the caller wants.
3. Add a single method to the receiver with that name; move the sequence of calls into it.
4. Delete the fine-grained methods from the receiver's public interface (make them private).
5. Push further: could the caller pass itself and let the receiver ask back for what it needs? If yes, the caller stops knowing what the receiver does at all (POODR-4.16).
6. Check: can the caller now hold a collection of different receivers and send them all the same message? If yes, you can extend it without modifying it.

### P4-D: Discover a missing object
1. Identify the message that feels innately correct but has no good receiver.
2. Confirm the diagnosis: does every candidate receiver end up knowing too much, or does the sender end up orchestrating?
3. Name the new object after the responsibility, not the entities (Finder, Policy, Calculator — a role, not a table).
4. Give it the message as its public interface; move the rules inside it.
5. Verify the new object hides changeable internals behind a consistent interface, and that the extracted behavior is now usable by callers other than the original one.

### P4-E: Fix a Demeter violation
1. Check the intermediates' types. Same type throughout → not a violation, leave it (POODR-4.23).
2. Check the terminal operation. Reading a stable attribute → weigh cost of change against cost of removal; may be acceptable (POODR-4.22).
3. Mutating the retrieved value, or invoking behavior → treat as a real violation.
4. Run TRUE: is it transparent, reasonable, usable, exemplary?
5. Ask what the sender wants from its *immediate neighbor*, in the neighbor's own vocabulary.
6. Add that message to the neighbor's public interface and call it. Prefer this over adding a delegating pass-through, which may hide the coupling instead of removing it.

## TypeScript translation notes
- **Visibility**: TS offers three distinct mechanisms with different semantics from Ruby's. `private`/`protected` are compile-time only and erased at runtime — pure communication, exactly matching POODR-4.11's "flexible barriers, not concrete restrictions." `#private` fields are genuinely enforced at runtime, which is *stronger* than anything Ruby offers, and a leading `_` is a pure naming convention. Any of the three satisfies the book's requirement; the book's point is that the choice is about communication, so pick one convention per codebase and be consistent.
- **`protected` does not translate**: Ruby's `protected` (explicit receiver allowed if it is another instance of the same class) is a distinct concept from TS's `protected` (accessible in subclasses). Ruby-protected's usual purpose — comparing two instances of the same class — is done in TS with a normal `private` member, since TS `private` is class-scoped, not instance-scoped: `other.balance` compiles fine inside the class that declares `private balance`.
- **Module-level interfaces**: TS's real public/private boundary is usually the module's `export` list, not class keywords. An unexported function in a module is genuinely private to it. Treat the module's exports as the public interface described in §4.2.1 and apply POODR-4.3 to each export. Barrel files (`index.ts`) are the place to declare the package's public interface explicitly; deep imports past a barrel are the POODR-4.12 violation.
- **"Interface" is overloaded**: the book's *second* sense of interface (a set of messages spanning classes, a virtual class) is exactly a TS `interface` or type alias — the language gives you a first-class name for it. The book's *first* sense (methods within a class exposed to others) has no TS keyword; it is expressed by visibility modifiers plus exports. Do not let the keyword collapse the two ideas.
- **`interface` names describe roles, not classes**: to get the trusting design of POODR-4.16, type the field as the role interface (`Preparer`) and never as the concrete class. TS's structural typing means implementers need no `implements` clause, which preserves the duck-typing flexibility while giving you a declared abstraction to count dependents on.
- **Testing private methods**: the JS ecosystem tempts you to export helpers "for testing" or reach in with `(obj as any)._helper`. Both violate POODR-4.8's spirit by documenting the unstable surface. If you must, keep those tests in a clearly named separate file/describe block.
- **Optional chaining hides train wrecks**: `a?.b?.c?.d` reads as null-safety but is the same coupling as `a.b.c.d`; the `?.` makes lint rules and reviewers less likely to flag it. Count it as a chain. (inference)
- **Demeter and same-type chains**: the §4.5.2 exemption maps cleanly onto array method pipelines (`xs.filter(...).map(...).join(',')`), promise chains, and immutable builder APIs — all intermediates share a type, so these are not violations regardless of dot count. Object-graph navigation (`order.customer.address.zip`) is the real train wreck.
- **Delegation mechanics**: Ruby's `delegate.rb`/`forwardable.rb` have no TS built-in. The closest are explicit forwarding methods, or a `Proxy`. Note that POODR-4.24's warning applies with extra force to `Proxy`-based auto-delegation: it removes every visible dot while leaving the coupling entirely intact.
- **Keyword arguments** on public methods (POODR-4.10 item 4): use a single destructured options object with a named type. See Ch3 notes.
- **Sequence diagrams**: Mermaid `sequenceDiagram` blocks are the cheapest modern equivalent and keep the book's disposability property — write them in a scratch file or a PR description, not in the repo as maintained artifacts. (inference)

## Quotable
- "You don't send messages because you have objects, you have objects because you send messages." — §4.3.3 Using Sequence Diagrams
- "I know what I want, and I trust you to do your part." — §4.3.6 Trusting Other Objects
- "only talk to your immediate neighbors" / "use only one dot" — §4.5.1 Defining Demeter
- "Using delegation to hide tight coupling is not the same as decoupling the code." — §4.5.3 Avoiding Violations
- "It is more important that a well-defined interface exists than that it be perfect." — §4.4 Writing Code That Puts Its Best (Inter)Face Forward

## Cross-references
- Ch2 (Single Responsibility) — public methods should read like a description of the class's responsibilities; the TRUE criteria used in §4.5.2 come from Ch2; the two failed FastFeet designs are diagnosed as SRP violations.
- Ch3 (Managing Dependencies) — §3.1.3 explicitly defers message chains to this chapter's Law of Demeter section; "depend on things that change less often than you do" is extended from classes to methods in §4.2.3; dependency injection is named in §4.3.5 as the known technique for collaborating without knowing who; §4.4.3 sends you back to Ch3's isolation techniques for unavoidable private-interface dependencies; §4.4.1's "prefer keyword arguments" restates §3.2.3; §4.4.4's wrapper class/method options restate §3.2.3's wrapping-method advice.
- Ch5 (Duck Typing) — the second sense of "interface" (a set of messages defining a virtual class) is deferred here and taken up there; POODR-4.16's trusting design plus POODR-4.17's collection of preparers is duck typing in practice.
- Ch9 (Designing Cost-Effective Tests) — POODR-4.8's rule about tests as documentation of the public interface.
- POODR-4.17 is the Open/Closed Principle reached through message design. (inference)
