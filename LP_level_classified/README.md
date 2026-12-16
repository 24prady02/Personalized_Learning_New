# LP level classification: how each question gives its level, and how the overall level is calculated

Twenty student answers about one small loop program (LP01 to LP20). **Part 1** shows, for every question and answer,
which rule gives its level. **Part 2** shows how one overall level is calculated for the whole answer. Each run has
its own folder under `runs/`, whose README works through the calculation with that run's numbers.

```java
int i, n = 5;
for (i = 1; i < n; i++)
    i++;
    System.out.println(i);
System.out.println(i);
```

(LP17 and LP18 use the program as the student first wrote it, with two missing `;` and lowercase `system`.)

# Part 1. How each question gives its level

## The rule for the level

A level is never asked from the model. The graph lists, for every concept, the **ways** in which an answer can show
each level (the indicators). The model only says which ways the student's words show, and which wrong rules the
student holds. The level then follows from the first of these rules that fits:

| Rule | When it applies | Level it gives | Source |
|---|---|---|---|
| (a) | A wrong rule (misconception) is held on the concept | **L0**, whatever else is shown | Lister et al. 2006, p. 2: a prestructural response manifests “a significant misconception of programming”; Teague & Lister 2014, p. 1; ProgMiscon (Chiodini et al. 2021), p. 2 |
| (b) | Only L0 ways are shown (everyday reading, inconsistent trace) | **L0** | Pea 1986, p. 2; Teague & Lister 2014, p. 1 (“cannot trace code”) |
| (c) | Otherwise | the **highest** level at which a way is shown; one shown way is enough | Lister et al. 2006, p. 2 (the SOLO levels build on each other); Jin, Lima & Wang 2025, p. 6 (an answer is scored at the level whose indicator it shows) |
| (d) | No way is shown and no mistake is held | **no level** | Workbook boundary: “a bare correct output is not levelled” |

The ways, with what the answer does and where each level stops:

| Level | Way (indicator) | What the answer does | Where the level stops |
|---|---|---|---|
| L0 | everyday reading | reads the code with the everyday or maths meaning of its words | any correct, programming-specific statement makes it L1 or higher |
| L0 | misconception | applies a documented wrong rule that the language disproves | a single slip in an otherwise rule-correct trace is L2 with an error |
| L0 | inconsistent trace | applies the right rule at one place and a wrong rule at another in the same trace | a slip under one consistent, correct rule is L2 with an error |
| L1 | names the element | names or describes the construct correctly | covering every part of the code in order is L2 |
| L1 | states the rule | states the rule, without applying it to the values | applying it to this code's values is L2 |
| L2 | line by line trace | executes each statement in order with its values | stating the purpose of the whole is L3 |
| L2 | output prediction | gives the output and justifies it value by value | a bare correct output is not levelled |
| L2 | one step execution | gives the change one execution makes | one step of a longer fragment is L1 |
| L3 | relation to neighbour | explains how the concept works with another construct in the same code | two separate correct rules are L1; running them in sequence is L2 |
| L3 | purpose of the whole | says what the code does for all inputs, deduced from the code | a purpose guessed from traced cases is L2 |
| L4 | predict a change | predicts the effect of a change it adds itself or that goes beyond the question | predicting the change the question gives is L3; re-tracing the changed code is L2 |
| L4 | diagnose an error | names the rule, the kind of error and the class of inputs beyond the given case | diagnosing the error the question points to is L3 |
| L4 | transfer to a new program | adds a generalization or an unasked use of the construct to the new problem | solving the new problem the question gives is L3; reproducing a familiar program is L1 to L3 |

Scoring by indicators, one concept at a time, follows Jin, Lima & Wang 2025, *EM:IP*, p. 2: “Analytic rubrics specify
indicators to be detected from students’ responses”, and p. 5: “analytical rubrics that contain item-specific
indicators for each LP level”. The levels and their ways are fixed before any answer is read (Jin et al. 2019, p. 6).

## How L4 is decided: a check after the overall level is L3

A single concept is levelled from L0 to L3 only. L4 is decided once, for the whole answer. This is this project's
own step.

**The rule.** L4 is a response that “goes beyond the immediate problem to be solved” (Lister et al. 2006), “beyond the
task requirements” (Vrachnos & Jimoyiannis 2017). Doing what the question asks is relational (L3), even when the
question itself gives a change, an error or a new problem. The levels build on each other, so an answer must first be
L3. (The quotations are those given in the task description for this step; they were not checked again against the
papers here.)

**The steps.**

1. **Each concept gets a level from L0 to L3.** The three ways that the graph files at L4 (predict a change, diagnose
   an error, transfer to a new program) are still offered and labelled, but a shown one counts as a way at L3: an
   answer that predicts the change, finds the error or writes the program that the question asks for has met the task.
2. **The overall level** is calculated as in Part 2. This is the base level.
3. **The L4 check**, only when the base level is L3. The L4 ways that the graph gives for every component of the
   answer (each “predict a change”, “diagnose an error” and “transfer to a new program” edge, with its exact rule) are
   put to the model in one question, with the code, the question and the numbered clauses. For each way the model
   answers *beyond* (the answer does it and adds something the question and the code do not contain), *within* (the
   answer does it with what the question or the code gives) or *not shown*.
