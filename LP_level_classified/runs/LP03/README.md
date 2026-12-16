# LP03: the overall level and how it was arrived at

This page explains, with the numbers of this run, how one overall level was worked out for this answer. Every step of the run itself (what the graph offered, the model's replies, all labels, all figures) is in the notebook [`LP03.ipynb`](LP03.ipynb) and in `report.html`.

## The answer that was read

```java
int i, n = 5;
for (i = 1; i < n; i++)
    i++;
    System.out.println(i);
System.out.println(i);
```

**Question.** How many times does the body of the for loop run? Explain your reasoning.

**Student's answer.** The body runs 4 times, for i = 1, 2, 3 and 4. The header says i < 5 and i++, so it runs 4 times; the i++ inside the body does not change how many times the loop runs.

**What this scenario was written to test.** L0: misconception.

## Result

- **Overall level: L0** (prestructural)
- **Decided by:** a real mistake is held, so the answer is L0 (step 3 below)
- **Expected by design:** L0. **Match: yes**

## The five levels

| Level | Name | What an answer at this level does |
|---|---|---|
| L0 | prestructural | holds a rule that contradicts Java, or reads the code in an everyday sense |
| L1 | unistructural | names a part or states one rule without applying it |
| L2 | multistructural | applies the rules to the code step by step (a trace, a predicted output, one step) |
| L3 | relational | relates the parts to each other or gives the purpose of the whole; also predicts the change, diagnoses the error or writes the program that the question asks for |
| L4 | extended abstract | goes beyond the question and the code: a general rule, a case or a change that nobody asked about |

A level is never asked from the model directly. For each concept the model only says which *ways* of showing a level the student's words show (for example "output prediction", which sits at L2) and which wrong rules the student holds. The level is then read off by fixed rules.

## Step 1. Which concepts were taken

Stage 1 read the program and found 12 concepts in it. Not all of them count for the overall level. A concept is taken as a **component** when two things hold:

- it is not a *generic* concept (one that almost every Java program has, such as `statement`), unless a real mistake is held on it;
- the student's answer shows something about it, so that it has a level.

| Concept | Generic | Level | Taken as a component? |
|---|---|---|---|
| `assignment` | yes | none | no: generic, and the answer shows nothing about it |
| `boolean_expression` |  | none | no: the answer shows nothing about it, so it has no level |
| `comparison_operators` |  | none | no: the answer shows nothing about it, so it has no level |
| `control_flow` |  | none | no: the answer shows nothing about it, so it has no level |
| `expression` | yes | none | no: generic, and the answer shows nothing about it |
| `for_loop` |  | L2 | **yes** |
| `increment_operators` |  | L0 | **yes** |
| `loop_body` |  | L0 | **yes** |
| `loop_control` |  | L0 | **yes** |
| `loop_variable` |  | L0 | **yes** |
| `println` |  | none | no: the answer shows nothing about it, so it has no level |
| `statement` | yes | none | no: generic, and the answer shows nothing about it |

**Components of this answer: 5.** `for_loop`, `increment_operators`, `loop_body`, `loop_control`, `loop_variable`.

![The concepts of this run, coloured by level](figure07.png)

*The concepts of this program and the links between them, after the run. A coloured concept has a level (red L0, orange L1, yellow L2, light green L3, green L4; with the L4 check no single concept is above L3); a grey concept was found in the code but the answer shows nothing about it. A thick black outline marks the root cause, and a diamond is a wrong rule the student holds. The picture also colours generic concepts that have a level; the table above says which of them are counted.*

**Where this step comes from**

- Each concept is levelled on its own. Jin et al. 2019, IJSE, p. 1325: “some researchers identify multiple progress variables of an LP, with each progress variable elaborating the development in one dimension of the LP”. Here each component is one progress variable.
- The whole answer is one unit of evidence. Jin, Lima & Wang 2025, EM:IP, p. 5: multi-part answers “were combined into a single response to allow for a comprehensive analysis of student reasoning”.
- Which concepts count (non-generic concepts with a level, plus any concept where a real mistake is held) is the rule of the LP test instructions.

## Step 2. The level of each component

Each component gets its level by the first of these rules that fits:

- **(a)** a wrong rule (misconception) is held on the concept: **L0**, whatever else is shown;
- **(b)** only L0 ways are shown (everyday reading, inconsistent trace): **L0**;
- **(c)** otherwise the **highest** level at which a way is shown. One shown way is enough, because the levels build on each other.

A way above L2 is counted only when the model's confidence is above 0.60 and it does not rest only on the words of a held mistake.

Three ways are filed at L4 in the graph: "predict a change", "diagnose an error" and "transfer to a new program". When one of them is shown it counts here as a way at **L3**: an answer that predicts the change, finds the error or writes the program that the question asks for has met the task, and that is relational. So no component is above L3. Whether the answer as a whole is L4 is decided in step 6.

### `for_loop`: L2

- **Rule (c).** The highest way shown is **L2 "output prediction"**.
- Student's words: "The body runs 4 times, for i = 1, 2, 3 and 4; The header says i < 5 and i++; so it runs 4 times; the i++ inside the body does not change how many times the loop runs"
- All ways shown on this concept: L2 "output prediction" (confidence 0.60).
- The error WrongIterationCount is also noted on this concept. An error makes a concept L0 only at the root cause, so the level here stays L2.
- The student does this kind of thing, but what is said is wrong in Java, so it is not counted: L4 "diagnose an error".

### `increment_operators`: L0

- **Rule (a).** The student holds the wrong rule **IdiomOverridesCode** on this concept.
- Wrong rule: "An array loop processes the whole array from index 0 to length-1 and increments its index at the end of the body, whatever the code says."
- Right rule: "The loop visits exactly the indices that its initialisation, guard and update produce, in the order in which its statements are written."
- Student's words: "The body runs 4 times, for i = 1, 2, 3 and 4; so it runs 4 times; the i++ inside the body does not change how many times the loop runs"
- Ways also shown on this concept (they do not change the L0): L0 "everyday reading" (confidence 0.70).
- The student does this kind of thing, but what is said is wrong in Java, so it is not counted: L3 "relation to neighbour".

### `loop_body`: L0

- **Rule (a).** The student holds the wrong rule **StateChangeIgnoredAcrossPasses** on this concept.
- Wrong rule: "Values changed by one pass of a loop (other than the loop variable) do not affect later passes."
- Right rule: "Each pass starts from the state left by the previous pass, so a change in one pass carries into the next ones."
- Student's words: "The body runs 4 times, for i = 1, 2, 3 and 4; so it runs 4 times; the i++ inside the body does not change how many times the loop runs"
- Ways also shown on this concept (they do not change the L0): L0 "everyday reading" (confidence 0.55).

### `loop_control`: L0

- **Rule (a).** The student holds the wrong rule **IdiomOverridesCode** on this concept.
- Wrong rule: "An array loop processes the whole array from index 0 to length-1 and increments its index at the end of the body, whatever the code says."
- Right rule: "The loop visits exactly the indices that its initialisation, guard and update produce, in the order in which its statements are written."
- Student's words: "The body runs 4 times, for i = 1, 2, 3 and 4; The header says i < 5 and i++; so it runs 4 times; the i++ inside the body does not change how many times the loop runs"
- Ways also shown on this concept (they do not change the L0): L2 "output prediction" (confidence 0.75).
- The student does this kind of thing, but what is said is wrong in Java, so it is not counted: L4 "diagnose an error"; L3 "relation to neighbour".

### `loop_variable`: L0

- **Rule (a).** The student holds the wrong rule **BodyChangeIgnoredByCondition** on this concept.
- Wrong rule: "Changing the loop variable inside the body does not affect the loop condition; the loop still runs its planned number of times."
- Right rule: "The condition is tested with the current value of the variable, including changes made in the body."
- Student's words: "The body runs 4 times, for i = 1, 2, 3 and 4; so it runs 4 times; the i++ inside the body does not change how many times the loop runs"
- Ways also shown on this concept (they do not change the L0): L0 "inconsistent trace" (confidence 0.60).
- The student does this kind of thing, but what is said is wrong in Java, so it is not counted: L4 "predict a change".

**Where this step comes from**

- Levels are read from indicators (the ways), not from one overall impression. Jin, Lima & Wang 2025, EM:IP, p. 2: “Analytic rubrics specify indicators to be detected from students’ responses”; analytic scoring “often results in greater details and precision”. P. 5: “analytical rubrics that contain item-specific indicators for each LP level”.
- Rule (a). Lister et al. 2006, p. 2: a prestructural response manifests “a significant misconception of programming”. Also Teague & Lister 2014, p. 1, and ProgMiscon (Chiodini et al. 2021), p. 2.
- Rule (b). Pea 1986, p. 2; Teague & Lister 2014, p. 1 (“cannot trace code”).
- Rule (c). Lister et al. 2006, p. 2 (the SOLO levels build on each other); Jin, Lima & Wang 2025, p. 6 (an answer is scored at the level whose indicator it shows).
- No way shown, no level. Workbook boundary: “a bare correct output is not levelled”.
- The levels, their ways and their indicators are fixed before any student answer is read (Jin et al. 2019, p. 6). They are the SOLO levels for code (Lister et al. 2006) matched to the neo-Piagetian stages (Lister 2011; Teague & Lister 2014).
- The confidence limit of 0.60 for ways above L2 is this project's own rule; it has no source in the literature.

## Step 3. Is a real mistake held?

A real mistake is a wrong rule (misconception) or a broken rule (error) that the student's own words show, after the same mistake found at two concepts has been counted once. If there is one, the walk also names the concept where the mistake starts, the **root cause**: among the concepts with a mistake, the one furthest back along the prerequisite links.

| Mistake | Kind | At concept | Student's words |
|---|---|---|---|
| BodyChangeIgnoredByCondition | misconception | `loop_variable` | The body runs 4 times, for i = 1, 2, 3 and 4; so it runs 4 times; the i++ inside the body does not change how many times the loop runs |
| IdiomOverridesCode | misconception | `increment_operators` | The body runs 4 times, for i = 1, 2, 3 and 4; so it runs 4 times; the i++ inside the body does not change how many times the loop runs |
| StateChangeIgnoredAcrossPasses | misconception | `loop_body` | The body runs 4 times, for i = 1, 2, 3 and 4; so it runs 4 times; the i++ inside the body does not change how many times the loop runs |
| WrongIterationCount | error | `for_loop` | The body runs 4 times, for i = 1, 2, 3 and 4; so it runs 4 times; the i++ inside the body does not change how many times the loop runs |

- **BodyChangeIgnoredByCondition.** Wrong rule: "Changing the loop variable inside the body does not affect the loop condition; the loop still runs its planned number of times." Right rule: "The condition is tested with the current value of the variable, including changes made in the body."
- **IdiomOverridesCode.** Wrong rule: "An array loop processes the whole array from index 0 to length-1 and increments its index at the end of the body, whatever the code says." Right rule: "The loop visits exactly the indices that its initialisation, guard and update produce, in the order in which its statements are written."
- **StateChangeIgnoredAcrossPasses.** Wrong rule: "Values changed by one pass of a loop (other than the loop variable) do not affect later passes." Right rule: "Each pass starts from the state left by the previous pass, so a change in one pass carries into the next ones."
- **WrongIterationCount.** Wrong rule: "Updates the loop counter so that the loop runs the wrong number of times." Right rule: "The init, test and update together decide the number of passes; trace them to check the count."

**Yes.** Root cause: `loop_variable`, with BodyChangeIgnoredByCondition.

**Rule: an answer that is built on a wrong rule is L0, however well its other parts are done.** So the overall level is **L0**, and the count in step 4 is given for information only.

**Where this step comes from**

- **This step is this project's own; none of the papers states it.** It takes rule (a) of step 2, which the sources give for one concept (Lister et al. 2006, p. 2: “a significant misconception of programming”), and applies it to the whole answer.
- The papers by Jin et al. would go a different way here: when the parts of an answer sit at levels far apart, Jin et al. 2019, p. 1337, say “we cannot make any inferences about the students’ levels”. That is why the count of step 4 and the coherence check of step 5 are always shown beside the L0.

## Step 4. Count the components at each level

| Level | Components at this level | Number | Share |
|---|---|---|---|
| L0 | `increment_operators`, `loop_body`, `loop_control`, `loop_variable` | 4 | 4 ÷ 5 = 0.80 |
| L2 | `for_loop` | 1 | 1 ÷ 5 = 0.20 |

The largest share is at **L0** (4 of 5 components).

Because a real mistake is held (step 3), this count does not decide: the overall level stays **L0**.

**Where this step comes from**

- Shares and the largest share. Jin et al. 2019, IJSE, pp. 1338–1339, Table 4, reports level classification probabilities per student, for example Student 210: L2 .68, L3 .32 (the level with the largest share is the student's level), and Student 220: L1 .50, L2 .50, described as “rely on Level 1 and Level 2 reasoning”.
- The tie rule (the lower level) is an adaptation of the LP test instructions: Jin et al. report Student 220 at both levels; one number is needed here, so the lower is taken.
- Adapted from Jin et al.: they apply this across many items and students with a partial credit model (Jin et al. 2017, JRST, pp. 862–863: “we used the resulting person proficiencies from the item response model analysis”); here it is applied across the components of one answer with simple shares.

## Step 5. How far apart are the components?

The lowest component level is L0 and the highest is L2: 2 − 0 = 2.

The components are two or more levels apart, so the answer is marked **LOW coherence**: the one overall level hides real differences between the parts, and the table of step 2 should be read with it.

**Where this step comes from**

- Why the check is made. Jin et al. 2019, p. 1337: “Most students in our study provided responses at different levels for different assessment items”, so one level can hide real differences.
- Adjacent levels are coherent. Jin et al. 2019, p. 1338: “each student produced responses at adjacent levels, suggesting that those students’ ideas are coherent to a certain degree”.
- Far apart, no inference. Jin et al. 2019, p. 1337: “If the result shows evidence of ‘knowledge-in-pieces’ (e.g. probabilities of responses at different levels are about the same) … we cannot make any inferences about the students’ levels”.

## Step 6. The L4 check: does the answer go beyond the question?

L4 is not a level of one concept. It is decided once for the whole answer, and only when the level so far is L3: the levels build on each other, so an answer must first relate the parts before it can go beyond them. The answer is L4 when at least one correct sentence adds something that is in neither the question nor the code. Doing what the question asks is L3, even when the question itself gives a change, an error or a new problem.

**Not made.** A real mistake is held, so the level is L0 and the check is not made.

**Where this step comes from**

- **This step is this project's own.** It applies the definition of the highest SOLO level to the whole answer.
- Lister et al. 2006: an extended abstract response "goes beyond the immediate problem to be solved, and links the problem to a broader context".
- Vrachnos & Jimoyiannis 2017: L4 is "going beyond key programming principles or the problem assigned"; modifying given code is coded as relational (L3).
- These two quotations are those given in the task description for this step; they were not checked again against the papers here.

## Conclusion

5 components; a real mistake is held (BodyChangeIgnoredByCondition at `loop_variable`); so the overall level is **L0**. Shares: L0 0.80, L2 0.20; LOW coherence.

| | Overall level | Components | Held mistake | Root cause |
|---|---|---|---|---|
| This run | L0 | `for_loop` L2, `increment_operators` L0, `loop_body` L0, `loop_control` L0, `loop_variable` L0 | BodyChangeIgnoredByCondition, IdiomOverridesCode, StateChangeIgnoredAcrossPasses, WrongIterationCount | `loop_variable` |
| Expected by design | L0 | `loop_variable` L0 | BodyChangeIgnoredByCondition | `loop_variable` |

The expected result lists only the main concept the scenario was written for; the run levels every concept the answer touches, so it usually has more components.

## Sources

The quotations and page numbers on this page are those given in the LP test instructions for these scenarios; they were not checked again against the papers here.

- Jin et al. 2019, *IJSE* (pp. 1325, 1337 to 1339, Table 4): progress variables, levels differing across items, coherence, level shares.
- Jin, Lima & Wang 2025, *EM:IP* (pp. 2, 5, 6): analytic rubrics, indicators for each level, one response as the unit.
- Jin et al. 2017, *JRST* (pp. 862 to 863): the partial credit model, the full method for many students and items.
- Lister et al. 2006 (p. 2): the SOLO levels for code; Lister 2011 and Teague & Lister 2014 (p. 1): the neo-Piagetian stages.
- Pea 1986 (p. 2); ProgMiscon, Chiodini et al. 2021 (p. 2): misconceptions.
- Where the sources disagree: Jimoyiannis (2011) codes some misconception-driven answers at L1 to L2, not L0, and modifying given code as L3, not L4 (also Vrachnos & Jimoyiannis 2017).

The rule and how it was made are in the [folder README](../../README.md).
- Lister et al. 2006 and Vrachnos & Jimoyiannis 2017: what makes an answer extended abstract (step 6).