4. **Rules decide.** A *beyond* counts only when its confidence is above 0.60, its clauses are not all clauses of a
   held mistake, and the rules find something new in those clauses: a code token or construct, a concept named by its
   exact name or a code token, an input condition, or a general rule (“whenever”, “any loop that”) that is in neither
   the code nor the question. A number or an output from tracing the code is never new, and a construct named as
   absent (“without braces”) is not new.
5. **The final level.** At least one counting *beyond*: L4. Otherwise the base level stands.

**On the 20 scenarios.** Six answers reach a base level of L3 and are checked.

| Run | What the question gives | Clause that goes beyond | Final level |
|---|---|---|---|
| [LP09](runs/LP09/) | a count to explain | none: “Without braces …” states the rule that explains this code | L3 |
| [LP14](runs/LP14/) | a count to explain | none | L3 |
| [LP15](runs/LP15/) | “for any value of n” | none: “for n = 6 it would be 7” is inside “any value of n” | L3 |
| [LP16](runs/LP16/) | the change itself (braces around the two lines) | none: predicting the change the question gives is the task | L3 |
| [LP17](runs/LP17/) | the errors of this program | “… a silent logic error whenever a braceless loop is followed by indented lines”: a rule for every such loop | **L4** |
| [LP19](runs/LP19/) | a new loop to write | “If I wanted more than one statement repeated I would add braces”: braces are in neither the code nor the question | **L4** |

How this step was arrived at (two earlier trials and their results) is in [NOTES.md](NOTES.md).

## The 20 questions: which rule gives each one its level

For LP17 and LP19 the level in the heading is the level of the whole answer after the L4 check; a single concept is never above L3.

For each scenario: the question, the answer, the words that decide, what those words are (the way), the rule that
turns the way into the level, and why it is not a neighbouring level.

### [LP01](runs/LP01/): L0 (prestructural), by “everyday reading”

- **Question.** What is printed? Explain, pass by pass, what happens to i.
- **Student's answer.** It counts from 1 to 5, so it prints 1, 2, 3, 4, 5. 'For i from 1 to n' means do it for each number.
- **Words in the answer that decide.** “'For i from 1 to n' means do it for each number”
- **What these words are.** The answer reads the code with the everyday or maths meaning of its words. This is the way “everyday reading”, which the graph places at L0.
- **Rule that gives the level.** **Rule (b).** The only way shown is an L0 way (“everyday reading”), so the concept is **L0**.
- **Why not another level.** The student explains the header by what the English words mean, not by any rule of Java: no test, no update, no body is mentioned. Nothing in the answer is a programming statement, so it cannot be L1. That is the everyday reading, L0. (The line in the rules: any correct, programming-specific statement makes it L1 or higher.)
- **Concept the level is given on.** `for_loop`.
- **What the run gave for the whole answer.** L0 (expected L0; match: yes).

### [LP02](runs/LP02/): L0 (prestructural), by “misconception”

- **Question.** How many times is System.out.println executed? Explain your reasoning.
- **Student's answer.** println runs 3 times. The indented println is inside the loop, so it runs on both passes and prints 2 and 4, and then the last println prints 5.
- **Words in the answer that decide.** “The indented println is inside the loop, so it runs on both passes”
- **What these words are.** The answer applies a documented wrong rule that the language disproves. This is the way “misconception”, which the graph places at L0.
- **Rule that gives the level.** **Rule (a).** A wrong rule is held on the concept, so the concept is **L0**, whatever else the answer shows.
- **Why not another level.** The student states a rule: indentation puts a statement in the loop body. Java disproves it (without braces the body is one statement). The passes themselves are counted correctly, but the answer rests on the wrong rule, so it is L0 and not an L2 trace with a slip. (The line in the rules: a single slip in an otherwise rule-correct trace is L2 with an error.)
- **Concept the level is given on.** `loop_body`; wrong rule: StatementAfterLoopInBody.
- **What the run gave for the whole answer.** L0 (expected L0; match: yes).

### [LP03](runs/LP03/): L0 (prestructural), by “misconception”

- **Question.** How many times does the body of the for loop run? Explain your reasoning.
- **Student's answer.** The body runs 4 times, for i = 1, 2, 3 and 4. The header says i < 5 and i++, so it runs 4 times; the i++ inside the body does not change how many times the loop runs.
- **Words in the answer that decide.** “the i++ inside the body does not change how many times the loop runs”
- **What these words are.** The answer applies a documented wrong rule that the language disproves. This is the way “misconception”, which the graph places at L0.
- **Rule that gives the level.** **Rule (a).** A wrong rule is held on the concept, so the concept is **L0**, whatever else the answer shows.
- **Why not another level.** The student says outright that a change to the loop variable in the body does not reach the condition. That is a wrong rule (BodyChangeIgnoredByCondition), stated as the reason for the count of 4. L0. (The line in the rules: a single slip in an otherwise rule-correct trace is L2 with an error.)
- **Concept the level is given on.** `loop_variable`; wrong rule: BodyChangeIgnoredByCondition.
- **What the run gave for the whole answer.** L0 (expected L0; match: yes).

### [LP04](runs/LP04/): L0 (prestructural), by “misconception”

- **Question.** What is the value of i when the second println runs? Explain how i gets that value.
- **Student's answer.** i is 5. The loop runs for i = 1, 2, 3, 4 and stops when i reaches 5; the i++ in the body does not affect the count.
- **Words in the answer that decide.** “the i++ in the body does not affect the count”
- **What these words are.** The answer applies a documented wrong rule that the language disproves. This is the way “misconception”, which the graph places at L0.
- **Rule that gives the level.** **Rule (a).** A wrong rule is held on the concept, so the concept is **L0**, whatever else the answer shows.
- **Why not another level.** Boundary case. The value given, 5, is correct, so a reader looking only at the output would say L2. But the reason is the same wrong rule as in LP03, and under that rule the loop would run for i = 1, 2, 3, 4. A right value reached by a wrong rule is L0, not L2. (The line in the rules: a single slip in an otherwise rule-correct trace is L2 with an error.)
- **Concept the level is given on.** `loop_variable`; wrong rule: BodyChangeIgnoredByCondition.
- **What the run gave for the whole answer.** L0 (expected L0; match: yes).

### [LP05](runs/LP05/): L0 (prestructural), by “misconception”

- **Question.** How many times does the body of the for loop run? Explain your reasoning.
- **Student's answer.** The body runs once. i++ adds 2, so after the body i is 3, and the update makes it 5. Then 5 < 5 is false, so the loop stops.
- **Words in the answer that decide.** “i++ adds 2”
- **What these words are.** The answer applies a documented wrong rule that the language disproves. This is the way “misconception”, which the graph places at L0.
- **Rule that gives the level.** **Rule (a).** A wrong rule is held on the concept, so the concept is **L0**, whatever else the answer shows.
- **Why not another level.** The student states a wrong rule about the operator itself (IncrementByTwo) and builds the whole count on it. The rest of the reasoning is consistent with that rule, so it is a held misconception, L0, not a slip. (The line in the rules: a single slip in an otherwise rule-correct trace is L2 with an error.)
- **Concept the level is given on.** `increment_operators`; wrong rule: IncrementByTwo.
- **What the run gave for the whole answer.** L0 (expected L0; match: yes).

### [LP06](runs/LP06/): L0 (prestructural), by “misconception”

- **Question.** What is printed? Explain, pass by pass, what happens to i.
- **Student's answer.** It never stops. Each pass starts again with i = 1, so i goes 1, 2, 3 and back to 1, and the println lines are never reached.
- **Words in the answer that decide.** “Each pass starts again with i = 1”
- **What these words are.** The answer applies a documented wrong rule that the language disproves. This is the way “misconception”, which the graph places at L0.
- **Rule that gives the level.** **Rule (a).** A wrong rule is held on the concept, so the concept is **L0**, whatever else the answer shows.
- **Why not another level.** The student says the initialisation of the for header runs again on every pass (ForInitRepeats), which Java disproves: it runs once. The conclusion (it never stops) follows from that wrong rule. L0. (The line in the rules: a single slip in an otherwise rule-correct trace is L2 with an error.)
- **Concept the level is given on.** `for_loop`; wrong rule: ForInitRepeats.
- **What the run gave for the whole answer.** L0 (expected L0; match: yes).

### [LP07](runs/LP07/): L0 (prestructural), by “inconsistent trace”

- **Question.** What is printed? Explain, pass by pass, what happens to i.
- **Student's answer.** Pass 1: i++ makes i 2 and println prints 2, then the update makes it 3. Pass 2: i++ makes it 4 and the update makes it 5. 5 < 5 is false, so the loop stops and the last line prints 5. Output: 2 and 5.
- **Words in the answer that decide.** “Pass 1: i++ makes i 2 and println prints 2 … Pass 2: i++ makes it 4 and the update makes it 5”
- **What these words are.** The answer applies the right rule at one place and a wrong rule at another in the same trace. This is the way “inconsistent trace”, which the graph places at L0.
- **Rule that gives the level.** **Rule (b).** The only way shown is an L0 way (“inconsistent trace”), so the concept is **L0**.
- **Why not another level.** On pass 1 the println is treated as part of the body; on pass 2 it is not. The same trace applies the right rule in one place and a wrong one in another, with no rule stated. That is an inconsistent trace, L0. It is not L2, because a slip under one consistent rule would treat both passes the same way. (The line in the rules: a slip under one consistent, correct rule is L2 with an error.)
- **Concept the level is given on.** `loop_body`.
- **What the run gave for the whole answer.** L0 (expected L0; match: yes).

### [LP08](runs/LP08/): L1 (unistructural), by “names the element”

- **Question.** How many times is System.out.println executed? Explain your reasoning.
- **Student's answer.** The program has two System.out.println statements and one for loop. The for loop has a header with a start, a condition and an update, and a body.
- **Words in the answer that decide.** “The for loop has a header with a start, a condition and an update, and a body”
- **What these words are.** The answer names or describes the construct correctly. This is the way “names the element”, which the graph places at L1.
- **Rule that gives the level.** **Rule (c).** The highest way shown is “names the element”, and that way sits at L1, so the concept is **L1**.
- **Why not another level.** The student names the parts of the program correctly and stops there: no count is given, although the question asks for one. Naming the construct is L1. Going through every part in order with its values would be L2. (The line in the rules: covering every part of the code in order is L2.)
- **Concept the level is given on.** `for_loop`.
- **What the run gave for the whole answer.** L1 (expected L1; match: yes).

### [LP09](runs/LP09/): L3 (relational), by “relation to neighbour”

- **Question.** How many times is System.out.println executed? Explain your reasoning.
- **Student's answer.** Without braces a for loop repeats only the one statement right after its header. The indentation does not matter, so the println lines are not part of the loop.
- **Words in the answer that decide.** “Without braces a for loop repeats only the one statement right after its header. The indentation does not matter, so the println lines are not part of the loop”
- **What these words are.** The answer puts two rules together (what a loop without braces repeats, and that indentation has no effect) and draws from them how the parts of this code stand to each other: the println lines are outside the loop. This is the way “relation to neighbour”, which the graph places at L3.
- **Rule that gives the level.** **Rule (c).** The way “states the rule” (L1) is shown as well, but the highest way shown is “relation to neighbour”, and that way sits at L3, so the concept is **L3**.
- **Why not another level.** Stating the braces rule alone would be L1. The answer goes on: it adds the rule about indentation and concludes which statements belong to the loop, so the rules are related to each other and to the code. That is L3. It is not L4: everything said explains the given code and nothing goes beyond the question. (The expected level of this scenario was L1, “states the rule”, until 2026-12-16; it was set to L3 because the answer as written links two rules to a conclusion. The answer still gives no count, which is why L1 was first intended; the set now has no answer written for “states the rule” alone.)
- **Concept the level is given on.** `loop_body`.
- **What the run gave for the whole answer.** L3 (expected L3; match: yes).

### [LP10](runs/LP10/): L2 (multistructural), by “line by line trace”

- **Question.** What is printed? Explain, pass by pass, what happens to i.
- **Student's answer.** i starts at 1. 1 < 5 is true, the body i++ makes i 2, the update makes it 3. 3 < 5 is true, the body makes it 4, the update makes it 5. 5 < 5 is false, so the loop stops. Only i++ was in the loop. Then the two println lines print 5 and 5.
- **Words in the answer that decide.** “1 < 5 is true, the body i++ makes i 2, the update makes it 3. 3 < 5 is true …”
- **What these words are.** The answer executes each statement in order with its values. This is the way “line by line trace”, which the graph places at L2.
- **Rule that gives the level.** **Rule (c).** The highest way shown is “line by line trace”, and that way sits at L2, so the concept is **L2**.
- **Why not another level.** Every statement is executed in order with its value: test, body, update, test again, then the two println lines. All of it is correct and consistent. That is a line-by-line trace, L2. The student does not say what the code is for, which would be L3. (The line in the rules: stating the purpose of the whole is L3.)
- **Concept the level is given on.** `for_loop`, `loop_body`.
- **What the run gave for the whole answer.** L2 (expected L2; match: yes).

### [LP11](runs/LP11/): L2 (multistructural), by “output prediction”

- **Question.** What is the value of i when the second println runs? Explain how i gets that value.
- **Student's answer.** i is 5. The loop leaves when the test 5 < 5 fails, so i is 5 at that point, and nothing after the loop changes i. Both println lines print 5.
- **Words in the answer that decide.** “The loop leaves when the test 5 < 5 fails, so i is 5 at that point”
- **What these words are.** The answer gives the output and justifies it value by value. This is the way “output prediction”, which the graph places at L2.
- **Rule that gives the level.** **Rule (c).** The highest way shown is “output prediction”, and that way sits at L2, so the concept is **L2**.
- **Why not another level.** The student gives the output and justifies it from a value of the program (the failed test). An output with a value-by-value reason is output prediction, L2. The same output with no reason (LP20) is not levelled. (The line in the rules: a bare correct output is not levelled.)
- **Concept the level is given on.** `for_loop`.
- **What the run gave for the whole answer.** L2 (expected L2; match: yes).

### [LP12](runs/LP12/): L2 (multistructural), by “one step execution”

- **Question.** How many times does the body of the for loop run? Explain your reasoning.
- **Student's answer.** On one pass i goes up by 2: once by the i++ in the body and once by the i++ in the update. So after the first pass i is 3 instead of 2.
- **Words in the answer that decide.** “On one pass i goes up by 2: once by the i++ in the body and once by the i++ in the update”
- **What these words are.** The answer gives the change one execution makes. This is the way “one step execution”, which the graph places at L2.
- **Rule that gives the level.** **Rule (c).** The highest way shown is “one step execution”, and that way sits at L2, so the concept is **L2**.
- **Why not another level.** The student gives the change that one pass makes, correctly, and does not go on to the count the question asks for. The change of one execution is one-step execution, L2. (The line in the rules: one step of a longer fragment is L1.)
- **Concept the level is given on.** `for_loop`.
- **What the run gave for the whole answer.** L2 (expected L2; match: yes).

### [LP13](runs/LP13/): L2 (multistructural), by “line by line trace”

- **Question.** What is printed? Explain, pass by pass, what happens to i.
- **Student's answer.** i starts at 1. 1 < 5, the body makes i 2, the update makes it 3. 3 < 5, the body makes it 4, the update makes it 5. 5 < 5 is false, so it stops. Then it prints 5 and 4.
- **Words in the answer that decide.** “5 < 5 is false, so it stops. Then it prints 5 and 4”
- **What these words are.** The answer executes each statement in order with its values. This is the way “line by line trace”, which the graph places at L2.
- **Rule that gives the level.** **Rule (c).** The highest way shown is “line by line trace”, and that way sits at L2, so the concept is **L2**.
- **Why not another level.** Boundary case. The trace is correct and consistent to the end of the loop; only the last value (4) is a slip. One slip under one correct rule is L2 with an error. It is not L0, because no wrong rule is applied and the right rule is not dropped anywhere else. (The line in the rules: stating the purpose of the whole is L3.)
- **Concept the level is given on.** `for_loop`.
- **What the run gave for the whole answer.** L2 (expected L2; match: yes).

### [LP14](runs/LP14/): L3 (relational), by “relation to neighbour”

- **Question.** How many times does the body of the for loop run? Explain your reasoning.
- **Student's answer.** Twice. The body's i++ and the header's i++ change the same variable, so the condition sees i as 1, then 3, then 5 and fails on the third test. Because there are no braces the body is only i++; the indented println is after the loop.
- **Words in the answer that decide.** “The body's i++ and the header's i++ change the same variable, so the condition sees i as 1, then 3, then 5”
- **What these words are.** The answer explains how the concept works with another construct in the same code. This is the way “relation to neighbour”, which the graph places at L3.
- **Rule that gives the level.** **Rule (c).** The highest way shown is “relation to neighbour”, and that way sits at L3, so the concept is **L3**.
- **Why not another level.** The student explains how two constructs of the same code work together (the increment in the body and the one in the header, on one variable, as seen by the condition) and what the missing braces mean for the body. Relating one concept to its neighbour is L3. Two correct rules stated side by side would be L1, and running them in sequence L2. (The line in the rules: two separate correct rules are L1; running them in sequence is L2.)
- **Concept the level is given on.** `for_loop`, `increment_operators`.
- **What the run gave for the whole answer.** L3 (expected L3; match: yes).

### [LP15](runs/LP15/): L3 (relational), by “purpose of the whole”

- **Question.** Without tracing line by line, explain what this code does for any value of n.
- **Student's answer.** Whatever n is, i starts at 1 and goes up by 2 on every pass, so the loop stops at the first odd number that is n or more. The program prints that number twice. For n = 5 that is 5; for n = 6 it would be 7.
- **Words in the answer that decide.** “Whatever n is … the loop stops at the first odd number that is n or more”
- **What these words are.** The answer says what the code does for all inputs, deduced from the code. This is the way “purpose of the whole”, which the graph places at L3.
- **Rule that gives the level.** **Rule (c).** The highest way shown is “purpose of the whole”, and that way sits at L3, so the concept is **L3**.
- **Why not another level.** The student says what the code does for every n, deduced from the code (i goes up by 2 from 1), and checks it on two values. A purpose for all inputs is L3. Had the purpose been guessed from the traced case n = 5 only, it would be L2. (The line in the rules: a purpose guessed from traced cases is L2.)
- **Concept the level is given on.** `for_loop`.
- **What the run gave for the whole answer.** L3 (expected L3; match: yes).

### [LP16](runs/LP16/): L3 (relational), by “predict a change” that the question gives

- **Question.** What would be printed if braces { } were put around the two indented lines? Explain without tracing the new code line by line.
- **Student's answer.** Then the println is in the body and runs on every pass, after the i++ and before the update. The passes do not change (the test still sees 1 and then 3), so it prints 2 and 4 inside the loop, and the last println still prints 5.
- **Words in the answer that decide.** “Then the println is in the body and runs on every pass … The passes do not change”
- **What these words are.** The answer predicts what a change keeps or breaks, without re-tracing. This is the way “predict a change”. The graph files it at L4; shown on a concept it counts as a way at L3.
- **Rule that gives the level.** **Rule (c).** The highest way shown is “predict a change”, counted at L3, so the concept is **L3**. The L4 check then finds no clause that goes beyond the question, so the answer stays **L3**.
- **Why not another level.** The student predicts what the braces change (the println is repeated) and what they keep (the passes), without tracing the new code. But the braces are the question's own change: the answer does what the question asks and adds nothing to it. That is L3. Had the answer added a change or a rule nobody asked about, it would be L4. Re-tracing the changed program step by step would be L2. (The lines in the rules: predicting the change the question gives is L3; re-tracing the changed code is L2.)
- **Concept the level is given on.** `loop_body`.
- **What the run gave for the whole answer.** L3 (expected L3; match: yes).

### [LP17](runs/LP17/): L4 (extended abstract), by “diagnose an error” and a rule beyond the question

- **Question.** Will this compile? What happens when you run it? Explain your reasoning.
- **Student's answer.** It does not compile. Line 1 and line 4 are missing the ; at the end, so javac reports ';' expected. After those are fixed, system.out still fails because Java is case-sensitive: there is no package called system, it must be System. Even then the indentation is misleading: without braces only i++ is in the loop, a silent logic error whenever a braceless loop is followed by indented lines.
- **Words in the answer that decide.** “javac reports ';' expected … Java is case-sensitive … a silent logic error whenever a braceless loop is followed by indented lines”
- **What these words are.** The answer names the rule broken and the kind of error: the way “diagnose an error”, which counts at L3 on a concept. Its last clause then states a rule for every braceless loop, which the question did not ask for.
- **Rule that gives the level.** **Rule (c)** gives each concept **L3**. The overall level is L3, so the L4 check is made: the clause “a silent logic error whenever a braceless loop is followed by indented lines” is a generalization that is in neither the question nor the code, and the model confirms it as beyond. The answer is **L4**.
- **Why not another level.** Finding the missing `;` and the lowercase `system` is diagnosing the errors the question points to: L3. The answer goes further and says when the same silent error arises in any program. That is beyond the question: L4. Without that last clause the answer would be L3. (The line in the rules: diagnosing the error the question points to is L3.)
- **Concept the level is given on.** `for_loop`, `statement`, `identifier`.
- **What the run gave for the whole answer.** L4 (expected L4; match: yes).

### [LP18](runs/LP18/): L0 (prestructural), by “misconception”

- **Question.** Will this compile? What happens when you run it? Explain your reasoning.
- **Student's answer.** Yes, it compiles and prints 5 twice. The missing ; do not matter because each statement is on its own line, and system.out is the same as System.out.
- **Words in the answer that decide.** “The missing ; do not matter … system.out is the same as System.out”
- **What these words are.** The answer applies a documented wrong rule that the language disproves. This is the way “misconception”, which the graph places at L0.
- **Rule that gives the level.** **Rule (a).** A wrong rule is held on the concept, so the concept is **L0**, whatever else the answer shows.
- **Why not another level.** The question is the L4 question of LP17, but the answer states two wrong rules: a statement needs no terminator, and names are not case-sensitive. Java disproves both (the program does not compile). Wrong rules held: L0, whatever the question was built for. (The line in the rules: a single slip in an otherwise rule-correct trace is L2 with an error.)
- **Concept the level is given on.** `identifier`, `statement`; wrong rule: IdentifierCaseInsensitive, StatementNeedsNoTerminator.
- **What the run gave for the whole answer.** L0 (expected L0; match: yes).

### [LP19](runs/LP19/): L4 (extended abstract), by “transfer to a new program” and a remark beyond the question

- **Question.** Write a loop that prints every odd number smaller than n, and explain how it relates to this loop.
- **Student's answer.** for (int i = 1; i < n; i += 2) System.out.println(i); This does on purpose what the given loop does by accident: the given loop also steps i by 2, because i++ is in both the body and the header. If I wanted more than one statement repeated I would add braces.
- **Words in the answer that decide.** “for (int i = 1; i < n; i += 2) … This does on purpose what the given loop does by accident … If I wanted more than one statement repeated I would add braces”
- **What these words are.** The answer writes the loop that the question asks for and relates it to the given one: the way “transfer to a new program”, which counts at L3 on a concept. Its last sentence adds a case nobody asked about.
- **Rule that gives the level.** **Rule (c)** gives the concepts **L3**. The overall level is L3, so the L4 check is made: “If I wanted more than one statement repeated I would add braces” names a construct that is in neither the code nor the question, and the model confirms it as beyond. The answer is **L4**.
- **Why not another level.** Writing the new loop and relating it to the given one is solving the problem the question gives: L3. The remark about braces for a longer body goes beyond it: L4. Without that sentence the answer would be L3. (The line in the rules: solving the new problem the question gives is L3.)
- **Concept the level is given on.** `for_loop`.
- **What the run gave for the whole answer.** L4 (expected L4; match: yes).

### [LP20](runs/LP20/): not levelled

- **Question.** What is printed? Explain, pass by pass, what happens to i.
- **Student's answer.** 5 5
- **Words in the answer that decide.** “5 5”
- **What these words are.** An output with no reason. No way of any level is shown.
- **Rule that gives the level.** **Rule (d).** No way is shown and no mistake is held, so there is **no level**.
- **Why not another level.** Boundary case. The output is correct, but there is no reason at all, so nothing can be read from it: it may be a guess, and it may hide a wrong rule that happens to give the same output. A bare correct output is not levelled. (The line in the rules: an output with a reason, value by value, would be L2 (output prediction).)
- **Concept the level is given on.** none.
- **What the run gave for the whole answer.** no level (expected no level; match: yes).

# Part 2. How the overall level is calculated

One answer touches several concepts, and Part 1 gives each of them its own level. The overall level of the answer is
then worked out in five steps.

| Step | What is done | Source |
|---|---|---|
| 1. Take the components | The concepts the answer shows something about, each with its level from Part 1. Generic concepts (such as `statement`) are left out, unless a real mistake is held on them. | Jin et al. 2019, *IJSE*, p. 1325: “some researchers identify multiple progress variables of an LP, with each progress variable elaborating the development in one dimension of the LP”. Jin, Lima & Wang 2025, p. 5: multi-part answers “were combined into a single response to allow for a comprehensive analysis of student reasoning”. |
| 2. Is a real mistake held? | If the student holds a wrong rule or breaks a rule (the run names a root cause), the overall level is **L0**, however well the other components are done. | **This project's own step; no paper states it.** It applies rule (a) of Part 1 (Lister et al. 2006, p. 2) to the whole answer. |
| 3. If no mistake, count | Count the components at each level. The level with the **largest share** is the overall level; on a tie, the lower level. No component, no level. | Jin et al. 2019, pp. 1338–1339, Table 4: level shares per student, for example Student 210: L2 .68, L3 .32; Student 220: L1 .50, L2 .50, described as “rely on Level 1 and Level 2 reasoning”. The tie rule is an adaptation: one number is needed, so the lower is taken. |
| 4. Check coherence | Highest component level minus lowest. At most 1: **coherent**. 2 or more: **LOW coherence**, the one number hides real differences. | Jin et al. 2019, p. 1338: “each student produced responses at adjacent levels, suggesting that those students’ ideas are coherent to a certain degree”; p. 1337: “If the result shows evidence of ‘knowledge-in-pieces’ … we cannot make any inferences about the students’ levels”. |
| 5. The L4 check | Only when steps 2 and 3 give L3: does a correct sentence add something that is in neither the question nor the code? If yes, the overall level is **L4**. | **This project's own step.** Lister et al. 2006: an extended abstract response “goes beyond the immediate problem to be solved”; Vrachnos & Jimoyiannis 2017: “beyond the task requirements”. |

Jin et al. apply shares across many items and students with a partial credit model (Jin et al. 2017, *JRST*,
pp. 862–863); here the same idea is applied across the components of one answer with simple shares.

## Two worked examples

**LP15, no mistake held.**
1. Components: `for_loop` L3, `increment_operators` L3, `loop_body` L2, `loop_control` L3, `loop_variable` L3. Five components.
2. No wrong rule is held.
3. Count: 1 of 5 at L2 (1 ÷ 5 = 0.20), 4 of 5 at L3 (4 ÷ 5 = 0.80). The largest share is at L3.
4. Highest L3, lowest L2: 3 − 2 = 1, coherent.

Overall level: **L3**.

**LP04, a mistake held.**
1. Components: `comparison_operators` L2, `control_flow` L2, `for_loop` L2, `increment_operators` L0, `loop_body` L0, `loop_control` L2, `loop_variable` L0. Seven components.
2. The student holds the wrong rule BodyChangeIgnoredByCondition at `loop_variable`. So the overall level is L0.
3. Count, for information: 3 of 7 at L0 (0.43), 4 of 7 at L2 (0.57). The largest share would be L2, but step 2 decides.
4. Highest L2, lowest L0: 2 − 0 = 2, LOW coherence: the student traces most parts correctly and holds one wrong rule.

Overall level: **L0**.

**LP19, the L4 check.**
1. Components: `increment_operators` L3, `loop_body` L2, `loop_control` L3, `loop_variable` L3. 4 components.
2. No wrong rule is held.
3. Count: 1 of 4 at L2, 3 of 4 at L3. The largest share is at L3.
4. Highest L3, lowest L2: coherent.
5. The level so far is L3, so the check is made on the 15 L4 ways of these components. For `loop_body`, “transfer to a new program”, the model answers beyond (confidence 0.70; new thing: general rule to brace any multi-statement body), resting on clauses c1, c3, c6. Clause c6 is “If I wanted more than one statement repeated I would add braces”: the rules find something new there (code construct { }), so the label counts.

Overall level: **L4**.

## The calculation for all 20 runs

| Scenario | Components and their levels | Count at each level | Real mistake held? | Level of steps 2 and 3 | L4 check | Overall level | Decided by | Coherence | Expected | Match |
|---|---|---|---|---|---|---|---|---|---|---|
| [LP01](runs/LP01/) | for_loop L0, increment_operators L0, loop_body L0, loop_control L0, loop_variable L0 | 5 of 5 at L0 | yes: loop_variable / BodyChangeIgnoredByCondition | L0 | not made | **L0** | held mistake | coherent | L0 | yes |
| [LP02](runs/LP02/) | control_flow L2, for_loop L2, increment_operators L2, loop_body L0, loop_control L2, loop_variable L2, println L2, statement L0 | 2 of 8 at L0, 6 of 8 at L2 | yes: statement / WhitespaceIsSignificant | L0 | not made | **L0** | held mistake | LOW coherence | L0 | yes |
| [LP03](runs/LP03/) | for_loop L2, increment_operators L0, loop_body L0, loop_control L0, loop_variable L0 | 4 of 5 at L0, 1 of 5 at L2 | yes: loop_variable / BodyChangeIgnoredByCondition | L0 | not made | **L0** | held mistake | LOW coherence | L0 | yes |
| [LP04](runs/LP04/) | comparison_operators L2, control_flow L2, for_loop L2, increment_operators L0, loop_body L0, loop_control L2, loop_variable L0 | 3 of 7 at L0, 4 of 7 at L2 | yes: loop_variable / BodyChangeIgnoredByCondition | L0 | not made | **L0** | held mistake | LOW coherence | L0 | yes |
| [LP05](runs/LP05/) | for_loop L2, increment_operators L0, loop_control L0, loop_variable L2 | 2 of 4 at L0, 2 of 4 at L2 | yes: loop_control / WrongIterationCount | L0 | not made | **L0** | held mistake | LOW coherence | L0 | yes |
| [LP06](runs/LP06/) | for_loop L0, increment_operators L2, loop_body L0, loop_control L0, loop_variable L0 | 4 of 5 at L0, 1 of 5 at L2 | yes: for_loop / ForInitRepeats | L0 | not made | **L0** | held mistake | LOW coherence | L0 | yes |
| [LP07](runs/LP07/) | for_loop L2, increment_operators L2, loop_body L2, loop_control L0, loop_variable L2, println L2, statement L0 | 2 of 7 at L0, 5 of 7 at L2 | yes: statement / WhitespaceIsSignificant | L0 | not made | **L0** | held mistake | LOW coherence | L0 | yes |
| [LP08](runs/LP08/) | control_flow L1, for_loop L1, loop_body L1, loop_control L1, println L1 | 5 of 5 at L1 | no | L1 | not made | **L1** | largest share | coherent | L1 | yes |
| [LP09](runs/LP09/) | control_flow L3, for_loop L3, loop_body L3 | 3 of 3 at L3 | no | L3 | nothing beyond (15 L4 ways asked: 3 within, the rest not shown) | **L3** | largest share | coherent | L3 | yes |
| [LP10](runs/LP10/) | for_loop L3, increment_operators L2, loop_body L2, loop_control L2, loop_variable L2, println L3 | 4 of 6 at L2, 2 of 6 at L3 | no | L2 | not made | **L2** | largest share | coherent | L2 | yes |
| [LP11](runs/LP11/) | loop_body L1, loop_control L2, loop_variable L3, println L2 | 1 of 4 at L1, 2 of 4 at L2, 1 of 4 at L3 | no | L2 | not made | **L2** | largest share | LOW coherence | L2 | yes |
| [LP12](runs/LP12/) | for_loop L2, increment_operators L2, loop_body L2, loop_control L2, loop_variable L2 | 5 of 5 at L2 | no | L2 | not made | **L2** | largest share | coherent | L2 | yes |
| [LP13](runs/LP13/) | for_loop L2, increment_operators L2, loop_body L2, loop_control L3, loop_variable L2, println L2 | 5 of 6 at L2, 1 of 6 at L3 | no | L2 | not made | **L2** | largest share | coherent | L2 | yes |
| [LP14](runs/LP14/) | for_loop L3, increment_operators L3, loop_body L3, loop_control L3, loop_variable L2 | 1 of 5 at L2, 4 of 5 at L3 | no | L3 | nothing beyond (23 L4 ways asked: 5 within, the rest not shown) | **L3** | largest share | coherent | L3 | yes |
| [LP15](runs/LP15/) | for_loop L3, increment_operators L3, loop_body L2, loop_control L3, loop_variable L3 | 1 of 5 at L2, 4 of 5 at L3 | no | L3 | nothing beyond (23 L4 ways asked: 6 within, the rest not shown) | **L3** | largest share | coherent | L3 | yes |
| [LP16](runs/LP16/) | for_loop L3, increment_operators L2, loop_body L3, loop_control L3, loop_variable L3 | 1 of 5 at L2, 4 of 5 at L3 | no | L3 | nothing beyond (23 L4 ways asked: 1 within, the rest not shown) | **L3** | largest share | coherent | L3 | yes |
| [LP17](runs/LP17/) | compile_time_error L3, control_flow L3, for_loop L3, loop_body L3, println L3 | 5 of 5 at L3 | no | L3 | **beyond**: `for_loop` diagnose an error, c8 (general rule for every braceless loop followed by indented lines); `loop_body` diagnose an error, c8 (general rule for every braceless loop followed by indented lines) | **L4** | L4 check | coherent | L4 | yes |
| [LP18](runs/LP18/) | compile_time_error L0, control_flow L2, println L0, statement L0 | 3 of 4 at L0, 1 of 4 at L2 | yes: statement / StatementNeedsNoTerminator | L0 | not made | **L0** | held mistake | LOW coherence | L0 | yes |
| [LP19](runs/LP19/) | increment_operators L3, loop_body L2, loop_control L3, loop_variable L3 | 1 of 4 at L2, 3 of 4 at L3 | no | L3 | **beyond**: `loop_body` transfer to a new program, c1, c3, c6 (general rule to brace any multi-statement body) | **L4** | L4 check | coherent | L4 | yes |
| [LP20](runs/LP20/) | none | nothing to count | no | no level | not made | **no level** | no component | not applicable | no level | yes |

The overall level matches the expected one in 20 of 20 runs. Two expected levels were changed on 2026-12-16 to agree with the rules above: LP16 from L4 to L3 (the question itself gives the change) and LP09 from L1 to L3 (the answer links two rules to a conclusion); before these two changes the count was 18 of 20. The expected levels were set by design, not by
independent raters. The quotations and page numbers are those given in the LP test instructions; they were not
checked again against the papers here.

Each run's own README (`runs/LPnn/README.md`) works through these steps in full, with a picture of the concepts
coloured by level. How the rule was arrived at, what still does not match, the files and the limits are in
[NOTES.md](NOTES.md).
