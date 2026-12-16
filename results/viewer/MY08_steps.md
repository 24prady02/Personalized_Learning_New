# Think on the Graph: every output of the run MY08
## 0. Input
Program:
```java
int[] a = {3, 8, 1, 6};
int max = a[0];
for (int i = 1; i < a.length; i++) {
    if (a[i] > max) {
        max = a[i];
    }
}
System.out.println(max);
```
Question: What does this program print, and why?

Student's answer: It prints 8. max starts as the first element, 3. The loop then looks at every later element and, whenever one is bigger than max, max takes its value, so after 8 it never changes. The loop starts at i = 1 because a[0] is already in max, and i < a.length stops at the last index without going past the end. For any array, this code prints its largest element.
Settings: width 3, depth 3, prune llm, backend claude-cli, model claude-opus-5-5
## 1. Stage 1: the subgraph G from the code (no model)
Masked code (string and char literals and comments blanked; this is what the patterns see):
```
int[] a = {3, 8, 1, 6};
int max = a[0];
for (int i = 1; i < a.length; i++) {
    if (a[i] > max) {
        max = a[i];
    }
}
System.out.println(max);
```
Which code text tagged which concept (a generic concept fires on almost any Java line; it starts the walk only if the answer repeats its tag):
| concept | generic | channel | matched text | line |
|---|---|---|---|---|
| array_bounds | False | pattern | 'i < a.length' | 3 |
| array_declaration | False | pattern | 'int[] a' | 1 |
| array_initializer | False | pattern | '= {' | 1 |
| array_traversal | False | pattern | 'for (int i = 1; i < a.length' | 3 |
| array_traversal | False | pattern | 'for (int i = 1; i < a.length; i++) {\n    if (a[i]' | 3 |
| assignment | True | pattern | '=' | 1 |
| boolean_expression | False | pattern | 'if (' | 4 |
| boolean_expression | False | pattern | 'for (int i = 1; i < a.length;' | 3 |
| comparison_operators | False | pattern | 'for (int i = 1; i <' | 3 |
| control_flow | False | pattern | 'for (' | 3 |
| data_structure | False | pattern | 'int[]' | 1 |
| data_type | True | pattern | 'int' | 1 |
| expression | True | pattern | 'i <' | 3 |
| expression | True | pattern | '= {3, 8, 1, 6};' | 1 |
| for_loop | False | pattern | 'for (' | 3 |
| if_statement | False | pattern | 'if (' | 4 |
| increment_operators | False | pattern | '++' | 3 |
| indexing | False | pattern | 'a[0]' | 2 |
| length_field | False | pattern | '.length' | 3 |
| loop_body | False | pattern | 'for (' | 3 |
| loop_control | False | signal | 'for (int i = 1; i < a.length; i++)' | 3 |
| loop_scope | False | pattern | 'for (int i' | 3 |
| loop_variable | False | pattern | 'for (int i =' | 3 |
| println | False | pattern | 'System.out.println(' | 8 |
| running_extreme | False | pattern | 'if (a[i] > max)' | 4 |
| running_extreme | False | pattern | 'max = a[0];' | 2 |
| statement | True | pattern | ';' | 1 |

G: 23 concept nodes (4 generic), 23 concept edges, 169 misconception / error edges, 118 misconception / error nodes, 115 level nodes, 188 level-misconception links, 1 connected piece(s).

Concept edges of G (the links the walk can read; `pre:` = prerequisite A -> B, `par:` = parallel):
| edge | type | rule (logic) |
|---|---|---|
| par:assignment~comparison_operators | parallel | x = y stores the value of y in x (a statement with a side effect); x == y only tests whether the two values are equal and gives a boolean. Writing = where == is meant is a compile error with int operands and a silent bug with boolean operands. |
| pre:array_declaration->array_initializer | prerequisite | int[] a = {1, 2, 3}; declares the array variable and creates and fills the array in one statement. |
| pre:array_initializer->indexing | prerequisite | The values listed in braces are stored at indices 0, 1, 2, ... in order, and a[i] reads the value at index i. |
| pre:array_initializer->length_field | prerequisite | An array made from a literal has as many elements as values listed, and a.length gives that number. |
| pre:array_traversal->running_extreme | prerequisite | The running maximum is found by traversing the array once, keeping the largest value seen so far (starting from Double.NEGATIVE_INFINITY). |
| pre:assignment->increment_operators | prerequisite | i++ is shorthand for the assignment i = i + 1. |
| pre:boolean_expression->if_statement | prerequisite | An if runs its block only when its boolean expression evaluates to true. |
| pre:comparison_operators->boolean_expression | prerequisite | A comparison such as x < y produces a boolean result; comparisons together with boolean logic provide the basis for decision-making. |
| pre:control_flow->if_statement | prerequisite | An if changes the default top-to-bottom flow by running a block only when its condition is true. |
| pre:data_structure->array_declaration | prerequisite | An array is a data structure: one name for a sequence of values of the same type, organised by index. |
| pre:data_type->data_structure | prerequisite | A data structure organizes many values of a data type; the array holds a sequence of values of one type. |
| pre:expression->comparison_operators | prerequisite | Comparison operators build expressions whose value is a boolean, so one must already know what an expression is to understand a < b. |
| pre:for_loop->array_traversal | prerequisite | for (int i = 0; i < a.length; i++) gives i every valid index exactly once, in increasing order. |
| pre:for_loop->loop_body | prerequisite | The statements in braces after the for header are the loop body; they run once on every pass, between the test and the increment, exactly as in a while loop. |
| pre:for_loop->loop_scope | prerequisite | A variable declared in the for header exists only from its declaration to the end of the for statement's block. |
| pre:indexing->array_bounds | prerequisite | Valid indexes run from 0 to a.length - 1; any other index throws an exception when it is used. |
| pre:indexing->array_traversal | prerequisite | A traversal uses the loop variable i as the index, so a[i] reaches a different element on each pass. |
| pre:length_field->array_traversal | prerequisite | A traversal loop runs its index from 0 while it is below a.length, so it visits every element once. |
| pre:loop_control->for_loop | prerequisite | The for header is exactly the three control slots, and the body runs after the test and before the update on each pass. |
| pre:loop_control->increment_operators | prerequisite | The loop update i = i + 1 comes first; ++ (and +=) are then introduced as shorthand for that update. |
| pre:loop_variable->loop_control | prerequisite | The init, condition and update all act on the loop variable: the init sets it, the condition tests it, the update changes it. |
| pre:statement->control_flow | prerequisite | Control flow is the order in which statements run. |
| pre:statement->println | prerequisite | System.out.println(s); is itself a statement, so its line of output appears at its own place in the sequence. |

Misconception / error edges per concept (count), and level ways per concept (count):
| concept | misconception / error edges | level ways (L1-L4 + L0 non-misconception) |
|---|---|---|
| array_bounds | 2 | 14 |
| array_declaration | 4 | 13 |
| array_initializer | 2 | 14 |
| array_traversal | 6 | 22 |
| assignment | 15 | 24 |
| boolean_expression | 8 | 19 |
| comparison_operators | 8 | 20 |
| control_flow | 11 | 15 |
| data_structure | 0 | 11 |
| data_type | 2 | 14 |
| expression | 8 | 19 |
| for_loop | 20 | 24 |
| if_statement | 21 | 19 |
| increment_operators | 5 | 16 |
| indexing | 8 | 21 |
| length_field | 2 | 15 |
| loop_body | 12 | 14 |
| loop_control | 11 | 19 |
| loop_scope | 5 | 14 |
| loop_variable | 7 | 13 |
| println | 6 | 17 |
| running_extreme | 1 | 14 |
| statement | 5 | 19 |

Figure 1: C:\Users\magnu\OneDrive\Desktop\ES_VIterbi_Personalized_Learning\results\viewer\MY08_figure01.png

Figure 2: C:\Users\magnu\OneDrive\Desktop\ES_VIterbi_Personalized_Learning\results\viewer\MY08_figure02.png

## 2. Clauses and start concepts (no model)
The answer split into clauses (at sentence ends, ';', and before 'because' / 'so'; quotes removed):
| clause | text |
|---|---|
| c1 | It prints 8 |
| c2 | max starts as the first element, 3 |
| c3 | The loop then looks at every later element and, whenever one is bigger than max, max takes its value |
| c4 | so after 8 it never changes |
| c5 | The loop starts at i = 1 |
| c6 | because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| c7 | For any array, this code prints its largest element |

start: generic concepts whose tagging text occurs in the answer: assignment, expression

start: BM25 of the answer against each tagged concept: array_traversal 46.61 (hits 2), loop_control 38.11 (hits 1), indexing 37.79 (hits 1), for_loop 36.11 (hits 1), array_declaration 33.42 (hits 1), loop_body 32.77 (hits 1), control_flow 31.77 (hits 1), if_statement 28.17 (hits 1), loop_variable 26.10 (hits 1), length_field 25.69 (hits 1), increment_operators 24.19 (hits 1), array_initializer 22.58 (hits 1), assignment 22.57 (hits 1), array_bounds 22.56 (hits 1), loop_scope 20.39 (hits 1), println 17.42 (hits 1), boolean_expression 16.83 (hits 2), expression 15.15 (hits 2), comparison_operators 13.67 (hits 1), running_extreme 12.94 (hits 2), data_structure 5.62 (hits 1)

start: chosen array_traversal, loop_control, indexing

start concepts (3): array_traversal, loop_control, indexing

Start concepts: array_traversal, loop_control, indexing

Figure 3: C:\Users\magnu\OneDrive\Desktop\ES_VIterbi_Personalized_Learning\results\viewer\MY08_figure03.png

## 3. The walk, depth by depth
At each depth, for each current concept: the edges offered (a concept entering as a start concept offers its misconception / error edges and its level ways, as two families; otherwise it offers its concept edges), the prune prompt and the model's reply, then the label prompt(s) and the model's reply, parsed into label / clauses / confidence. Score = prune score x confidence.

### Depth 1: current concepts 'array_traversal', 'loop_control', 'indexing'

#### array_traversal, misconceptions: 6 edges offered
Edges offered:
| edge |
|---|
| err:array_traversal->EarlyReturnInLoop \| wrong rule: Leaves a traversal loop with return before every element has been processed. \| right rule: A result that depends on all elements is known only after the loop ends. |
| mis:array_traversal->ArrayUseScansAllCells \| wrong rule: Using an array means every cell must be scanned. \| right rule: Arrays allow random access: a[i] reaches one element directly, and a loop visits only the elements the task needs. |
| mis:array_traversal->ElementBoundToOldIndex \| wrong rule: After i changes, X[i] still refers to the element at the old value of i. \| right rule: a[i] is evaluated with the current value of i each time it is used. |
| mis:array_traversal->IdiomOverridesCode \| wrong rule: An array loop processes the whole array from index 0 to length-1 and increments its index at the end of the body, whatever the code says. \| right rule: The loop visits exactly the indices that its initialisation, guard and update produce, in the order in which its statements are written. |
| mis:array_traversal->OffByOneBound \| wrong rule: < vs <= and 0..n vs 0..n-1 are interchangeable \| right rule: for (i = 0; i < n; i++) runs n times with i going up to n - 1; with <= it runs n + 1 times and reaches i = n. |
| mis:array_traversal->WholeArrayArithmetic \| wrong rule: a = a + b adds the arrays element by element. \| right rule: Java has no arithmetic on whole arrays; write a loop that adds a[i] + b[i] for each i. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
mis:array_traversal->IdiomOverridesCode (0.40), mis:array_traversal->OffByOneBound (0.35), err:array_traversal->EarlyReturnInLoop (0.25)
```
Kept by pruning: mis:array_traversal->IdiomOverridesCode (0.40), mis:array_traversal->OffByOneBound (0.35), err:array_traversal->EarlyReturnInLoop (0.25)

Label prompt for the misconception / error edges (judged together). The model saw the program, the question, the numbered clauses, and these edges with their wrong rule and right rule:
| edge |
|---|
| mis:array_traversal->IdiomOverridesCode \| wrong rule: An array loop processes the whole array from index 0 to length-1 and increments its index at the end of the body, whatever the code says. \| right rule: The loop visits exactly the indices that its initialisation, guard and update produce, in the order in which its statements are written. |
| mis:array_traversal->OffByOneBound \| wrong rule: < vs <= and 0..n vs 0..n-1 are interchangeable \| right rule: for (i = 0; i < n; i++) runs n times with i going up to n - 1; with <= it runs n + 1 times and reaches i = n. |
| err:array_traversal->EarlyReturnInLoop \| wrong rule: Leaves a traversal loop with return before every element has been processed. \| right rule: A result that depends on all elements is known only after the loop ends. |
Model's reply:
```
mis:array_traversal->IdiomOverridesCode | correct | clauses: 5, 6 | confidence: 0.9
mis:array_traversal->OffByOneBound | correct | clauses: 6 | confidence: 0.9
err:array_traversal->EarlyReturnInLoop | correct | clauses: 3, 7 | confidence: 0.6
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| mis:array_traversal->IdiomOverridesCode | correct | 0.4 | 0.9 | 0.36 | c5, c6 | The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| mis:array_traversal->OffByOneBound | correct | 0.35 | 0.9 | 0.32 | c6 | because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| err:array_traversal->EarlyReturnInLoop | correct | 0.25 | 0.6 | 0.15 | c3, c7 | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; For any array, this code prints its largest element |

#### array_traversal, level ways: 22 edges offered
Edges offered:
| edge |
|---|
| lvl:array_traversal@L0#0 \| level L0 way everyday_reading: Folk meaning: 'go through the list' in English means look at every item once, first to last, so an array loop is assumed to process the whole array whatever its code says. Java rule: the loop visits exactly the indices its initialization, guard and update generate, in that order. |
| lvl:array_traversal@L0#4 \| level L0 way inconsistent_trace: Points to LT: initialize i, test, run the body with the current i, update, test again. Inconsistent application: on some passes the update is applied before the body, or a[i] is traced with the previous i. (here mixing in: "a = a + b adds the arrays element by element") |
| lvl:array_traversal@L1#0 \| level L1 way names_the_element: Identity: a traversal is a loop that steps an index through the array and performs the same operation on each element it visits. |
| lvl:array_traversal@L1#1 \| level L1 way states_the_rule: Declarative: the canonical traversal is 'for (int i = 0; i < a.length; i++) { ... a[i] ... }', which gives i every valid index exactly once, in increasing order; the for loop is equivalent to initialize; while (test) { body; increment; }. |
| lvl:array_traversal@L2#0 \| level L2 way line_by_line_trace: Sequencing: i = 0; test i < a.length; body using a[i]; i++; test; ... When i == a.length the test fails and the body is not executed, so a[a.length] is never touched. |
| lvl:array_traversal@L2#1 \| level L2 way output_prediction: Result: the body runs a.length times, and the result depends on the body. Squaring each element of {1, 2, 3, 4, 5} leaves {1, 4, 9, 16, 25}; summing leaves the total in the accumulator. |
| lvl:array_traversal@L2#2 \| level L2 way one_step_execution: State transition: one pass applies the body to element i (reading or writing a[i] and possibly updating an accumulator), then i increases by 1; no other element is touched unless the body indexes it. |
| lvl:array_traversal@L3#0 \| level L3 way relation_to_neighbour: The loop variable is used as the index, so a[i] reaches a different element on each pass. |
| lvl:array_traversal@L3#1 \| level L3 way relation_to_neighbour: for (int x : a) is a traversal that hands the body each value a[i] and hides the index i. |
| lvl:array_traversal@L3#2 \| level L3 way relation_to_neighbour: for (int i = 0; i < a.length; i++) gives i every valid index exactly once, in increasing order; the bound must be < a.length, not <=. |
| lvl:array_traversal@L3#3 \| level L3 way relation_to_neighbour: The sieve traverses isPrime[] once to set every flag to true and again at the end to count the flags still true. |
| lvl:array_traversal@L3#4 \| level L3 way relation_to_neighbour: Reversal traverses only the first half (i < N/2), exchanging each a[i] with its mirror a[N-1-i]. |
| lvl:array_traversal@L3#5 \| level L3 way relation_to_neighbour: Sample points are computed into x[] and y[] by one traversal and drawn by another. |
| lvl:array_traversal@L3#6 \| level L3 way relation_to_neighbour: The running maximum is found in one traversal that keeps the largest value seen so far, starting from Double.NEGATIVE_INFINITY. |
| lvl:array_traversal@L3#7 \| level L3 way relation_to_neighbour: The elements are copied one at a time by a loop over every index. |
| lvl:array_traversal@L3#8 \| level L3 way purpose_of_the_whole: Plan/role: the index is a stepper, and the loop carries out a Soloway-style plan (accumulate/sum with a gatherer, count, search, find the extreme, copy) once for each element. |
| lvl:array_traversal@L4#0 \| level L4 way predict_a_change: Conservation: running the index downward (a.length-1 to 0) visits the same set of elements in reverse order, harmless for a sum but not for a shift. Starting at 1 or stopping at a.length-1 drops an element. Invariant: before pass i, elements 0..i-1 have been processed. |
| lvl:array_traversal@L4#1 \| level L4 way diagnose_an_error: rule broken: A result that depends on all elements is known only after the loop ends. Kind: silent logic error. Trigger class: a return (or break) placed inside the loop body fires on the first element, e.g. returning false/-1 in the else branch of a search, or returning the sum inside the loop |
| lvl:array_traversal@L4#2 \| level L4 way transfer_to_a_new_program: Applicability: use an index traversal when every element (or a contiguous range) must be processed and the index matters (writing a[i], comparing neighbours, reporting positions). Use enhanced for when only the values matter, and stop early when one element settles the answer (search). |
| lvl:array_traversal@L4#3 \| level L4 way diagnose_an_error: rule broken: The guard must be i < a.length. Kind: run-time exception. Trigger class: i <= a.length (or a body that reads a[i+1]) makes the last pass index a.length (ArrayIndexOutOfBoundsException) |
| lvl:array_traversal@L4#4 \| level L4 way diagnose_an_error: rule broken: The traversal must cover every element it is meant to process. Kind: silent logic error. Trigger class: the loop starts at 1 or stops at a.length-1, so an end element is skipped |
| lvl:array_traversal@L4#5 \| level L4 way diagnose_an_error: rule broken: Arithmetic operators do not apply to whole arrays. Kind: compile-time. Trigger class: a + b or a * 2 written for arrays (bad operand types for binary operator) |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{lvl:array_traversal@L3#6 (Score: 0.4)}
{lvl:array_traversal@L3#8 (Score: 0.3)}
{lvl:array_traversal@L3#2 (Score: 0.3)}
```
Kept by pruning: lvl:array_traversal@L3#6 (0.40), lvl:array_traversal@L3#8 (0.30), lvl:array_traversal@L3#2 (0.30)

Label prompt for level way lvl:array_traversal@L3#6 (the model saw the concept, the way's name 'relation to neighbour', its text, where the way stops and whether the words must be correct; no level):
> The running maximum is found in one traversal that keeps the largest value seen so far, starting from Double.NEGATIVE_INFINITY.
>
> Where this way stops: Two correct but separate rules are L1. Executing the two in sequence is L2. A relational answer may be correct or a relational error.

Model's reply:
```
Label: shown
Clauses: 2, 3, 4, 6
Confidence: 0.72
```

Label prompt for level way lvl:array_traversal@L3#8 (the model saw the concept, the way's name 'purpose of the whole', its text, where the way stops and whether the words must be correct; no level):
> Plan/role: the index is a stepper, and the loop carries out a Soloway-style plan (accumulate/sum with a gatherer, count, search, find the extreme, copy) once for each element.
>
> Where this way stops: Narrating the lines is L2. A purpose induced from a few traced cases is L2. A wrong purpose is still L3, but with an error.

Model's reply:
```
Label: shown
Clauses: 2, 3, 7
Confidence: 0.85
```

Label prompt for level way lvl:array_traversal@L3#2 (the model saw the concept, the way's name 'relation to neighbour', its text, where the way stops and whether the words must be correct; no level):
> for (int i = 0; i < a.length; i++) gives i every valid index exactly once, in increasing order; the bound must be < a.length, not <=.
>
> Where this way stops: Two correct but separate rules are L1. Executing the two in sequence is L2. A relational answer may be correct or a relational error.

Model's reply:
```
Label: shown
Clauses: 2, 5, 6
Confidence: 0.8
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| lvl:array_traversal@L3#6 | shown | 0.4 | 0.72 | 0.29 | c2, c3, c4, c6 | max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| lvl:array_traversal@L3#8 | shown | 0.3 | 0.85 | 0.26 | c2, c3, c7 | max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; For any array, this code prints its largest element |
| lvl:array_traversal@L3#2 | shown | 0.3 | 0.8 | 0.24 | c2, c5, c6 | max starts as the first element, 3; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |

#### loop_control, misconceptions: 11 edges offered
Edges offered:
| edge |
|---|
| err:loop_control->WrongIterationCount \| wrong rule: Updates the loop counter so that the loop runs the wrong number of times. \| right rule: The init, test and update together decide the number of passes; trace them to check the count. |
| mis:loop_control->DoubleLoopIndexCount \| wrong rule: for (double x = 0.0; x <= 1.0; x += 0.1) runs exactly 11 times. \| right rule: Using a double as a for-loop index is legal but bad practice: the number of iterations depends on an equality test between double values, which may not give the result you expect. |
| mis:loop_control->ForLoopPartSkipped \| wrong rule: A pass of a loop may leave out one of its parts (the condition test, the body, the update, or the initialization). \| right rule: Each pass of a for loop runs test, then body, then update, every time; the initialization runs once, at the start. |
| mis:loop_control->ForUpdateBeforeBody \| wrong rule: The update part of a for header (e.g. i = i - 4) runs before the body on each pass, so the first pass already sees the updated value. \| right rule: The update runs after the body, before the next condition test; the first pass uses the initial value. |
| mis:loop_control->IdiomOverridesCode \| wrong rule: An array loop processes the whole array from index 0 to length-1 and increments its index at the end of the body, whatever the code says. \| right rule: The loop visits exactly the indices that its initialisation, guard and update produce, in the order in which its statements are written. |
| mis:loop_control->InfiniteLoopUnnoticed \| wrong rule: A while loop always stops on its own, even if nothing in its body can make the condition false. \| right rule: A while loop stops only when its condition is false at a check, so if no pass changes the variables in the condition, it never stops. |
| mis:loop_control->LoopHeaderIsEquations \| wrong rule: The initialization, condition and update of a for header are equations that all hold at the same time. \| right rule: The three header parts are statements run at different moments: init once, then condition test, body, update, repeated. |
| mis:loop_control->LoopStepAlwaysOne \| wrong rule: A loop variable always goes up or down by 1, whatever the update says (so i = i - 4 is read as i--). \| right rule: The loop variable changes exactly as the update expression says (i += 2, i = i - 4, i *= 2, ...). |
| mis:loop_control->LoopUpdateChangesDirection \| wrong rule: The update of the loop variable can change from pass to pass (e.g. switch direction) although the code is the same. \| right rule: The update expression is the same on every pass; the loop variable changes by the rule written in the update. |
| mis:loop_control->OffByOneBound \| wrong rule: i < n and i <= n mean the same, so the loop runs until i equals n and the last pass can use a[n]. \| right rule: for (i = 0; i < n; i++) runs n times with i going up to n - 1; with <= it runs n + 1 times and reaches i = n. |
| mis:loop_control->PreIncrementBeforeLoop \| wrong rule: With ++i in the update of for (int i = s; i < n; ++i), i is increased before the body runs, so the first pass uses s + 1. \| right rule: The update runs after each pass of the body, so with either ++i or i++ the first pass uses i = s. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
mis:loop_control->OffByOneBound (0.45), mis:loop_control->IdiomOverridesCode (0.35), err:loop_control->WrongIterationCount (0.20)
```
Kept by pruning: mis:loop_control->OffByOneBound (0.45), mis:loop_control->IdiomOverridesCode (0.35), err:loop_control->WrongIterationCount (0.20)

Label prompt for the misconception / error edges (judged together). The model saw the program, the question, the numbered clauses, and these edges with their wrong rule and right rule:
| edge |
|---|
| mis:loop_control->OffByOneBound \| wrong rule: i < n and i <= n mean the same, so the loop runs until i equals n and the last pass can use a[n]. \| right rule: for (i = 0; i < n; i++) runs n times with i going up to n - 1; with <= it runs n + 1 times and reaches i = n. |
| mis:loop_control->IdiomOverridesCode \| wrong rule: An array loop processes the whole array from index 0 to length-1 and increments its index at the end of the body, whatever the code says. \| right rule: The loop visits exactly the indices that its initialisation, guard and update produce, in the order in which its statements are written. |
| err:loop_control->WrongIterationCount \| wrong rule: Updates the loop counter so that the loop runs the wrong number of times. \| right rule: The init, test and update together decide the number of passes; trace them to check the count. |
Model's reply:
```
mis:loop_control->OffByOneBound | correct | clauses: 6 | confidence: 0.9
mis:loop_control->IdiomOverridesCode | correct | clauses: 3, 5, 6 | confidence: 0.85
err:loop_control->WrongIterationCount | correct | clauses: 5, 6 | confidence: 0.8
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| mis:loop_control->OffByOneBound | correct | 0.45 | 0.9 | 0.41 | c6 | because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| mis:loop_control->IdiomOverridesCode | correct | 0.35 | 0.85 | 0.3 | c3, c5, c6 | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| err:loop_control->WrongIterationCount | correct | 0.2 | 0.8 | 0.16 | c5, c6 | The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |

#### loop_control, level ways: 19 edges offered
Edges offered:
| edge |
|---|
| lvl:loop_control@L0#0 \| level L0 way everyday_reading: Folk meaning: in mathematics i = 0, i < n and i = i + 1 are equations or constraints that hold at the same time (and i = i + 1 is nonsense). In Java they are three actions run at different moments: init once, test before each pass, update after each pass. |
| lvl:loop_control@L0#3 \| level L0 way inconsistent_trace: Applies the init-test-update rule (LT) unevenly: updates before the body on some passes, skips the test or the update on a pass, or re-runs the init. (here mixing in: "++i in the for-update runs before the body each pass") |
| lvl:loop_control@L1#0 \| level L1 way names_the_element: Loop control is the init / continuation condition / increment scheme on an index variable that decides how many passes a loop makes and with which values. |
| lvl:loop_control@L1#1 \| level L1 way states_the_rule: Initialize an index variable, test a loop-continuation condition on it before each pass, and increment it as the last action of each pass; for (<initialize>; <boolean expression>; <increment>) packages the three. Choosing the loop: for when the passes are counted by an index, while when the loop runs until a condition changes, do-while when the body must run at least once; any one can be rewritten as another, so choose the clearest. |
| lvl:loop_control@L2#0 \| level L2 way line_by_line_trace: init (once) -> test -> body -> update -> test -> body -> update ... -> test false -> exit. |
| lvl:loop_control@L2#1 \| level L2 way output_prediction: The number of passes and the values seen follow from the three parts: for (int i = 0; i <= N; i++) makes N+1 passes with i = 0..N; with i < N it makes N passes; i += 2 visits every second value. |
| lvl:loop_control@L2#2 \| level L2 way one_step_execution: One update changes only the loop variable, by exactly the rule written (i++ adds 1, i = i - 4 subtracts 4); one test reads it and returns true or false without changing it. |
| lvl:loop_control@L3#0 \| level L3 way relation_to_neighbour: All three control parts act on the loop variable: the init sets it, the condition tests it, the update changes it. |
| lvl:loop_control@L3#1 \| level L3 way relation_to_neighbour: The for header is exactly the three control slots, separated by semicolons; the body runs after the test and before the update. |
| lvl:loop_control@L3#2 \| level L3 way relation_to_neighbour: The update i = i + 1 is usually written i++ (or i += k for other steps); as a whole update statement ++i and i++ are equivalent. |
| lvl:loop_control@L3#3 \| level L3 way relation_to_neighbour: A loop is infinite when the update never moves the variable toward making the condition false (e.g. condition i > 3 with update i = i + 1). |
| lvl:loop_control@L3#4 \| level L3 way relation_to_neighbour: The continuation condition fixes the number of iterations, so a sharper bound (i <= n/i instead of i < n) can make a program dramatically faster. |
| lvl:loop_control@L3#5 \| level L3 way relation_to_neighbour: The initialization and the condition of a loop fix how many times it runs; one wrong bound makes it run once too many or too few. |
| lvl:loop_control@L3#6 \| level L3 way purpose_of_the_whole: Plan: counter-controlled loop - the loop variable is a stepper that walks a predictable sequence of values (0..N-1, 1..N, every 2nd value) and fixes the number of passes in advance. |
| lvl:loop_control@L4#0 \| level L4 way predict_a_change: Changing < to <= adds one pass; starting at 1 instead of 0 removes one; doubling the step halves the passes; reversing init and bound with i-- visits the same values in reverse order (and still processes the same set only if both ends are adjusted). |
| lvl:loop_control@L4#1 \| level L4 way diagnose_an_error: rule broken: The number of passes is fixed by the init, the test and the update together. Kind: silent logic error. Trigger class: Wrong start value, < vs <=, a wrong step, or an extra update of the counter in the body (or outside the loop): the loop runs too few or too many passes (off by one, or skips values). |
| lvl:loop_control@L4#2 \| level L4 way transfer_to_a_new_program: Use explicit init/test/update control when the passes are counted or follow a fixed step; when the number of passes depends on data computed in the body, control the loop by that data (a while condition) instead. |
| lvl:loop_control@L4#3 \| level L4 way diagnose_an_error: rule broken: The update must move the loop variable toward making the condition false. Kind: silent logic error. Trigger class: An update in the wrong direction or a condition that the update cannot falsify (e.g. i > 3 with i++, or i != 10 with i += 3): infinite loop. |
| lvl:loop_control@L4#4 \| level L4 way diagnose_an_error: rule broken: Do not control a loop by an equality test on double values. Kind: silent logic error. Trigger class: for (double x = 0.0; x < 1.0; x += 0.1): after ten additions x is 0.9999999999999999, so the loop makes 11 passes instead of the intended 10. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{lvl:loop_control@L3#5 (Score: 0.45)}
{lvl:loop_control@L3#6 (Score: 0.3)}
{lvl:loop_control@L2#1 (Score: 0.25)}
```
Kept by pruning: lvl:loop_control@L3#5 (0.45), lvl:loop_control@L3#6 (0.30), lvl:loop_control@L2#1 (0.25)

Label prompt for level way lvl:loop_control@L3#5 (the model saw the concept, the way's name 'relation to neighbour', its text, where the way stops and whether the words must be correct; no level):
> The initialization and the condition of a loop fix how many times it runs; one wrong bound makes it run once too many or too few.
>
> Where this way stops: Two correct but separate rules are L1. Executing the two in sequence is L2. A relational answer may be correct or a relational error.

Model's reply:
```
Label: shown
Clauses: 5, 6
Confidence: 0.72
```

Label prompt for level way lvl:loop_control@L3#6 (the model saw the concept, the way's name 'purpose of the whole', its text, where the way stops and whether the words must be correct; no level):
> Plan: counter-controlled loop - the loop variable is a stepper that walks a predictable sequence of values (0..N-1, 1..N, every 2nd value) and fixes the number of passes in advance.
>
> Where this way stops: Narrating the lines is L2. A purpose induced from a few traced cases is L2. A wrong purpose is still L3, but with an error.

Model's reply:
```
Label: shown
Clauses: 3, 5, 6, 7
Confidence: 0.8
```

Label prompt for level way lvl:loop_control@L2#1 (the model saw only the concept, the way's name 'output prediction' and its text; no level):
> The number of passes and the values seen follow from the three parts: for (int i = 0; i <= N; i++) makes N+1 passes with i = 0..N; with i < N it makes N passes; i += 2 visits every second value.

Model's reply:
```
Label: shown
Clauses: 3, 5, 6
Confidence: 0.8
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| lvl:loop_control@L3#5 | shown | 0.45 | 0.72 | 0.32 | c5, c6 | The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| lvl:loop_control@L3#6 | shown | 0.3 | 0.8 | 0.24 | c3, c5, c6, c7 | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end; For any array, this code prints its largest element |
| lvl:loop_control@L2#1 | shown | 0.25 | 0.8 | 0.2 | c3, c5, c6 | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |

#### indexing, misconceptions: 8 edges offered
Edges offered:
| edge |
|---|
| mis:indexing->ArrayAccessWithParentheses \| wrong rule: a(i) accesses element i of an array. \| right rule: Array elements are accessed with square brackets, a[i]. |
| mis:indexing->ArrayElementNotVariable \| wrong rule: An array element a[i] is not a variable, so it cannot be read into directly or used inside another index, as in a[a[i]]. \| right rule: Each element a[i] is a variable of the element type and can be used anywhere a variable of that type can, including as an index. |
| mis:indexing->ArrayIndexStartsAtOne \| wrong rule: The first element of a is a[1]. \| right rule: Numbering begins with 0; the first element is a[0]. |
| mis:indexing->ArrayRangeInclusive \| wrong rule: new int[n] has slots 0 to n, inclusive. \| right rule: The slots are 0 to n - 1. |
| mis:indexing->ArrayUseScansAllCells \| wrong rule: Using an array means every cell must be scanned. \| right rule: Arrays allow random access: a[i] reaches one element directly, and a loop visits only the elements the task needs. |
| mis:indexing->ElementBoundToOldIndex \| wrong rule: After i changes, X[i] still refers to the element at the old value of i. \| right rule: a[i] is evaluated with the current value of i each time it is used. |
| mis:indexing->ElementNameIsWholeArray \| wrong rule: X[i] names the whole array, not one element. \| right rule: The array is a; a[i] is the single element at index i. |
| mis:indexing->IndexIsValue \| wrong rule: i and a[i] are the same thing, so the position is the stored value. \| right rule: i is a position; a[i] is the value stored at that position. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
mis:indexing->ArrayIndexStartsAtOne (0.40), mis:indexing->ArrayRangeInclusive (0.35), mis:indexing->IndexIsValue (0.25)
```
Kept by pruning: mis:indexing->ArrayIndexStartsAtOne (0.40), mis:indexing->ArrayRangeInclusive (0.35), mis:indexing->IndexIsValue (0.25)

Label prompt for the misconception / error edges (judged together). The model saw the program, the question, the numbered clauses, and these edges with their wrong rule and right rule:
| edge |
|---|
| mis:indexing->ArrayIndexStartsAtOne \| wrong rule: The first element of a is a[1]. \| right rule: Numbering begins with 0; the first element is a[0]. |
| mis:indexing->ArrayRangeInclusive \| wrong rule: new int[n] has slots 0 to n, inclusive. \| right rule: The slots are 0 to n - 1. |
| mis:indexing->IndexIsValue \| wrong rule: i and a[i] are the same thing, so the position is the stored value. \| right rule: i is a position; a[i] is the value stored at that position. |
Model's reply:
```
mis:indexing->ArrayIndexStartsAtOne | correct | clauses: 2, 6 | confidence: 0.92
mis:indexing->ArrayRangeInclusive | correct | clauses: 6 | confidence: 0.85
mis:indexing->IndexIsValue | correct | clauses: 2, 3, 6 | confidence: 0.8
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| mis:indexing->ArrayIndexStartsAtOne | correct | 0.4 | 0.92 | 0.37 | c2, c6 | max starts as the first element, 3; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| mis:indexing->ArrayRangeInclusive | correct | 0.35 | 0.85 | 0.3 | c6 | because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| mis:indexing->IndexIsValue | correct | 0.25 | 0.8 | 0.2 | c2, c3, c6 | max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; because a[0] is already in max, and i < a.length stops at the last index without going past the end |

#### indexing, level ways: 21 edges offered
Edges offered:
| edge |
|---|
| lvl:indexing@L0#0 \| level L0 way everyday_reading: Folk meaning: everyday counting starts at 1 (first = number 1), maths subscripts a_1..a_n run from 1, and f(i) with parentheses means 'apply to i'. Java rule: a[i] uses square brackets and is 0-origin, so the first element is a[0] and the last is a[a.length-1]. |
| lvl:indexing@L0#8 \| level L0 way inconsistent_trace: Points to LT: in a[i], a is evaluated, then i with its current value, then the bounds check, then the element is read or written. Inconsistent application: i is updated on one line, but a later a[i] is traced with the old i. (here mixing in: "i and a[i] are the same thing, so the position is the stored value") |
| lvl:indexing@L1#0 \| level L1 way names_the_element: Identity: an array access expression; a[i] names the single element variable at position i of the array a refers to. |
| lvl:indexing@L1#1 \| level L1 way states_the_rule: Declarative: the index is any int-valued expression in square brackets; the valid indices of an array of length n are 0 to n-1, and an access outside that range throws ArrayIndexOutOfBoundsException. |
| lvl:indexing@L2#0 \| level L2 way line_by_line_trace: Sequencing: the array reference is evaluated before the index; the index expression is fully evaluated with current variable values; the bounds are checked; then the element is fetched or, on the left of =, becomes the target. In a[i] = a[j], the target a[i] is located before a[j] is read. |
| lvl:indexing@L2#1 \| level L2 way output_prediction: Result: a[i] has the element type and the value currently stored at position i. For int[] a = {5, 7, 9}, a[1] is 7 and a[0] + a[2] is 14. |
| lvl:indexing@L2#2 \| level L2 way one_step_execution: State transition: reading a[i] changes nothing. a[i] = v changes only element i (i, a and all other elements are unchanged), and a[i]++ adds 1 to that one element. |
| lvl:indexing@L3#0 \| level L3 way relation_to_neighbour: An element can be indexed only after the array is created, and the n given to new sets the valid indices 0..n-1. |
| lvl:indexing@L3#1 \| level L3 way relation_to_neighbour: A traversal uses the loop variable as the index, so the same expression a[i] reaches a different element on each pass. |
| lvl:indexing@L3#2 \| level L3 way relation_to_neighbour: Every index value is checked against 0 and a.length at run time; any other value throws. |
| lvl:indexing@L3#3 \| level L3 way relation_to_neighbour: a[i] on a 2-D array yields row i (itself a 1-D array), and a[i][j] then indexes into that row. |
| lvl:indexing@L3#4 \| level L3 way relation_to_neighbour: The exchange reads and writes elements only through their indices: t = a[i]; a[i] = a[j]; a[j] = t. |
| lvl:indexing@L3#5 \| level L3 way relation_to_neighbour: A lookup table uses a data value as the index (months[m]), so the data must lie in 0..length-1. |
| lvl:indexing@L3#6 \| level L3 way relation_to_neighbour: Indices start at 0, so the last element is a[N-1]; misreading this convention is the usual source of off-by-one errors. |
| lvl:indexing@L3#7 \| level L3 way purpose_of_the_whole: Plan/role: random access, reaching any element directly by its position in constant time (address plus index), so code touches only the elements it needs. |
| lvl:indexing@L4#0 \| level L4 way predict_a_change: Conservation: changing the index expression (i to i+1 or i-1) shifts which element is touched and can leave the bounds at the ends. Writing a[a[i]] instead of a[i] uses an element value as the index, a different access entirely. Changing what is stored never changes the positions. |
| lvl:indexing@L4#1 \| level L4 way transfer_to_a_new_program: Applicability: index when you need a particular element by position, or when the position is computed from data (counts[score]++, months[m]). When every value is processed in order and the position is never needed, an enhanced for loop is simpler. |
| lvl:indexing@L4#2 \| level L4 way diagnose_an_error: rule broken: The index must be in 0..a.length-1. Kind: run-time exception. Trigger class: index < 0 or >= a.length, e.g. a[a.length], a[i+1] on the last pass, a[i-1] at i = 0, a[0] of an empty array (ArrayIndexOutOfBoundsException) |
| lvl:indexing@L4#3 \| level L4 way diagnose_an_error: rule broken: The index must have type int (after promotion); long or double indices are rejected. Kind: compile-time. Trigger class: a[1.5], a[x] with double x, or a[n] with long n (incompatible types: possible lossy conversion) |
| lvl:indexing@L4#4 \| level L4 way diagnose_an_error: rule broken: Elements are selected with brackets, not parentheses. Kind: compile-time. Trigger class: a(i) is written for a[i] (cannot find symbol: method a) |
| lvl:indexing@L4#5 \| level L4 way diagnose_an_error: rule broken: An index is a position, not the stored value. Kind: silent logic error. Trigger class: code uses i where a[i] is meant (or a[i] where i is meant), e.g. returning i as the maximum value or comparing positions instead of contents |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{lvl:indexing@L3#1 (Score: 0.4)}
{lvl:indexing@L3#6 (Score: 0.35)}
{lvl:indexing@L2#1 (Score: 0.25)}
```
Kept by pruning: lvl:indexing@L3#1 (0.40), lvl:indexing@L3#6 (0.35), lvl:indexing@L2#1 (0.25)

Label prompt for level way lvl:indexing@L3#1 (the model saw the concept, the way's name 'relation to neighbour', its text, where the way stops and whether the words must be correct; no level):
> A traversal uses the loop variable as the index, so the same expression a[i] reaches a different element on each pass.
>
> Where this way stops: Two correct but separate rules are L1. Executing the two in sequence is L2. A relational answer may be correct or a relational error.

Model's reply:
```
Label: shown
Clauses: 3, 5, 6
Confidence: 0.6
```

Label prompt for level way lvl:indexing@L3#6 (the model saw the concept, the way's name 'relation to neighbour', its text, where the way stops and whether the words must be correct; no level):
> Indices start at 0, so the last element is a[N-1]; misreading this convention is the usual source of off-by-one errors.
>
> Where this way stops: Two correct but separate rules are L1. Executing the two in sequence is L2. A relational answer may be correct or a relational error.

Model's reply:
```
Label: shown
Clauses: 5, 6
Confidence: 0.7
```

Label prompt for level way lvl:indexing@L2#1 (the model saw only the concept, the way's name 'output prediction' and its text; no level):
> Result: a[i] has the element type and the value currently stored at position i. For int[] a = {5, 7, 9}, a[1] is 7 and a[0] + a[2] is 14.

Model's reply:
```
Label: shown
Clauses: 2
Confidence: 0.7
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| lvl:indexing@L3#1 | shown | 0.4 | 0.6 | 0.24 | c3, c5, c6 | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| lvl:indexing@L3#6 | shown | 0.35 | 0.7 | 0.24 | c5, c6 | The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| lvl:indexing@L2#1 | shown | 0.25 | 0.7 | 0.17 | c2 | max starts as the first element, 3 |

**Kept on a path at this depth** (best N in tiers: held misconception / broken edge, then held error, then correct / confirmed / shown):

mis:loop_control->OffByOneBound [correct, tier 2, 0.41], mis:indexing->ArrayIndexStartsAtOne [correct, tier 2, 0.37], mis:array_traversal->IdiomOverridesCode [correct, tier 2, 0.36]

**Clause coverage after this depth:**
| clause | text | covered by |
|---|---|---|
| c1 | It prints 8 | not covered yet |
| c2 | max starts as the first element, 3 | mis:indexing->ArrayIndexStartsAtOne |
| c3 | The loop then looks at every later element and, whenever one is bigger than max, max takes its value | err:array_traversal->EarlyReturnInLoop |
| c4 | so after 8 it never changes | not covered yet |
| c5 | The loop starts at i = 1 | mis:array_traversal->IdiomOverridesCode |
| c6 | because a[0] is already in max, and i < a.length stops at the last index without going past the end | mis:array_traversal->IdiomOverridesCode |
| c7 | For any array, this code prints its largest element | err:array_traversal->EarlyReturnInLoop |

**Uncovered clauses bring in (BM25 of the uncovered clauses against unvisited concepts):** control_flow (6.13), loop_variable (5.30), for_loop (5.28)

**Graph check, not yet read (the walk may not stop while these remain):** own edges of control_flow, own edges of for_loop, own edges of loop_variable, pre:array_initializer->indexing, pre:array_traversal->running_extreme, pre:for_loop->array_traversal, pre:indexing->array_bounds, pre:indexing->array_traversal, pre:length_field->array_traversal, pre:loop_control->for_loop, pre:loop_control->increment_operators, pre:loop_variable->loop_control

Figure 4 (the graph after depth 1): C:\Users\magnu\OneDrive\Desktop\ES_VIterbi_Personalized_Learning\results\viewer\MY08_figure04.png

### Depth 2: current concepts 'array_traversal', 'loop_control', 'indexing', 'control_flow', 'loop_variable', 'for_loop'

#### array_traversal, concept edges: 4 edges offered
Edges offered:
| edge |
|---|
| pre:array_traversal->running_extreme \| rule: The running maximum is found by traversing the array once, keeping the largest value seen so far (starting from Double.NEGATIVE_INFINITY). |
| pre:for_loop->array_traversal \| rule: for (int i = 0; i < a.length; i++) gives i every valid index exactly once, in increasing order. |
| pre:indexing->array_traversal \| rule: A traversal uses the loop variable i as the index, so a[i] reaches a different element on each pass. |
| pre:length_field->array_traversal \| rule: A traversal loop runs its index from 0 while it is below a.length, so it visits every element once. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{pre:array_traversal->running_extreme (Score: 0.45)}
{pre:length_field->array_traversal (Score: 0.3)}
{pre:for_loop->array_traversal (Score: 0.25)}
```
Kept by pruning: pre:array_traversal->running_extreme (0.45), pre:length_field->array_traversal (0.30), pre:for_loop->array_traversal (0.25)

Label prompt for concept edge pre:array_traversal->running_extreme (array_traversal -> running_extreme, prerequisite):
> The running maximum is found by traversing the array once, keeping the largest value seen so far (starting from Double.NEGATIVE_INFINITY).

Model's reply:
```
Label: confirmed
Clauses: 2, 3, 4, 7
Confidence: 0.85
```

Label prompt for concept edge pre:length_field->array_traversal (length_field -> array_traversal, prerequisite):
> A traversal loop runs its index from 0 while it is below a.length, so it visits every element once.

Model's reply:
```
Label: confirmed
Clauses: 3, 5, 6
Confidence: 0.85
```

Label prompt for concept edge pre:for_loop->array_traversal (for_loop -> array_traversal, prerequisite):
> for (int i = 0; i < a.length; i++) gives i every valid index exactly once, in increasing order.

Model's reply:
```
Label: confirmed
Clauses: 3, 5, 6
Confidence: 0.85
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| pre:array_traversal->running_extreme | confirmed | 0.45 | 0.85 | 0.38 | c2, c3, c4, c7 | max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes; For any array, this code prints its largest element |
| pre:length_field->array_traversal | confirmed | 0.3 | 0.85 | 0.26 | c3, c5, c6 | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| pre:for_loop->array_traversal | confirmed | 0.25 | 0.85 | 0.21 | c3, c5, c6 | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |

#### loop_control, concept edges: 3 edges offered
Edges offered:
| edge |
|---|
| pre:loop_control->for_loop \| rule: The for header is exactly the three control slots, and the body runs after the test and before the update on each pass. |
| pre:loop_control->increment_operators \| rule: The loop update i = i + 1 comes first; ++ (and +=) are then introduced as shorthand for that update. |
| pre:loop_variable->loop_control \| rule: The init, condition and update all act on the loop variable: the init sets it, the condition tests it, the update changes it. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{pre:loop_variable->loop_control (Score: 0.55)}
{pre:loop_control->for_loop (Score: 0.4)}
{pre:loop_control->increment_operators (Score: 0.05)}
```
Kept by pruning: pre:loop_variable->loop_control (0.55), pre:loop_control->for_loop (0.40), pre:loop_control->increment_operators (0.05)

Label prompt for concept edge pre:loop_variable->loop_control (loop_variable -> loop_control, prerequisite):
> The init, condition and update all act on the loop variable: the init sets it, the condition tests it, the update changes it.

Model's reply:
```
Label: confirmed
Clauses: 5, 6
Confidence: 0.8
```

Label prompt for concept edge pre:loop_control->for_loop (loop_control -> for_loop, prerequisite):
> The for header is exactly the three control slots, and the body runs after the test and before the update on each pass.

Model's reply:
```
Label: confirmed
Clauses: 3, 5, 6
Confidence: 0.7
```

Label prompt for concept edge pre:loop_control->increment_operators (loop_control -> increment_operators, prerequisite):
> The loop update i = i + 1 comes first; ++ (and +=) are then introduced as shorthand for that update.

Model's reply:
```
Label: not applied
Clauses: none
Confidence: 0.8
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| pre:loop_variable->loop_control | confirmed | 0.55 | 0.8 | 0.44 | c5, c6 | The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| pre:loop_control->for_loop | confirmed | 0.4 | 0.7 | 0.28 | c3, c5, c6 | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| pre:loop_control->increment_operators | not applied |  |  | 0.0 |  |  |

#### indexing, concept edges: 2 edges offered
Edges offered:
| edge |
|---|
| pre:array_initializer->indexing \| rule: The values listed in braces are stored at indices 0, 1, 2, ... in order, and a[i] reads the value at index i. |
| pre:indexing->array_bounds \| rule: Valid indexes run from 0 to a.length - 1; any other index throws an exception when it is used. |
| pre:indexing->array_traversal \| rule: A traversal uses the loop variable i as the index, so a[i] reaches a different element on each pass. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{pre:array_initializer->indexing (Score: 0.5)}
{pre:indexing->array_bounds (Score: 0.5)}
```
Kept by pruning: pre:array_initializer->indexing (0.50), pre:indexing->array_bounds (0.50)

Label prompt for concept edge pre:array_initializer->indexing (array_initializer -> indexing, prerequisite):
> The values listed in braces are stored at indices 0, 1, 2, ... in order, and a[i] reads the value at index i.

Model's reply:
```
Label: confirmed
Clauses: 2, 6
Confidence: 0.85
```

Label prompt for concept edge pre:indexing->array_bounds (indexing -> array_bounds, prerequisite):
> Valid indexes run from 0 to a.length - 1; any other index throws an exception when it is used.

Model's reply:
```
Label: confirmed
Clauses: 6, 2
Confidence: 0.9
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| pre:array_initializer->indexing | confirmed | 0.5 | 0.85 | 0.42 | c2, c6 | max starts as the first element, 3; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| pre:indexing->array_bounds | confirmed | 0.5 | 0.9 | 0.45 | c6, c2 | because a[0] is already in max, and i < a.length stops at the last index without going past the end; max starts as the first element, 3 |

#### control_flow, misconceptions: 11 edges offered
Edges offered:
| edge |
|---|
| mis:control_flow->CodeAfterIfSkipped \| wrong rule: When the then branch runs, the code after the if is skipped. \| right rule: After the if finishes, execution continues with the next statement either way. |
| mis:control_flow->FalseConditionRestartsProgram \| wrong rule: When an if condition is false (and there is no else), control jumps back to the start of the program. \| right rule: A false condition skips the then branch and execution continues with the statement after the if statement. |
| mis:control_flow->FalseLoopRepeatsNextCode \| wrong rule: A loop is an iterative if-else: while the condition is true the body repeats, and when it is false the code after the loop repeats. \| right rule: Only the body is repeated; once the condition is false the code after the loop runs once. |
| mis:control_flow->IfConditionWatched \| wrong rule: An if statement watches its condition while the program runs and fires as soon as the condition becomes true (if = whenever). \| right rule: An if condition is tested once, when control reaches the if statement; later changes to the variables do not trigger the branch. |
| mis:control_flow->IfWaitsForCondition \| wrong rule: An IF statement earlier in the program stays active and fires later, e.g. inside a later loop, when its condition becomes true. \| right rule: An if is evaluated once when control reaches it; afterwards it is inactive unless control returns to it. |
| mis:control_flow->LoopImpliedByOneTest \| wrong rule: Testing one case is enough; Java will repeat the test for the other values by itself. \| right rule: A statement runs once each time control reaches it; repeating a test for many values needs a loop. |
| mis:control_flow->NoShortCircuit \| wrong rule: logical AND/OR always evaluate both sides (Java short-circuits them) \| right rule: In p && q, q is evaluated only when p is true; in p \|\| q, q is evaluated only when p is false. |
| mis:control_flow->ProgramEndsAfterLoop \| wrong rule: When a loop finishes the program ends, so code after the loop never runs. \| right rule: When the loop condition becomes false, control continues with the first statement after the loop. |
| mis:control_flow->ProgramLooksAhead \| wrong rule: The program knows or sees what later lines will do and acts on those goals at the current line, e.g. it stops 'at ten' because it wants to draw a box. \| right rule: Each statement executes using only the current state; later lines have no effect until control reaches them. |
| mis:control_flow->ReturnDoesNotExitLoop \| wrong rule: A return inside a loop does not end the loop; it sets a value each pass (the last one is returned) or returns several values. \| right rule: When return executes, the method ends at once, so the loop stops on that pass. |
| mis:control_flow->StatementsRunInAnyOrder \| wrong rule: Statements in a program can run in any order. \| right rule: Without control statements, statements run once each, top to bottom. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
mis:control_flow->IfConditionWatched (0.40), mis:control_flow->ProgramEndsAfterLoop (0.35), mis:control_flow->ProgramLooksAhead (0.25)
```
Kept by pruning: mis:control_flow->IfConditionWatched (0.40), mis:control_flow->ProgramEndsAfterLoop (0.35), mis:control_flow->ProgramLooksAhead (0.25)

Label prompt for the misconception / error edges (judged together). The model saw the program, the question, the numbered clauses, and these edges with their wrong rule and right rule:
| edge |
|---|
| mis:control_flow->IfConditionWatched \| wrong rule: An if statement watches its condition while the program runs and fires as soon as the condition becomes true (if = whenever). \| right rule: An if condition is tested once, when control reaches the if statement; later changes to the variables do not trigger the branch. |
| mis:control_flow->ProgramEndsAfterLoop \| wrong rule: When a loop finishes the program ends, so code after the loop never runs. \| right rule: When the loop condition becomes false, control continues with the first statement after the loop. |
| mis:control_flow->ProgramLooksAhead \| wrong rule: The program knows or sees what later lines will do and acts on those goals at the current line, e.g. it stops 'at ten' because it wants to draw a box. \| right rule: Each statement executes using only the current state; later lines have no effect until control reaches them. |
Model's reply:
```
mis:control_flow->IfConditionWatched | correct | clauses: 3, 4 | confidence: 0.7
mis:control_flow->ProgramEndsAfterLoop | correct | clauses: 1 | confidence: 0.8
mis:control_flow->ProgramLooksAhead | not applied | clauses: none | confidence: 0.65
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| mis:control_flow->IfConditionWatched | correct | 0.4 | 0.7 | 0.28 | c3, c4 | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes |
| mis:control_flow->ProgramEndsAfterLoop | correct | 0.35 | 0.8 | 0.28 | c1 | It prints 8 |
| mis:control_flow->ProgramLooksAhead | not applied |  |  | 0.0 |  |  |

#### control_flow, level ways: 15 edges offered
Edges offered:
| edge |
|---|
| lvl:control_flow@L0#0 \| level L0 way everyday_reading: Folk meaning: in everyday instructions a listener reads the whole list at once, does steps in a sensible order and infers what the writer wants. Java instead executes statements one at a time, top to bottom, each only when control reaches it, and nothing later in the program has any effect earlier. |
| lvl:control_flow@L0#3 \| level L0 way inconsistent_trace: Applies the sequencing rule (LT) unevenly: e.g. runs a later line before an earlier one, lets an if that was already passed fire again later, or ends the program when a loop or a false if ends instead of continuing with the next statement. (here mixing in: "Statements in a program can run in any order") |
| lvl:control_flow@L1#0 \| level L1 way names_the_element: Control flow is the order in which a program's statements are executed (statement sequencing); conditionals and loops are the statements that change it. |
| lvl:control_flow@L1#1 \| level L1 way states_the_rule: Without control statements every statement executes once, in the order given; a block executes its statements in order from first to last; if/if-else choose between one or two alternatives and loops repeat statements depending on a condition. |
| lvl:control_flow@L2#0 \| level L2 way line_by_line_trace: Execute the statement at the current point; when it completes normally, control passes to the next statement in the block. An if evaluates its condition once and then runs at most one branch; a loop evaluates its condition before each pass; after an if or a loop finishes, control continues with the statement after it. |
| lvl:control_flow@L2#1 \| level L2 way output_prediction: The output is the sequence of print statements that control actually reaches, in the order reached: e.g. TenHellos prints 1st, 2nd, 3rd Hello once each, then 4th to 10th Hello from the loop. |
| lvl:control_flow@L2#2 \| level L2 way one_step_execution: One step executes the single statement at the current control point using the current values, updates at most the variables it assigns, and moves the control point to the next statement (or, for an if/loop test, to the chosen branch, back to the test, or past the statement). |
| lvl:control_flow@L3#0 \| level L3 way relation_to_neighbour: Control flow is defined over statements: statements are executed for their effect, and if/while/for are themselves statements that may be used wherever a statement is allowed, so they can nest. |
| lvl:control_flow@L3#1 \| level L3 way relation_to_neighbour: An if changes the default top-to-bottom flow: its condition is tested once when control reaches it, its block runs only if true, and in both cases control then continues with the next statement. |
| lvl:control_flow@L3#2 \| level L3 way relation_to_neighbour: A flowchart draws control flow: each path through the diagram is a possible path of execution, with a decision box for each if or loop test. |
| lvl:control_flow@L3#3 \| level L3 way purpose_of_the_whole: Plan: control flow lets one program do different things for different inputs (selection) and do a thing many times (repetition), so a short program can specify a potentially unlimited number of executed statements. |
| lvl:control_flow@L4#0 \| level L4 way predict_a_change: Reordering two statements generally changes the result whenever one reads a variable that the other writes (e.g. swapping x = x + 1 and print(x)); reordering is safe only for statements that touch disjoint variables. Moving a statement into or out of a branch or loop body changes how many times it runs (0, 1 or n). |
| lvl:control_flow@L4#1 \| level L4 way transfer_to_a_new_program: Reason in terms of control flow whenever you must predict output or find why a statement did or did not run: trace which statement is reached next. Straight-line sequence suffices only when every input needs the same steps exactly once; otherwise add a conditional or a loop. |
| lvl:control_flow@L4#2 \| level L4 way diagnose_an_error: rule broken: A local variable must be definitely assigned on every control-flow path before it is read. Kind: compile-time. Trigger class: A variable assigned only inside an if branch (or only in a loop body) and read after it: the compiler reports 'variable might not have been initialized'. |
| lvl:control_flow@L4#3 \| level L4 way diagnose_an_error: rule broken: Statements run in the order written, so an update must come before the statement that needs the new value. Kind: silent logic error. Trigger class: Swapping two dependent statements (e.g. printing before updating, or incrementing the index before using it): output is shifted or off by one pass, with no error. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{lvl:control_flow@L2#0 (Score: 0.45)}
{lvl:control_flow@L2#1 (Score: 0.3)}
{lvl:control_flow@L3#1 (Score: 0.25)}
```
Kept by pruning: lvl:control_flow@L2#0 (0.45), lvl:control_flow@L2#1 (0.30), lvl:control_flow@L3#1 (0.25)

Label prompt for level way lvl:control_flow@L2#0 (the model saw only the concept, the way's name 'line by line trace' and its text; no level):
> Execute the statement at the current point; when it completes normally, control passes to the next statement in the block. An if evaluates its condition once and then runs at most one branch; a loop evaluates its condition before each pass; after an if or a loop finishes, control continues with the statement after it.

Model's reply:
```
Label: shown
Clauses: 2, 3, 4, 5, 6
Confidence: 0.7
```

Label prompt for level way lvl:control_flow@L2#1 (the model saw only the concept, the way's name 'output prediction' and its text; no level):
> The output is the sequence of print statements that control actually reaches, in the order reached: e.g. TenHellos prints 1st, 2nd, 3rd Hello once each, then 4th to 10th Hello from the loop.

Model's reply:
```
Label: shown
Clauses: 1, 2, 3, 4
Confidence: 0.85
```

Label prompt for level way lvl:control_flow@L3#1 (the model saw the concept, the way's name 'relation to neighbour', its text, where the way stops and whether the words must be correct; no level):
> An if changes the default top-to-bottom flow: its condition is tested once when control reaches it, its block runs only if true, and in both cases control then continues with the next statement.
>
> Where this way stops: Two correct but separate rules are L1. Executing the two in sequence is L2. A relational answer may be correct or a relational error.

Model's reply:
```
Label: shown
Clauses: 3, 4, 6
Confidence: 0.6
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| lvl:control_flow@L2#0 | shown | 0.45 | 0.7 | 0.32 | c2, c3, c4, c5, c6 | max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| lvl:control_flow@L2#1 | shown | 0.3 | 0.85 | 0.26 | c1, c2, c3, c4 | It prints 8; max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes |
| lvl:control_flow@L3#1 | shown | 0.25 | 0.6 | 0.15 | c3, c4, c6 | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes; because a[0] is already in max, and i < a.length stops at the last index without going past the end |

#### loop_variable, misconceptions: 7 edges offered
Edges offered:
| edge |
|---|
| mis:loop_variable->BodyChangeIgnoredByCondition \| wrong rule: Changing the loop variable inside the body does not affect the loop condition; the loop still runs its planned number of times. \| right rule: The condition is tested with the current value of the variable, including changes made in the body. |
| mis:loop_variable->DoubleLoopIndexCount \| wrong rule: for (double x = 0.0; x <= 1.0; x += 0.1) runs exactly 11 times. \| right rule: Using a double as a for-loop index is legal but bad practice: the number of iterations depends on an equality test between double values, which may not give the result you expect. |
| mis:loop_variable->ForInitRepeats \| wrong rule: The initialization of a for loop runs again after a pass of the body. \| right rule: The initialization runs exactly once, before the first condition test. |
| mis:loop_variable->LoopOutputSameEachPass \| wrong rule: A loop prints the same thing on every pass; the changing loop variable does not affect what the body does. \| right rule: The body uses the current value of the loop variable, so its output can differ on each pass. |
| mis:loop_variable->LoopUpdateChangesDirection \| wrong rule: The update of the loop variable can change from pass to pass (e.g. switch direction) although the code is the same. \| right rule: The update expression is the same on every pass; the loop variable changes by the rule written in the update. |
| mis:loop_variable->LoopVariableLifetimeScope \| wrong rule: The for variable i is a new variable on every pass rather than one variable changed by the update. \| right rule: The for variable i is created once by the init, and the update changes that same variable on every pass. |
| mis:loop_variable->LoopVariableLimitsValues \| wrong rule: The range of the loop variable limits the values that can be read or printed inside the loop. \| right rule: The loop variable only counts passes; other values read or printed in the body are not bounded by it. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
mis:loop_variable->LoopOutputSameEachPass (0.45), mis:loop_variable->LoopVariableLimitsValues (0.30), mis:loop_variable->ForInitRepeats (0.25)
```
Kept by pruning: mis:loop_variable->LoopOutputSameEachPass (0.45), mis:loop_variable->LoopVariableLimitsValues (0.30), mis:loop_variable->ForInitRepeats (0.25)

Label prompt for the misconception / error edges (judged together). The model saw the program, the question, the numbered clauses, and these edges with their wrong rule and right rule:
| edge |
|---|
| mis:loop_variable->LoopOutputSameEachPass \| wrong rule: A loop prints the same thing on every pass; the changing loop variable does not affect what the body does. \| right rule: The body uses the current value of the loop variable, so its output can differ on each pass. |
| mis:loop_variable->LoopVariableLimitsValues \| wrong rule: The range of the loop variable limits the values that can be read or printed inside the loop. \| right rule: The loop variable only counts passes; other values read or printed in the body are not bounded by it. |
| mis:loop_variable->ForInitRepeats \| wrong rule: The initialization of a for loop runs again after a pass of the body. \| right rule: The initialization runs exactly once, before the first condition test. |
Model's reply:
```
mis:loop_variable->LoopOutputSameEachPass | correct | clauses: 3, 4 | confidence: 0.75
mis:loop_variable->LoopVariableLimitsValues | correct | clauses: 1, 3 | confidence: 0.6
mis:loop_variable->ForInitRepeats | correct | clauses: 3, 5 | confidence: 0.7
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| mis:loop_variable->LoopOutputSameEachPass | correct | 0.45 | 0.75 | 0.34 | c3, c4 | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes |
| mis:loop_variable->LoopVariableLimitsValues | correct | 0.3 | 0.6 | 0.18 | c1, c3 | It prints 8; The loop then looks at every later element and, whenever one is bigger than max, max takes its value |
| mis:loop_variable->ForInitRepeats | correct | 0.25 | 0.7 | 0.17 | c3, c5 | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1 |

#### loop_variable, level ways: 13 edges offered
Edges offered:
| edge |
|---|
| lvl:loop_variable@L0#0 \| level L0 way everyday_reading: Folk meaning: in maths a variable like the i in a sum ranges over all its values at once, and 'i from 1 to 10' is a set. A Java loop variable is one storage location holding one value at a time, changed step by step by the update. |
| lvl:loop_variable@L0#5 \| level L0 way inconsistent_trace: Applies the init-test-update rule (LT, loop_control) unevenly to the loop variable: forgets one update, applies a different step on some passes, or re-initializes it mid-loop. (here mixing in: "The update of the loop variable can change from pass to pass (e.g. switch direction) although the code is the same") |
| lvl:loop_variable@L1#0 \| level L1 way names_the_element: A loop variable (loop-control counter, index) is a variable that is initialized, tested and updated in order to control a loop. |
| lvl:loop_variable@L1#1 \| level L1 way states_the_rule: The loop variable is set once by the initialization, tested by the continuation condition before each pass and updated (usually incremented) at the end of each pass; declared in a for header, it is not available after the loop. |
| lvl:loop_variable@L2#0 \| level L2 way line_by_line_trace: Its value is set by the init, read by the test, read by the body, then changed by the update, and the cycle repeats; the body sees the value set by the previous update. |
| lvl:loop_variable@L2#1 \| level L2 way output_prediction: Across passes the loop variable takes a predictable sequence of values, e.g. 4, 5, ..., 10 in TenHellos, and after a while loop it holds the first value that failed the test (11). |
| lvl:loop_variable@L2#2 \| level L2 way one_step_execution: One update changes only the loop variable (i = i + 1 turns 4 into 5); one test reads it and yields true or false; an assignment to it in the body changes what the next test sees. |
| lvl:loop_variable@L3#0 \| level L3 way relation_to_neighbour: The init, condition and update all act on the loop variable: the init sets it, the condition tests it, the update changes it. |
| lvl:loop_variable@L3#1 \| level L3 way relation_to_neighbour: In a while loop the loop variable is declared and initialized before the loop and updated inside the body, so it remains available after the loop. |
| lvl:loop_variable@L3#2 \| level L3 way purpose_of_the_whole: Role: stepper - a variable stepping through a systematic, predictable succession of values; it counts passes and often serves as an index. |
| lvl:loop_variable@L4#0 \| level L4 way predict_a_change: Shifting the start and the bound by the same amount keeps the number of passes but changes the values the body sees; assigning to the loop variable inside the body changes the pass count. |
| lvl:loop_variable@L4#1 \| level L4 way transfer_to_a_new_program: Use a dedicated loop variable (int) when passes are counted or indexed; do not use a double loop variable, and do not reuse it for other roles inside the body. |
| lvl:loop_variable@L4#2 \| level L4 way diagnose_an_error: rule broken: Update the loop variable only in the update part (or in one place in a while body). Kind: silent logic error. Trigger class: An extra i++ in the body (or modifying i elsewhere): passes are skipped or repeated, and the loop may overshoot an != bound and never end. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{lvl:loop_variable@L3#0 (Score: 0.4)}
{lvl:loop_variable@L3#2 (Score: 0.35)}
{lvl:loop_variable@L2#1 (Score: 0.25)}
```
Kept by pruning: lvl:loop_variable@L3#0 (0.40), lvl:loop_variable@L3#2 (0.35), lvl:loop_variable@L2#1 (0.25)

Label prompt for level way lvl:loop_variable@L3#0 (the model saw the concept, the way's name 'relation to neighbour', its text, where the way stops and whether the words must be correct; no level):
> The init, condition and update all act on the loop variable: the init sets it, the condition tests it, the update changes it.
>
> Where this way stops: Two correct but separate rules are L1. Executing the two in sequence is L2. A relational answer may be correct or a relational error.

Model's reply:
```
Label: shown
Clauses: 5, 6
Confidence: 0.6
```

Label prompt for level way lvl:loop_variable@L3#2 (the model saw the concept, the way's name 'purpose of the whole', its text, where the way stops and whether the words must be correct; no level):
> Role: stepper - a variable stepping through a systematic, predictable succession of values; it counts passes and often serves as an index.
>
> Where this way stops: Narrating the lines is L2. A purpose induced from a few traced cases is L2. A wrong purpose is still L3, but with an error.

Model's reply:
```
Label: shown
Clauses: 3, 5, 6
Confidence: 0.7
```

Label prompt for level way lvl:loop_variable@L2#1 (the model saw only the concept, the way's name 'output prediction' and its text; no level):
> Across passes the loop variable takes a predictable sequence of values, e.g. 4, 5, ..., 10 in TenHellos, and after a while loop it holds the first value that failed the test (11).

Model's reply:
```
Label: shown
Clauses: 5, 6
Confidence: 0.7
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| lvl:loop_variable@L3#0 | shown | 0.4 | 0.6 | 0.24 | c5, c6 | The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| lvl:loop_variable@L3#2 | shown | 0.35 | 0.7 | 0.24 | c3, c5, c6 | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| lvl:loop_variable@L2#1 | shown | 0.25 | 0.7 | 0.17 | c5, c6 | The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |

#### for_loop, misconceptions: 20 edges offered
Edges offered:
| edge |
|---|
| err:for_loop->BracelessMultiStatementBody \| wrong rule: Indenting several statements under an if or for makes them all part of its body, even without braces. \| right rule: Without braces only the first statement belongs to the if/for; the rest run once, after it. |
| err:for_loop->ForCommaSeparators \| wrong rule: Writes for (int i = 0, i < n, i++). \| right rule: The three parts of a for header are separated by semicolons; commas only separate several statements inside the init or the update part. |
| err:for_loop->SemicolonAfterIfHeader \| wrong rule: if (x > 0); System.out.println("positive"); prints only for positive x. \| right rule: The ; ends the if with an empty statement, so the next line always runs. |
| err:for_loop->SemicolonAfterLoopHeader \| wrong rule: Puts a ; right after for (...) or while (...). \| right rule: A ; right after the loop header is a null (empty) loop body, so the statements written after it are not repeated by the loop. |
| err:for_loop->WrongIterationCount \| wrong rule: Updates the loop counter so that the loop runs the wrong number of times. \| right rule: The init, test and update together decide the number of passes; trace them to check the count. |
| mis:for_loop->DoubleLoopIndexCount \| wrong rule: for (double x = 0.0; x <= 1.0; x += 0.1) runs exactly 11 times. \| right rule: Using a double as a for-loop index is legal but bad practice: the number of iterations depends on an equality test between double values, which may not give the result you expect. |
| mis:for_loop->FalseLoopRepeatsNextCode \| wrong rule: A loop is an iterative if-else: while the condition is true the body repeats, and when it is false the code after the loop repeats. \| right rule: Only the body is repeated; once the condition is false the code after the loop runs once. |
| mis:for_loop->ForInitRepeats \| wrong rule: The initialization of a for loop runs again after a pass of the body. \| right rule: The initialization runs exactly once, before the first condition test. |
| mis:for_loop->ForIsConditional \| wrong rule: The body of a for statement executes at most once. \| right rule: The body of a for statement runs once for every pass on which the condition is true, which can be many times. |
| mis:for_loop->ForLoopPartSkipped \| wrong rule: A pass of a loop may leave out one of its parts (the condition test, the body, the update, or the initialization). \| right rule: Each pass of a for loop runs test, then body, then update, every time; the initialization runs once, at the start. |
| mis:for_loop->ForUpdateBeforeBody \| wrong rule: The update part of a for header (e.g. i = i - 4) runs before the body on each pass, so the first pass already sees the updated value. \| right rule: The update runs after the body, before the next condition test; the first pass uses the initial value. |
| mis:for_loop->ForWhileNotInterchangeable \| wrong rule: Some loops can only be written with for, others only with while. \| right rule: Any for loop can be rewritten as a while loop and vice versa; for just packages init, test and update. |
| mis:for_loop->IdiomOverridesCode \| wrong rule: An array loop processes the whole array from index 0 to length-1 and increments its index at the end of the body, whatever the code says. \| right rule: The loop visits exactly the indices that its initialisation, guard and update produce, in the order in which its statements are written. |
| mis:for_loop->LoopCountIsStatementCount \| wrong rule: The repeat count of a counted loop says how many of the body statements are executed. \| right rule: The repeat count is how many times the whole body runs; every pass runs all body statements. |
| mis:for_loop->LoopHeaderIsEquations \| wrong rule: The initialization, condition and update of a for header are equations that all hold at the same time. \| right rule: The three header parts are statements run at different moments: init once, then condition test, body, update, repeated. |
| mis:for_loop->LoopImpliedByOneTest \| wrong rule: Testing one case is enough; Java will repeat the test for the other values by itself. \| right rule: A statement runs once each time control reaches it; repeating a test for many values needs a loop. |
| mis:for_loop->LoopStepAlwaysOne \| wrong rule: A loop variable always goes up or down by 1, whatever the update says (so i = i - 4 is read as i--). \| right rule: The loop variable changes exactly as the update expression says (i += 2, i = i - 4, i *= 2, ...). |
| mis:for_loop->ProgramEndsAfterLoop \| wrong rule: When a loop finishes the program ends, so code after the loop never runs. \| right rule: When the loop condition becomes false, control continues with the first statement after the loop. |
| mis:for_loop->ReturnDoesNotExitLoop \| wrong rule: A return inside a loop does not end the loop; it sets a value each pass (the last one is returned) or returns several values. \| right rule: When return executes, the method ends at once, so the loop stops on that pass. |
| mis:for_loop->SingleIterationInsteadOfLoop \| wrong rule: A task that must be repeated is written once, without a loop, as if one pass were enough. \| right rule: A step that must happen several times (or an unknown number of times) needs a loop such as while or for; code without a loop runs once. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
mis:for_loop->IdiomOverridesCode (0.45), err:for_loop->WrongIterationCount (0.35), mis:for_loop->ForIsConditional (0.20)
```
Kept by pruning: mis:for_loop->IdiomOverridesCode (0.45), err:for_loop->WrongIterationCount (0.35), mis:for_loop->ForIsConditional (0.20)

Label prompt for the misconception / error edges (judged together). The model saw the program, the question, the numbered clauses, and these edges with their wrong rule and right rule:
| edge |
|---|
| mis:for_loop->IdiomOverridesCode \| wrong rule: An array loop processes the whole array from index 0 to length-1 and increments its index at the end of the body, whatever the code says. \| right rule: The loop visits exactly the indices that its initialisation, guard and update produce, in the order in which its statements are written. |
| err:for_loop->WrongIterationCount \| wrong rule: Updates the loop counter so that the loop runs the wrong number of times. \| right rule: The init, test and update together decide the number of passes; trace them to check the count. |
| mis:for_loop->ForIsConditional \| wrong rule: The body of a for statement executes at most once. \| right rule: The body of a for statement runs once for every pass on which the condition is true, which can be many times. |
Model's reply:
```
mis:for_loop->IdiomOverridesCode | correct | clauses: 5, 6 | confidence: 0.85
err:for_loop->WrongIterationCount | correct | clauses: 3, 6 | confidence: 0.8
mis:for_loop->ForIsConditional | correct | clauses: 3 | confidence: 0.85
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| mis:for_loop->IdiomOverridesCode | correct | 0.45 | 0.85 | 0.38 | c5, c6 | The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| err:for_loop->WrongIterationCount | correct | 0.35 | 0.8 | 0.28 | c3, c6 | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| mis:for_loop->ForIsConditional | correct | 0.2 | 0.85 | 0.17 | c3 | The loop then looks at every later element and, whenever one is bigger than max, max takes its value |

#### for_loop, level ways: 24 edges offered
Edges offered:
| edge |
|---|
| lvl:for_loop@L0#0 \| level L0 way everyday_reading: Folk meaning: English 'for each ...' or 'for 10 times' names a whole collection or a count to be handled at once, and a maths reading treats the header as simultaneous conditions. A Java for is a while loop in compact form: one init, then test-body-update repeated, one pass at a time. |
| lvl:for_loop@L0#11 \| level L0 way inconsistent_trace: Applies the for sequencing rule (LT) unevenly: updates before the body on the first pass only, re-runs the init after a pass, or skips the test on some passes. (here mixing in: "The body of a for statement executes at most once") |
| lvl:for_loop@L1#0 \| level L1 way names_the_element: The for statement is a loop that packages an initialization, a loop-continuation condition and an increment in its header around a body. |
| lvl:for_loop@L1#1 \| level L1 way states_the_rule: Syntax: for (<initialize>; <boolean expression>; <increment>) { <statements> }, with the three parts separated by semicolons; it is, with only a few exceptions, equivalent to <initialize>; while (<boolean expression>) { <statements> <increment>; }. |
| lvl:for_loop@L2#0 \| level L2 way line_by_line_trace: Run the initializer once; then repeatedly: test the condition (stop if false), execute the body, run the update. |
| lvl:for_loop@L2#1 \| level L2 way output_prediction: A for statement has no value; the passes it makes are fixed by its header: for (int i = 1; i <= N; i++) sum += i; leaves sum = N(N+1)/2, and for (int i = 2; i <= 8; i += 2) prints 2, 4, 6, 8,. |
| lvl:for_loop@L2#2 \| level L2 way one_step_execution: One pass: the test reads the loop variable; the body applies its changes once; the update then changes the loop variable by its rule; the initializer changes state only once, before the first test. |
| lvl:for_loop@L3#0 \| level L3 way relation_to_neighbour: The for header is exactly the three loop-control slots; the body runs after the test and before the update on each pass. |
| lvl:for_loop@L3#1 \| level L3 way relation_to_neighbour: A for may be the body of another for: the inner for runs its complete set of passes for every single pass of the outer one. |
| lvl:for_loop@L3#2 \| level L3 way relation_to_neighbour: for (int i = 0; i < N; i++) gives i each valid index 0..N-1 exactly once in increasing order, the standard way to process every array element. |
| lvl:for_loop@L3#3 \| level L3 way relation_to_neighbour: A simulation runs a fixed number of trials with an outer for loop (for (int t = 0; t < T; t++)), each trial simulated inside the body. |
| lvl:for_loop@L3#4 \| level L3 way relation_to_neighbour: In a for loop, continue skips the rest of the body and transfers control directly to the increment, then the next test; this is one of the few places where the for/while equivalence fails. |
| lvl:for_loop@L3#5 \| level L3 way relation_to_neighbour: A variable declared in the for header is in scope only in the header and the body, so it cannot be used after the loop. |
| lvl:for_loop@L3#6 \| level L3 way relation_to_neighbour: A fencepost loop is a for loop that handles one item (the first or last) outside the loop so that separators come out n-1 times for n items. |
| lvl:for_loop@L3#7 \| level L3 way relation_to_neighbour: A flag search loop is a for loop that sets a boolean flag when some pass finds the target and leaves it set afterwards; the flag must be declared before the loop. |
| lvl:for_loop@L3#8 \| level L3 way purpose_of_the_whole: Plan: counted loop / counter-controlled repetition - do the body a known number of times, with the loop variable as a stepper (index, term number, trial number). |
| lvl:for_loop@L4#0 \| level L4 way predict_a_change: Rewriting a for as the equivalent while (init before, update at the end of the body) keeps behaviour, except that continue then skips the update and the loop variable stays in scope after the loop. Changing the bound or the step changes the pass count predictably (< to <= adds one pass). |
| lvl:for_loop@L4#1 \| level L4 way diagnose_an_error: rule broken: The three parts of a for header are separated by semicolons; commas only separate several statements inside the init or the update. Kind: compile-time. Trigger class: Writing for (int i = 0, i < n, i++): the compiler parses the commas as more declarators in the init and reports a syntax error. |
| lvl:for_loop@L4#2 \| level L4 way diagnose_an_error: rule broken: A ; right after while (...) or for (...) is an empty statement that is the whole loop body; the block written next is not repeated. Kind: silent logic error. Trigger class: for (...); { body } runs the body once after the loop ends; while (cond); with a cond that the empty body cannot change hangs forever (infinite loop) when cond starts true. |
| lvl:for_loop@L4#3 \| level L4 way transfer_to_a_new_program: Use for when there is an initialization, an increment and a continuation test and the loop variable is not needed after the loop; use while when the loop variable is needed later or the number of passes depends on what happens in the body. |
| lvl:for_loop@L4#4 \| level L4 way diagnose_an_error: rule broken: A ; right after if (...) is an empty statement that forms the whole then branch; the following statement or block is no longer part of the if. Kind: silent logic error. Trigger class: Any if (cond); followed by a statement or block: that statement runs for every input, whatever cond is (it compiles without error). |
| lvl:for_loop@L4#5 \| level L4 way diagnose_an_error: rule broken: The number of passes is fixed by the init, the test and the update together. Kind: silent logic error. Trigger class: Wrong start value, < vs <=, a wrong step, or an extra update of the counter in the body (or outside the loop): the loop runs too few or too many passes (off by one, or skips values). |
| lvl:for_loop@L4#6 \| level L4 way diagnose_an_error: rule broken: Without braces, the body of an if, while or for is exactly one statement; indentation does not add statements to it. Kind: silent logic error. Trigger class: A braceless header followed by two or more indented statements: only the first is controlled, the others run once, after the if/loop, on every input. |
| lvl:for_loop@L4#7 \| level L4 way diagnose_an_error: rule broken: A variable declared in the for initializer exists only inside the for statement. Kind: compile-time. Trigger class: Reading i after for (int i = 0; ...) {...}: 'cannot find symbol'. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{lvl:for_loop@L3#2 (Score: 0.5)}
{lvl:for_loop@L4#5 (Score: 0.25)}
{lvl:for_loop@L3#8 (Score: 0.25)}
```
Kept by pruning: lvl:for_loop@L3#2 (0.50), lvl:for_loop@L4#5 (0.25), lvl:for_loop@L3#8 (0.25)

Label prompt for level way lvl:for_loop@L3#2 (the model saw the concept, the way's name 'relation to neighbour', its text, where the way stops and whether the words must be correct; no level):
> for (int i = 0; i < N; i++) gives i each valid index 0..N-1 exactly once in increasing order, the standard way to process every array element.
>
> Where this way stops: Two correct but separate rules are L1. Executing the two in sequence is L2. A relational answer may be correct or a relational error.

Model's reply:
```
Label: shown
Clauses: 5, 6
Confidence: 0.8
```

Label prompt for level way lvl:for_loop@L4#5 (the model saw the concept, the way's name 'diagnose an error', its text, where the way stops and whether the words must be correct; no level):
> rule broken: The number of passes is fixed by the init, the test and the update together. Kind: silent logic error. Trigger class: Wrong start value, < vs <=, a wrong step, or an extra update of the counter in the body (or outside the loop): the loop runs too few or too many passes (off by one, or skips values).
>
> Where this way stops: Locating and fixing the mistake for one given failing case is L3. A compiler-flagged slip fixed from the message is weak evidence.

Model's reply:
```
Label: not shown
Clauses: none
Confidence: 0.8
```

Label prompt for level way lvl:for_loop@L3#8 (the model saw the concept, the way's name 'purpose of the whole', its text, where the way stops and whether the words must be correct; no level):
> Plan: counted loop / counter-controlled repetition - do the body a known number of times, with the loop variable as a stepper (index, term number, trial number).
>
> Where this way stops: Narrating the lines is L2. A purpose induced from a few traced cases is L2. A wrong purpose is still L3, but with an error.

Model's reply:
```
Label: shown
Clauses: 3, 7
Confidence: 0.8
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| lvl:for_loop@L3#2 | shown | 0.5 | 0.8 | 0.4 | c5, c6 | The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| lvl:for_loop@L4#5 | not applied |  |  | 0.0 |  |  |
| lvl:for_loop@L3#8 | shown | 0.25 | 0.8 | 0.2 | c3, c7 | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; For any array, this code prints its largest element |

**Kept on a path at this depth** (best N in tiers: held misconception / broken edge, then held error, then correct / confirmed / shown):

pre:indexing->array_bounds [confirmed, tier 2, 0.45], pre:loop_variable->loop_control [confirmed, tier 2, 0.44], pre:array_initializer->indexing [confirmed, tier 2, 0.42]

reached across pre:indexing->array_bounds, entered next: array_bounds

reached across pre:array_initializer->indexing, entered next: array_initializer

**Clause coverage after this depth:**
| clause | text | covered by |
|---|---|---|
| c1 | It prints 8 | mis:control_flow->ProgramEndsAfterLoop |
| c2 | max starts as the first element, 3 | mis:indexing->ArrayIndexStartsAtOne |
| c3 | The loop then looks at every later element and, whenever one is bigger than max, max takes its value | err:array_traversal->EarlyReturnInLoop |
| c4 | so after 8 it never changes | pre:array_traversal->running_extreme |
| c5 | The loop starts at i = 1 | mis:array_traversal->IdiomOverridesCode |
| c6 | because a[0] is already in max, and i < a.length stops at the last index without going past the end | mis:array_traversal->IdiomOverridesCode |
| c7 | For any array, this code prints its largest element | err:array_traversal->EarlyReturnInLoop |

**Graph check, not yet read (the walk may not stop while these remain):** own edges of array_bounds, own edges of array_initializer, pre:control_flow->if_statement, pre:for_loop->loop_body, pre:for_loop->loop_scope, pre:statement->control_flow

Figure 5 (the graph after depth 2): C:\Users\magnu\OneDrive\Desktop\ES_VIterbi_Personalized_Learning\results\viewer\MY08_figure05.png

### Depth 3: current concepts 'array_bounds', 'indexing', 'loop_variable', 'loop_control', 'array_initializer', 'control_flow', 'for_loop'

#### array_bounds, misconceptions: 2 edges offered
Edges offered:
| edge |
|---|
| mis:array_bounds->OffByOneBound \| wrong rule: < vs <= and 0..n vs 0..n-1 are interchangeable \| right rule: for (i = 0; i < n; i++) runs n times with i going up to n - 1; with <= it runs n + 1 times and reaches i = n. |
| mis:array_bounds->OutOfBoundsElementsAreNull \| wrong rule: Reading a[a.length] just gives null or 0. \| right rule: Reading any index outside 0 to a.length - 1 throws ArrayIndexOutOfBoundsException. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{mis:array_bounds->OffByOneBound (Score: 0.8)}
{mis:array_bounds->OutOfBoundsElementsAreNull (Score: 0.2)}
```
Kept by pruning: mis:array_bounds->OffByOneBound (0.85), mis:array_bounds->OutOfBoundsElementsAreNull (0.15)

Label prompt for the misconception / error edges (judged together). The model saw the program, the question, the numbered clauses, and these edges with their wrong rule and right rule:
| edge |
|---|
| mis:array_bounds->OffByOneBound \| wrong rule: < vs <= and 0..n vs 0..n-1 are interchangeable \| right rule: for (i = 0; i < n; i++) runs n times with i going up to n - 1; with <= it runs n + 1 times and reaches i = n. |
| mis:array_bounds->OutOfBoundsElementsAreNull \| wrong rule: Reading a[a.length] just gives null or 0. \| right rule: Reading any index outside 0 to a.length - 1 throws ArrayIndexOutOfBoundsException. |
Model's reply:
```
mis:array_bounds->OffByOneBound | correct | clauses: 6 | confidence: 0.85
mis:array_bounds->OutOfBoundsElementsAreNull | not applied | clauses: none | confidence: 0.8
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| mis:array_bounds->OffByOneBound | correct | 0.85 | 0.85 | 0.72 | c6 | because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| mis:array_bounds->OutOfBoundsElementsAreNull | not applied |  |  | 0.0 |  |  |

#### array_bounds, level ways: 14 edges offered
Edges offered:
| edge |
|---|
| lvl:array_bounds@L0#0 \| level L0 way everyday_reading: Folk meaning: in English, 'items 1 to 10' or 'up to n' includes the end point, and reading past the end of a list just gives 'nothing'. Java rule: the legal indices are 0..length-1, and any other index throws ArrayIndexOutOfBoundsException instead of returning a value. |
| lvl:array_bounds@L0#2 \| level L0 way inconsistent_trace: Points to LT: the bounds check runs at every access, at run time. Inconsistent application: the trace accepts an index of a.length on the last pass (or -1 on the first) but rejects it elsewhere, or reads 'some value' there. (here mixing in: "an out-of-bounds read returns null (it throws)") |
| lvl:array_bounds@L1#0 \| level L1 way names_the_element: Identity: the bounds of an array are its legal index range, 0 to length-1. |
| lvl:array_bounds@L1#1 \| level L1 way states_the_rule: Declarative: an index less than 0 or greater than length-1 makes the program terminate with an ArrayIndexOutOfBoundsException; it is the programmer's responsibility to use legal indices. |
| lvl:array_bounds@L2#0 \| level L2 way line_by_line_trace: Sequencing: at each access the index expression is evaluated first and then compared with 0 and a.length. Only if it is in range is the element read or written; otherwise the exception is thrown before any element changes. |
| lvl:array_bounds@L2#1 \| level L2 way output_prediction: Result: a legal access yields the element. An illegal one yields no value; the program stops with ArrayIndexOutOfBoundsException naming the bad index (old JVMs print ': 10', current ones 'Index 10 out of bounds for length 10'). |
| lvl:array_bounds@L2#2 \| level L2 way one_step_execution: State transition: an out-of-bounds write changes no element, because the exception is raised before the store. Control leaves the statement, and main terminates unless the exception is caught. |
| lvl:array_bounds@L3#0 \| level L3 way relation_to_neighbour: Every index value used in a[i] must satisfy 0 <= i <= a.length-1; the last element is a[a.length-1]. |
| lvl:array_bounds@L3#1 \| level L3 way relation_to_neighbour: Because an out-of-bounds index stops the program, the loop test checks the bounds before the body uses the index (e.g. x > 0 && x < N-1 before a[x-1], a[x+1]). |
| lvl:array_bounds@L3#2 \| level L3 way purpose_of_the_whole: Plan/role: run-time bounds checking makes an indexing mistake a visible error instead of silent memory corruption (buffer overflow). |
| lvl:array_bounds@L4#0 \| level L4 way predict_a_change: Conservation: a loop bounded by i < a.length stays within bounds when the array size changes. Changing < to <= adds one pass that throws, and starting at 1 or ending at a.length-1 silently skips an element. |
| lvl:array_bounds@L4#1 \| level L4 way transfer_to_a_new_program: Applicability: check indices explicitly (or restrict the loop range) whenever an index is computed from data, a random number or a neighbour (i-1, i+1). A plain i < a.length traversal or an enhanced for loop needs no extra check. |
| lvl:array_bounds@L4#2 \| level L4 way diagnose_an_error: rule broken: Indices must be in 0..a.length-1. Kind: run-time exception. Trigger class: index >= a.length or < 0: i <= a.length, a[i+1] on the last pass, a[i-1] at i = 0, a[0] on an empty array, or the Sample program run with M > N (ArrayIndexOutOfBoundsException) |
| lvl:array_bounds@L4#3 \| level L4 way diagnose_an_error: rule broken: A traversal must reach the last valid index a.length-1. Kind: silent logic error. Trigger class: the loop stops one short (i < a.length-1) or starts at 1, so the last or first element is never processed |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{lvl:array_bounds@L3#0 (Score: 0.4)}
{lvl:array_bounds@L4#0 (Score: 0.35)}
{lvl:array_bounds@L3#1 (Score: 0.25)}
```
Kept by pruning: lvl:array_bounds@L3#0 (0.40), lvl:array_bounds@L4#0 (0.35), lvl:array_bounds@L3#1 (0.25)

Label prompt for level way lvl:array_bounds@L3#0 (the model saw the concept, the way's name 'relation to neighbour', its text, where the way stops and whether the words must be correct; no level):
> Every index value used in a[i] must satisfy 0 <= i <= a.length-1; the last element is a[a.length-1].
>
> Where this way stops: Two correct but separate rules are L1. Executing the two in sequence is L2. A relational answer may be correct or a relational error.

Model's reply:
```
Label: shown
Clauses: 5, 6
Confidence: 0.72
```

Label prompt for level way lvl:array_bounds@L4#0 (the model saw the concept, the way's name 'predict a change', its text, where the way stops and whether the words must be correct; no level):
> Conservation: a loop bounded by i < a.length stays within bounds when the array size changes. Changing < to <= adds one pass that throws, and starting at 1 or ending at a.length-1 silently skips an element.
>
> Where this way stops: Re-tracing the changed code value by value is L2 on the new code. Adapting given code to a familiar variant may be only relational.

Model's reply:
```
Label: not shown
Clauses: none
Confidence: 0.8
```

Label prompt for level way lvl:array_bounds@L3#1 (the model saw the concept, the way's name 'relation to neighbour', its text, where the way stops and whether the words must be correct; no level):
> Because an out-of-bounds index stops the program, the loop test checks the bounds before the body uses the index (e.g. x > 0 && x < N-1 before a[x-1], a[x+1]).
>
> Where this way stops: Two correct but separate rules are L1. Executing the two in sequence is L2. A relational answer may be correct or a relational error.

Model's reply:
```
Label: not shown
Clauses: none
Confidence: 0.65
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| lvl:array_bounds@L3#0 | shown | 0.4 | 0.72 | 0.29 | c5, c6 | The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| lvl:array_bounds@L4#0 | not applied |  |  | 0.0 |  |  |
| lvl:array_bounds@L3#1 | not applied |  |  | 0.0 |  |  |

#### indexing, concept edges: 1 edges offered
Edges offered:
| edge |
|---|
| pre:array_initializer->indexing \| rule: The values listed in braces are stored at indices 0, 1, 2, ... in order, and a[i] reads the value at index i. |
| pre:indexing->array_bounds \| rule: Valid indexes run from 0 to a.length - 1; any other index throws an exception when it is used. |
| pre:indexing->array_traversal \| rule: A traversal uses the loop variable i as the index, so a[i] reaches a different element on each pass. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
pre:indexing->array_traversal (1.00)
```
Kept by pruning: pre:indexing->array_traversal (1.00)

Label prompt for concept edge pre:indexing->array_traversal (indexing -> array_traversal, prerequisite):
> A traversal uses the loop variable i as the index, so a[i] reaches a different element on each pass.

Model's reply:
```
Label: confirmed
Clauses: 3, 5, 6
Confidence: 0.85
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| pre:indexing->array_traversal | confirmed | 1.0 | 0.85 | 0.85 | c3, c5, c6 | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |

#### loop_control, concept edges: 2 edges offered
Edges offered:
| edge |
|---|
| pre:loop_control->for_loop \| rule: The for header is exactly the three control slots, and the body runs after the test and before the update on each pass. |
| pre:loop_control->increment_operators \| rule: The loop update i = i + 1 comes first; ++ (and +=) are then introduced as shorthand for that update. |
| pre:loop_variable->loop_control \| rule: The init, condition and update all act on the loop variable: the init sets it, the condition tests it, the update changes it. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{pre:loop_control->for_loop (Score: 0.85)}
{pre:loop_control->increment_operators (Score: 0.15)}
```
Kept by pruning: pre:loop_control->for_loop (0.85), pre:loop_control->increment_operators (0.15)

Label prompt for concept edge pre:loop_control->for_loop (loop_control -> for_loop, prerequisite):
> The for header is exactly the three control slots, and the body runs after the test and before the update on each pass.

Model's reply:
```
Label: confirmed
Clauses: 3, 5, 6
Confidence: 0.7
```

Label prompt for concept edge pre:loop_control->increment_operators (loop_control -> increment_operators, prerequisite):
> The loop update i = i + 1 comes first; ++ (and +=) are then introduced as shorthand for that update.

Model's reply:
```
Label: not applied
Clauses: none
Confidence: 0.8
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| pre:loop_control->for_loop | confirmed | 0.85 | 0.7 | 0.59 | c3, c5, c6 | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| pre:loop_control->increment_operators | not applied |  |  | 0.0 |  |  |

#### array_initializer, misconceptions: 2 edges offered
Edges offered:
| edge |
|---|
| mis:array_initializer->ArrayBracketCountIsLength \| wrong rule: The number of brackets in an array type or initializer is the array's length. \| right rule: Brackets give the number of dimensions; the length is set at creation. |
| mis:array_initializer->ArrayInitializerContentsInBrackets \| wrong rule: Starting values go in square brackets, like int[] a = [v0, v1];. \| right rule: Starting values go in braces, like int[] a = {v0, v1};. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
mis:array_initializer->ArrayInitializerContentsInBrackets (0.60), mis:array_initializer->ArrayBracketCountIsLength (0.40)
```
Kept by pruning: mis:array_initializer->ArrayInitializerContentsInBrackets (0.60), mis:array_initializer->ArrayBracketCountIsLength (0.40)

Label prompt for the misconception / error edges (judged together). The model saw the program, the question, the numbered clauses, and these edges with their wrong rule and right rule:
| edge |
|---|
| mis:array_initializer->ArrayInitializerContentsInBrackets \| wrong rule: Starting values go in square brackets, like int[] a = [v0, v1];. \| right rule: Starting values go in braces, like int[] a = {v0, v1};. |
| mis:array_initializer->ArrayBracketCountIsLength \| wrong rule: The number of brackets in an array type or initializer is the array's length. \| right rule: Brackets give the number of dimensions; the length is set at creation. |
Model's reply:
```
mis:array_initializer->ArrayInitializerContentsInBrackets | not applied | clauses: none | confidence: 0.9
mis:array_initializer->ArrayBracketCountIsLength | correct | clauses: 1, 4, 6 | confidence: 0.6
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| mis:array_initializer->ArrayInitializerContentsInBrackets | not applied |  |  | 0.0 |  |  |
| mis:array_initializer->ArrayBracketCountIsLength | correct | 0.4 | 0.6 | 0.24 | c1, c4, c6 | It prints 8; so after 8 it never changes; because a[0] is already in max, and i < a.length stops at the last index without going past the end |

#### array_initializer, level ways: 14 edges offered
Edges offered:
| edge |
|---|
| lvl:array_initializer@L0#0 \| level L0 way everyday_reading: Folk meaning: in maths, braces {1, 2, 3} denote a set (unordered, no repeats) and brackets [1, 2, 3] a list, so novices write int[] a = [1, 2, 3] or expect {1, 1, 2} to have 2 elements. Java rule: braces enclose an ordered, comma-separated list whose count (repeats included) is the length. |
| lvl:array_initializer@L0#2 \| level L0 way inconsistent_trace: Points to LT: an array of length k+1 is created, then v0..vk are stored at indices 0..k in order. Inconsistent application: the trace puts the first value at index 1 for one initializer but at index 0 for another, or counts the length differently. (here mixing in: "initializer values go in [] instead of {}") |
| lvl:array_initializer@L1#0 \| level L1 way names_the_element: Identity: an array initializer is a brace-enclosed, comma-separated list of values that creates and fills an array in one step. |
| lvl:array_initializer@L1#1 \| level L1 way states_the_rule: Declarative: 'T[] a = {v0, ..., vk};' declares, creates (no new needed) and initializes an array of length k+1. For 2-D arrays each row is its own brace list. The bare form is legal only in a declaration; elsewhere write new T[]{...}. |
| lvl:array_initializer@L2#0 \| level L2 way line_by_line_trace: Sequencing: the array of length k+1 is created, the initializer expressions are evaluated left to right and stored in a[0], a[1], ..., a[k], and then the reference is assigned to a. |
| lvl:array_initializer@L2#1 \| level L2 way output_prediction: Result: int[] a = {1, 2, 3}; gives a.length == 3, a[0] == 1, a[2] == 3. String[] suit = {"Clubs", "Diamonds", "Hearts", "Spades"}; gives suit.length == 4. |
| lvl:array_initializer@L2#2 \| level L2 way one_step_execution: State transition: one execution creates one array holding the listed values and sets the variable to its reference. |
| lvl:array_initializer@L3#0 \| level L3 way relation_to_neighbour: An initializer implies array creation: it is shorthand for new T[k+1] followed by k+1 element assignments, so new is not written. |
| lvl:array_initializer@L3#1 \| level L3 way purpose_of_the_whole: Plan/role: build small fixed tables of constants known when the program is written (suits, ranks, month names), usually used as fixed-value lookup tables. |
| lvl:array_initializer@L4#0 \| level L4 way predict_a_change: Conservation: adding or removing a value changes the length. Code that uses a.length (e.g. rank.length) adapts, while code with a hard-coded size breaks. Reordering values changes which index holds which value. |
| lvl:array_initializer@L4#1 \| level L4 way transfer_to_a_new_program: Applicability: use an initializer when all values are known at compile time and the array is small. When the values must be computed at run time, create the array with new and fill it in a loop. |
| lvl:array_initializer@L4#2 \| level L4 way diagnose_an_error: rule broken: Initializer values are enclosed in braces. Kind: compile-time. Trigger class: brackets are used, as in int[] a = [1, 2, 3]; (illegal start of expression) |
| lvl:array_initializer@L4#3 \| level L4 way diagnose_an_error: rule broken: The bare {...} form is allowed only in a declaration. Kind: compile-time. Trigger class: a = {1, 2, 3}; used as a later assignment (array constants can only be used in initializers) |
| lvl:array_initializer@L4#4 \| level L4 way diagnose_an_error: rule broken: Each value must be assignable to the element type. Kind: compile-time. Trigger class: int[] a = {1, 2.5}; (incompatible types: possible lossy conversion from double to int) |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{lvl:array_initializer@L2#1 (Score: 0.5)}
{lvl:array_initializer@L2#0 (Score: 0.3)}
{lvl:array_initializer@L4#0 (Score: 0.2)}
```
Kept by pruning: lvl:array_initializer@L2#1 (0.50), lvl:array_initializer@L2#0 (0.30), lvl:array_initializer@L4#0 (0.20)

Label prompt for level way lvl:array_initializer@L2#1 (the model saw only the concept, the way's name 'output prediction' and its text; no level):
> Result: int[] a = {1, 2, 3}; gives a.length == 3, a[0] == 1, a[2] == 3. String[] suit = {"Clubs", "Diamonds", "Hearts", "Spades"}; gives suit.length == 4.

Model's reply:
```
Label: shown
Clauses: 2
Confidence: 0.6
```

Label prompt for level way lvl:array_initializer@L2#0 (the model saw only the concept, the way's name 'line by line trace' and its text; no level):
> Sequencing: the array of length k+1 is created, the initializer expressions are evaluated left to right and stored in a[0], a[1], ..., a[k], and then the reference is assigned to a.

Model's reply:
```
Label: not shown
Clauses: none
Confidence: 0.85
```

Label prompt for level way lvl:array_initializer@L4#0 (the model saw the concept, the way's name 'predict a change', its text, where the way stops and whether the words must be correct; no level):
> Conservation: adding or removing a value changes the length. Code that uses a.length (e.g. rank.length) adapts, while code with a hard-coded size breaks. Reordering values changes which index holds which value.
>
> Where this way stops: Re-tracing the changed code value by value is L2 on the new code. Adapting given code to a familiar variant may be only relational.

Model's reply:
```
Label: not shown
Clauses: none
Confidence: 0.75
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| lvl:array_initializer@L2#1 | shown | 0.5 | 0.6 | 0.3 | c2 | max starts as the first element, 3 |
| lvl:array_initializer@L2#0 | not applied |  |  | 0.0 |  |  |
| lvl:array_initializer@L4#0 | not applied |  |  | 0.0 |  |  |

#### control_flow, concept edges: 2 edges offered
Edges offered:
| edge |
|---|
| pre:control_flow->if_statement \| rule: An if changes the default top-to-bottom flow by running a block only when its condition is true. |
| pre:statement->control_flow \| rule: Control flow is the order in which statements run. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{pre:control_flow->if_statement (Score: 0.6)}
{pre:statement->control_flow (Score: 0.4)}
```
Kept by pruning: pre:control_flow->if_statement (0.60), pre:statement->control_flow (0.40)

Label prompt for concept edge pre:control_flow->if_statement (control_flow -> if_statement, prerequisite):
> An if changes the default top-to-bottom flow by running a block only when its condition is true.

Model's reply:
```
Label: confirmed
Clauses: 3, 4
Confidence: 0.9
```

Label prompt for concept edge pre:statement->control_flow (statement -> control_flow, prerequisite):
> Control flow is the order in which statements run.

Model's reply:
```
Label: confirmed
Clauses: 2, 3, 4
Confidence: 0.7
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| pre:control_flow->if_statement | confirmed | 0.6 | 0.9 | 0.54 | c3, c4 | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes |
| pre:statement->control_flow | confirmed | 0.4 | 0.7 | 0.28 | c2, c3, c4 | max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes |

#### for_loop, concept edges: 3 edges offered
Edges offered:
| edge |
|---|
| pre:for_loop->array_traversal \| rule: for (int i = 0; i < a.length; i++) gives i every valid index exactly once, in increasing order. |
| pre:for_loop->loop_body \| rule: The statements in braces after the for header are the loop body; they run once on every pass, between the test and the increment, exactly as in a while loop. |
| pre:for_loop->loop_scope \| rule: A variable declared in the for header exists only from its declaration to the end of the for statement's block. |
| pre:loop_control->for_loop \| rule: The for header is exactly the three control slots, and the body runs after the test and before the update on each pass. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{pre:for_loop->array_traversal (Score: 0.55)}
{pre:for_loop->loop_body (Score: 0.4)}
{pre:for_loop->loop_scope (Score: 0.05)}
```
Kept by pruning: pre:for_loop->array_traversal (0.55), pre:for_loop->loop_body (0.40), pre:for_loop->loop_scope (0.05)

Label prompt for concept edge pre:for_loop->array_traversal (for_loop -> array_traversal, prerequisite):
> for (int i = 0; i < a.length; i++) gives i every valid index exactly once, in increasing order.

Model's reply:
```
Label: confirmed
Clauses: 3, 5, 6
Confidence: 0.85
```

Label prompt for concept edge pre:for_loop->loop_body (for_loop -> loop_body, prerequisite):
> The statements in braces after the for header are the loop body; they run once on every pass, between the test and the increment, exactly as in a while loop.

Model's reply:
```
Label: confirmed
Clauses: 3, 4
Confidence: 0.8
```

Label prompt for concept edge pre:for_loop->loop_scope (for_loop -> loop_scope, prerequisite):
> A variable declared in the for header exists only from its declaration to the end of the for statement's block.

Model's reply:
```
Label: not applied
Clauses: none
Confidence: 0.85
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| pre:for_loop->array_traversal | confirmed | 0.55 | 0.85 | 0.47 | c3, c5, c6 | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| pre:for_loop->loop_body | confirmed | 0.4 | 0.8 | 0.32 | c3, c4 | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes |
| pre:for_loop->loop_scope | not applied |  |  | 0.0 |  |  |

**Kept on a path at this depth** (best N in tiers: held misconception / broken edge, then held error, then correct / confirmed / shown):

pre:indexing->array_traversal [confirmed, tier 2, 0.85], mis:array_bounds->OffByOneBound [correct, tier 2, 0.72], pre:loop_control->for_loop [confirmed, tier 2, 0.59]

**Clause coverage after this depth:**
| clause | text | covered by |
|---|---|---|
| c1 | It prints 8 | mis:control_flow->ProgramEndsAfterLoop |
| c2 | max starts as the first element, 3 | mis:indexing->ArrayIndexStartsAtOne |
| c3 | The loop then looks at every later element and, whenever one is bigger than max, max takes its value | err:array_traversal->EarlyReturnInLoop |
| c4 | so after 8 it never changes | pre:array_traversal->running_extreme |
| c5 | The loop starts at i = 1 | mis:array_traversal->IdiomOverridesCode |
| c6 | because a[0] is already in max, and i < a.length stops at the last index without going past the end | mis:array_traversal->IdiomOverridesCode |
| c7 | For any array, this code prints its largest element | err:array_traversal->EarlyReturnInLoop |

**Graph check, not yet read (the walk may not stop while these remain):** pre:array_declaration->array_initializer, pre:array_initializer->length_field

Figure 6 (the graph after depth 3): C:\Users\magnu\OneDrive\Desktop\ES_VIterbi_Personalized_Learning\results\viewer\MY08_figure06.png

## 4. Diagnosis (rules over the labelled graph, no model)
Root-cause walk: held on [], broken at [], prerequisites {'array_initializer': ['array_declaration'], 'indexing': ['array_initializer'], 'length_field': ['array_initializer'], 'running_extreme': ['array_traversal'], 'increment_operators': ['assignment', 'loop_control'], 'if_statement': ['boolean_expression', 'control_flow'], 'boolean_expression': ['comparison_operators'], 'array_declaration': ['data_structure'], 'data_structure': ['data_type'], 'comparison_operators': ['expression'], 'array_traversal': ['for_loop', 'indexing', 'length_field'], 'loop_body': ['for_loop'], 'loop_scope': ['for_loop'], 'array_bounds': ['indexing'], 'for_loop': ['loop_control'], 'loop_control': ['loop_variable'], 'control_flow': ['statement'], 'println': ['statement']}
- way lvl:indexing@L3#1 not counted: confidence 0.60 is not above 0.60
- way lvl:control_flow@L3#1 not counted: confidence 0.60 is not above 0.60
- way lvl:loop_variable@L3#0 not counted: confidence 0.60 is not above 0.60
- array_bounds: L3 via relation_to_neighbour "The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
- array_initializer: L2 via output_prediction "max starts as the first element, 3"
- array_traversal: L3 via relation_to_neighbour "max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
- control_flow: L2 via line_by_line_trace "max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
- for_loop: L3 via relation_to_neighbour "The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
- indexing: L3 via relation_to_neighbour "The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
- loop_control: L3 via relation_to_neighbour "The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
- loop_variable: L3 via purpose_of_the_whole "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end"

**Stop:** max depth at depth 3; prompts {'prune': 23, 'label': 48}, fresh model calls 1, cache hits 71

### Held misconceptions
(none)

### Broken concept edges
(none)

### Root cause: none

### Level per concept
| concept | level | way | misconception | source | quote | rule | also | note |
|---|---|---|---|---|---|---|---|---|
| array_bounds | L3 | relation_to_neighbour |  | level_way | The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |  |  |  |
| array_initializer | L2 | output_prediction |  | level_way | max starts as the first element, 3 |  |  |  |
| array_traversal | L3 | relation_to_neighbour |  | level_way | max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes; because a[0] is already in max, and i < a.length stops at the last index without going past the end |  | L3 purpose_of_the_whole, L3 relation_to_neighbour |  |
| control_flow | L2 | line_by_line_trace |  | level_way | max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |  | L2 output_prediction |  |
| for_loop | L3 | relation_to_neighbour |  | level_way | The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |  | L3 purpose_of_the_whole |  |
| indexing | L3 | relation_to_neighbour |  | level_way | The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |  | L2 output_prediction |  |
| loop_control | L3 | relation_to_neighbour |  | level_way | The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |  | L3 purpose_of_the_whole, L2 output_prediction |  |
| loop_variable | L3 | purpose_of_the_whole |  | level_way | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |  | L2 output_prediction |  |

Shown ways above L2 that do not count for the level:
| concept | edge | level | way | confidence | reason | quote |
|---|---|---|---|---|---|---|
| indexing | lvl:indexing@L3#1 | L3 | relation_to_neighbour | 0.6 | confidence 0.60 is not above 0.60 | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| control_flow | lvl:control_flow@L3#1 | L3 | relation_to_neighbour | 0.6 | confidence 0.60 is not above 0.60 | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| loop_variable | lvl:loop_variable@L3#0 | L3 | relation_to_neighbour | 0.6 | confidence 0.60 is not above 0.60 | The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |

### Overall level: L3

### The L4 check (after the overall level; this project's own step)

Base level (the rule of overall_level.py: a held mistake -> L0, otherwise the largest share): **L3**

The base level is L3, so the answer is checked once against the question. Scope of the question (what the code and the question contain): concepts array_bounds, array_declaration, array_initializer, array_traversal, assignment, block, boolean_expression, comparison_operators, control_flow, data_structure, data_type, declaration, expression, for_loop, identifier, if_statement, increment_operators, indexing, int, length_field, literal, loop_body, loop_control, loop_scope, loop_variable, primitive_type, print, println, running_extreme, standard_output, statement, variable; code elements `( ) ++ , . ; < = > System [ ] a for i if int length max out println { }`

Every L4 way of every component was put to the model in one question (beyond / within / not shown). A beyond label counts only with a confidence above the floor, on clauses that are not all clauses of a held misconception, and when the rules find something new in its clauses:
| concept | way | label | clauses | confidence | new thing (model) | new kinds (rules) | counts | why |
|---|---|---|---|---|---|---|---|---|
| array_bounds | predict a change | beyond | c6, c7 | 0.45 | the guard stays in bounds for an array of any size (but a[0] still throws on an empty array) |  | no | beyond, but confidence 0.45 is not above 0.60 |
| array_bounds | transfer to a new program | not shown |  | 0.85 |  |  | no | not shown |
| array_bounds | diagnose an error | not shown |  | 0.9 |  |  | no | not shown |
| array_bounds | diagnose an error | not shown |  | 0.75 |  |  | no | not shown |
| array_initializer | predict a change | beyond | c7 | 0.5 | other array contents and lengths give their largest element |  | no | beyond, but confidence 0.50 is not above 0.60 |
| array_initializer | transfer to a new program | not shown |  | 0.9 |  |  | no | not shown |
| array_initializer | diagnose an error | not shown |  | 0.95 |  |  | no | not shown |
| array_initializer | diagnose an error | not shown |  | 0.95 |  |  | no | not shown |
| array_initializer | diagnose an error | not shown |  | 0.95 |  |  | no | not shown |
| array_traversal | predict a change | within | c2, c3, c6 | 0.55 |  |  | no | within |
| array_traversal | diagnose an error | not shown |  | 0.9 |  |  | no | not shown |
| array_traversal | transfer to a new program | not shown |  | 0.8 |  |  | no | not shown |
| array_traversal | diagnose an error | not shown |  | 0.85 |  |  | no | not shown |
| array_traversal | diagnose an error | not shown |  | 0.75 |  |  | no | not shown |
| array_traversal | diagnose an error | not shown |  | 0.95 |  |  | no | not shown |
| control_flow | predict a change | not shown |  | 0.85 |  |  | no | not shown |
| control_flow | transfer to a new program | within | c1, c2, c3, c4 | 0.7 |  |  | no | within |
| control_flow | diagnose an error | not shown |  | 0.95 |  |  | no | not shown |
| control_flow | diagnose an error | not shown |  | 0.9 |  |  | no | not shown |
| for_loop | predict a change | not shown |  | 0.9 |  |  | no | not shown |
| for_loop | diagnose an error | not shown |  | 0.95 |  |  | no | not shown |
| for_loop | diagnose an error | not shown |  | 0.95 |  |  | no | not shown |
| for_loop | transfer to a new program | not shown |  | 0.9 |  |  | no | not shown |
| for_loop | diagnose an error | not shown |  | 0.95 |  |  | no | not shown |
| for_loop | diagnose an error | not shown |  | 0.8 |  |  | no | not shown |
| for_loop | diagnose an error | not shown |  | 0.95 |  |  | no | not shown |
| for_loop | diagnose an error | not shown |  | 0.95 |  |  | no | not shown |
| indexing | predict a change | not shown |  | 0.85 |  |  | no | not shown |
| indexing | transfer to a new program | not shown |  | 0.85 |  |  | no | not shown |
| indexing | diagnose an error | not shown |  | 0.85 |  |  | no | not shown |
| indexing | diagnose an error | not shown |  | 0.95 |  |  | no | not shown |
| indexing | diagnose an error | not shown |  | 0.95 |  |  | no | not shown |
| indexing | diagnose an error | not shown |  | 0.85 |  |  | no | not shown |
| loop_control | predict a change | not shown |  | 0.85 |  |  | no | not shown |
| loop_control | diagnose an error | not shown |  | 0.8 |  |  | no | not shown |
| loop_control | transfer to a new program | not shown |  | 0.9 |  |  | no | not shown |
| loop_control | diagnose an error | not shown |  | 0.95 |  |  | no | not shown |
| loop_control | diagnose an error | not shown |  | 0.95 |  |  | no | not shown |
| loop_variable | predict a change | not shown |  | 0.85 |  |  | no | not shown |
| loop_variable | transfer to a new program | not shown |  | 0.9 |  |  | no | not shown |
| loop_variable | diagnose an error | not shown |  | 0.95 |  |  | no | not shown |

**Final overall level: L3** (decided by: largest share)

Clause coverage (final):
| clause | covered by |
|---|---|
| It prints 8 | mis:control_flow->ProgramEndsAfterLoop |
| max starts as the first element, 3 | lvl:array_traversal@L3#6 |
| The loop then looks at every later element and, whenever one is bigger than max, max takes its value | err:array_traversal->EarlyReturnInLoop |
| so after 8 it never changes | lvl:array_traversal@L3#6 |
| The loop starts at i = 1 | mis:array_traversal->IdiomOverridesCode |
| because a[0] is already in max, and i < a.length stops at the last index without going past the end | mis:array_traversal->IdiomOverridesCode |
| For any array, this code prints its largest element | err:array_traversal->EarlyReturnInLoop |

Figure 7 (final picture): C:\Users\magnu\OneDrive\Desktop\ES_VIterbi_Personalized_Learning\results\viewer\MY08_figure07.png

## 5. Every labelled edge (the evidence list, kept or not)
| depth | source | edge | kind | label | prune_score | confidence | score | clauses | quote |
|---|---|---|---|---|---|---|---|---|---|
| 1 | array_traversal | mis:array_traversal->IdiomOverridesCode | misconception | correct | 0.4 | 0.9 | 0.36 | [5, 6] | The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| 1 | array_traversal | mis:array_traversal->OffByOneBound | misconception | correct | 0.35 | 0.9 | 0.315 | [6] | because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| 1 | array_traversal | err:array_traversal->EarlyReturnInLoop | error | correct | 0.25 | 0.6 | 0.15 | [3, 7] | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; For any array, this code prints its largest element |
| 1 | array_traversal | lvl:array_traversal@L3#6 | level | shown | 0.4 | 0.72 | 0.288 | [2, 3, 4, 6] | max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| 1 | array_traversal | lvl:array_traversal@L3#8 | level | shown | 0.3 | 0.85 | 0.255 | [2, 3, 7] | max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; For any array, this code prints its largest element |
| 1 | array_traversal | lvl:array_traversal@L3#2 | level | shown | 0.3 | 0.8 | 0.24 | [2, 5, 6] | max starts as the first element, 3; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| 1 | loop_control | mis:loop_control->OffByOneBound | misconception | correct | 0.45 | 0.9 | 0.405 | [6] | because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| 1 | loop_control | mis:loop_control->IdiomOverridesCode | misconception | correct | 0.35 | 0.85 | 0.2975 | [3, 5, 6] | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| 1 | loop_control | err:loop_control->WrongIterationCount | error | correct | 0.2 | 0.8 | 0.16 | [5, 6] | The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| 1 | loop_control | lvl:loop_control@L3#5 | level | shown | 0.45 | 0.72 | 0.324 | [5, 6] | The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| 1 | loop_control | lvl:loop_control@L3#6 | level | shown | 0.3 | 0.8 | 0.24 | [3, 5, 6, 7] | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end; For any array, this code prints its largest element |
| 1 | loop_control | lvl:loop_control@L2#1 | level | shown | 0.25 | 0.8 | 0.2 | [3, 5, 6] | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| 1 | indexing | mis:indexing->ArrayIndexStartsAtOne | misconception | correct | 0.4 | 0.92 | 0.368 | [2, 6] | max starts as the first element, 3; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| 1 | indexing | mis:indexing->ArrayRangeInclusive | misconception | correct | 0.35 | 0.85 | 0.2975 | [6] | because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| 1 | indexing | mis:indexing->IndexIsValue | misconception | correct | 0.25 | 0.8 | 0.2 | [2, 3, 6] | max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| 1 | indexing | lvl:indexing@L3#1 | level | shown | 0.4 | 0.6 | 0.24 | [3, 5, 6] | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| 1 | indexing | lvl:indexing@L3#6 | level | shown | 0.35 | 0.7 | 0.245 | [5, 6] | The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| 1 | indexing | lvl:indexing@L2#1 | level | shown | 0.25 | 0.7 | 0.175 | [2] | max starts as the first element, 3 |
| 2 | array_traversal | pre:array_traversal->running_extreme | prerequisite | confirmed | 0.45 | 0.85 | 0.3825 | [2, 3, 4, 7] | max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes; For any array, this code prints its largest element |
| 2 | array_traversal | pre:length_field->array_traversal | prerequisite | confirmed | 0.3 | 0.85 | 0.255 | [3, 5, 6] | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| 2 | array_traversal | pre:for_loop->array_traversal | prerequisite | confirmed | 0.25 | 0.85 | 0.2125 | [3, 5, 6] | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| 2 | loop_control | pre:loop_variable->loop_control | prerequisite | confirmed | 0.55 | 0.8 | 0.44 | [5, 6] | The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| 2 | loop_control | pre:loop_control->for_loop | prerequisite | confirmed | 0.4 | 0.7 | 0.28 | [3, 5, 6] | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| 2 | indexing | pre:array_initializer->indexing | prerequisite | confirmed | 0.5 | 0.85 | 0.425 | [2, 6] | max starts as the first element, 3; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| 2 | indexing | pre:indexing->array_bounds | prerequisite | confirmed | 0.5 | 0.9 | 0.45 | [6, 2] | because a[0] is already in max, and i < a.length stops at the last index without going past the end; max starts as the first element, 3 |
| 2 | control_flow | mis:control_flow->IfConditionWatched | misconception | correct | 0.4 | 0.7 | 0.28 | [3, 4] | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes |
| 2 | control_flow | mis:control_flow->ProgramEndsAfterLoop | misconception | correct | 0.35 | 0.8 | 0.28 | [1] | It prints 8 |
| 2 | control_flow | lvl:control_flow@L2#0 | level | shown | 0.45 | 0.7 | 0.315 | [2, 3, 4, 5, 6] | max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| 2 | control_flow | lvl:control_flow@L2#1 | level | shown | 0.3 | 0.85 | 0.255 | [1, 2, 3, 4] | It prints 8; max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes |
| 2 | control_flow | lvl:control_flow@L3#1 | level | shown | 0.25 | 0.6 | 0.15 | [3, 4, 6] | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| 2 | loop_variable | mis:loop_variable->LoopOutputSameEachPass | misconception | correct | 0.45 | 0.75 | 0.3375 | [3, 4] | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes |
| 2 | loop_variable | mis:loop_variable->LoopVariableLimitsValues | misconception | correct | 0.3 | 0.6 | 0.18 | [1, 3] | It prints 8; The loop then looks at every later element and, whenever one is bigger than max, max takes its value |
| 2 | loop_variable | mis:loop_variable->ForInitRepeats | misconception | correct | 0.25 | 0.7 | 0.175 | [3, 5] | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1 |
| 2 | loop_variable | lvl:loop_variable@L3#0 | level | shown | 0.4 | 0.6 | 0.24 | [5, 6] | The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| 2 | loop_variable | lvl:loop_variable@L3#2 | level | shown | 0.35 | 0.7 | 0.245 | [3, 5, 6] | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| 2 | loop_variable | lvl:loop_variable@L2#1 | level | shown | 0.25 | 0.7 | 0.175 | [5, 6] | The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| 2 | for_loop | mis:for_loop->IdiomOverridesCode | misconception | correct | 0.45 | 0.85 | 0.3825 | [5, 6] | The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| 2 | for_loop | err:for_loop->WrongIterationCount | error | correct | 0.35 | 0.8 | 0.28 | [3, 6] | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| 2 | for_loop | mis:for_loop->ForIsConditional | misconception | correct | 0.2 | 0.85 | 0.17 | [3] | The loop then looks at every later element and, whenever one is bigger than max, max takes its value |
| 2 | for_loop | lvl:for_loop@L3#2 | level | shown | 0.5 | 0.8 | 0.4 | [5, 6] | The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| 2 | for_loop | lvl:for_loop@L3#8 | level | shown | 0.25 | 0.8 | 0.2 | [3, 7] | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; For any array, this code prints its largest element |
| 3 | array_bounds | mis:array_bounds->OffByOneBound | misconception | correct | 0.85 | 0.85 | 0.7225 | [6] | because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| 3 | array_bounds | lvl:array_bounds@L3#0 | level | shown | 0.4 | 0.72 | 0.288 | [5, 6] | The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| 3 | indexing | pre:indexing->array_traversal | prerequisite | confirmed | 1.0 | 0.85 | 0.85 | [3, 5, 6] | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| 3 | loop_control | pre:loop_control->for_loop | prerequisite | confirmed | 0.85 | 0.7 | 0.595 | [3, 5, 6] | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| 3 | array_initializer | mis:array_initializer->ArrayBracketCountIsLength | misconception | correct | 0.4 | 0.6 | 0.24 | [1, 4, 6] | It prints 8; so after 8 it never changes; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| 3 | array_initializer | lvl:array_initializer@L2#1 | level | shown | 0.5 | 0.6 | 0.3 | [2] | max starts as the first element, 3 |
| 3 | control_flow | pre:control_flow->if_statement | prerequisite | confirmed | 0.6 | 0.9 | 0.54 | [3, 4] | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes |
| 3 | control_flow | pre:statement->control_flow | prerequisite | confirmed | 0.4 | 0.7 | 0.28 | [2, 3, 4] | max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes |
| 3 | for_loop | pre:for_loop->array_traversal | prerequisite | confirmed | 0.55 | 0.85 | 0.4675 | [3, 5, 6] | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end |
| 3 | for_loop | pre:for_loop->loop_body | prerequisite | confirmed | 0.4 | 0.8 | 0.32 | [3, 4] | The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes |

## 6. The paths (what the keep step kept, depth by depth)
| depth | source | edge | kind | label | score | clauses |
|---|---|---|---|---|---|---|
| 1 | loop_control | mis:loop_control->OffByOneBound | misconception | correct | 0.405 | [6] |
| 1 | indexing | mis:indexing->ArrayIndexStartsAtOne | misconception | correct | 0.368 | [2, 6] |
| 1 | array_traversal | mis:array_traversal->IdiomOverridesCode | misconception | correct | 0.36 | [5, 6] |
| 2 | indexing | pre:indexing->array_bounds | prerequisite | confirmed | 0.45 | [6, 2] |
| 2 | loop_control | pre:loop_variable->loop_control | prerequisite | confirmed | 0.44 | [5, 6] |
| 2 | indexing | pre:array_initializer->indexing | prerequisite | confirmed | 0.425 | [2, 6] |
| 3 | indexing | pre:indexing->array_traversal | prerequisite | confirmed | 0.85 | [3, 5, 6] |
| 3 | array_bounds | mis:array_bounds->OffByOneBound | misconception | correct | 0.7225 | [6] |
| 3 | loop_control | pre:loop_control->for_loop | prerequisite | confirmed | 0.595 | [3, 5, 6] |

## 7. Raw traversal log
```
clauses: It prints 8 | max starts as the first element, 3 | The loop then looks at every later element and, whenever one is bigger than max, max takes its value | so after 8 it never changes | The loop starts at i = 1 | because a[0] is already in max, and i < a.length stops at the last index without going past the end | For any array, this code prints its largest element
start: generic concepts whose tagging text occurs in the answer: assignment, expression
start: BM25 of the answer against each tagged concept: array_traversal 46.61 (hits 2), loop_control 38.11 (hits 1), indexing 37.79 (hits 1), for_loop 36.11 (hits 1), array_declaration 33.42 (hits 1), loop_body 32.77 (hits 1), control_flow 31.77 (hits 1), if_statement 28.17 (hits 1), loop_variable 26.10 (hits 1), length_field 25.69 (hits 1), increment_operators 24.19 (hits 1), array_initializer 22.58 (hits 1), assignment 22.57 (hits 1), array_bounds 22.56 (hits 1), loop_scope 20.39 (hits 1), println 17.42 (hits 1), boolean_expression 16.83 (hits 2), expression 15.15 (hits 2), comparison_operators 13.67 (hits 1), running_extreme 12.94 (hits 2), data_structure 5.62 (hits 1)
start: chosen array_traversal, loop_control, indexing
start concepts (3): array_traversal, loop_control, indexing
--- depth 1: current concepts ['array_traversal', 'loop_control', 'indexing']
  array_traversal (misconceptions): 6 candidates -> kept mis:array_traversal->IdiomOverridesCode (0.40), mis:array_traversal->OffByOneBound (0.35), err:array_traversal->EarlyReturnInLoop (0.25)
    mis:array_traversal->IdiomOverridesCode -> correct (0.36) "The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
    mis:array_traversal->OffByOneBound -> correct (0.32) "because a[0] is already in max, and i < a.length stops at the last index without going past the end"
    err:array_traversal->EarlyReturnInLoop -> correct (0.15) "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; For any array, this code prints its largest element"
  array_traversal (level ways): 22 candidates -> kept lvl:array_traversal@L3#6 (0.40), lvl:array_traversal@L3#8 (0.30), lvl:array_traversal@L3#2 (0.30)
    lvl:array_traversal@L3#6 -> shown (0.29) "max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
    lvl:array_traversal@L3#8 -> shown (0.26) "max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; For any array, this code prints its largest element"
    lvl:array_traversal@L3#2 -> shown (0.24) "max starts as the first element, 3; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
  loop_control (misconceptions): 11 candidates -> kept mis:loop_control->OffByOneBound (0.45), mis:loop_control->IdiomOverridesCode (0.35), err:loop_control->WrongIterationCount (0.20)
    mis:loop_control->OffByOneBound -> correct (0.41) "because a[0] is already in max, and i < a.length stops at the last index without going past the end"
    mis:loop_control->IdiomOverridesCode -> correct (0.30) "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
    err:loop_control->WrongIterationCount -> correct (0.16) "The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
  loop_control (level ways): 19 candidates -> kept lvl:loop_control@L3#5 (0.45), lvl:loop_control@L3#6 (0.30), lvl:loop_control@L2#1 (0.25)
    lvl:loop_control@L3#5 -> shown (0.32) "The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
    lvl:loop_control@L3#6 -> shown (0.24) "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end; For any array, this code prints its largest element"
    lvl:loop_control@L2#1 -> shown (0.20) "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
  indexing (misconceptions): 8 candidates -> kept mis:indexing->ArrayIndexStartsAtOne (0.40), mis:indexing->ArrayRangeInclusive (0.35), mis:indexing->IndexIsValue (0.25)
    mis:indexing->ArrayIndexStartsAtOne -> correct (0.37) "max starts as the first element, 3; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
    mis:indexing->ArrayRangeInclusive -> correct (0.30) "because a[0] is already in max, and i < a.length stops at the last index without going past the end"
    mis:indexing->IndexIsValue -> correct (0.20) "max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
  indexing (level ways): 21 candidates -> kept lvl:indexing@L3#1 (0.40), lvl:indexing@L3#6 (0.35), lvl:indexing@L2#1 (0.25)
    lvl:indexing@L3#1 -> shown (0.24) "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
    lvl:indexing@L3#6 -> shown (0.24) "The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
    lvl:indexing@L2#1 -> shown (0.17) "max starts as the first element, 3"
  kept: mis:loop_control->OffByOneBound [correct, tier 2, 0.41], mis:indexing->ArrayIndexStartsAtOne [correct, tier 2, 0.37], mis:array_traversal->IdiomOverridesCode [correct, tier 2, 0.36]
  clause coverage: c1 uncovered; c2 <- mis:indexing->ArrayIndexStartsAtOne; c3 <- err:array_traversal->EarlyReturnInLoop; c4 uncovered; c5 <- mis:array_traversal->IdiomOverridesCode; c6 <- mis:array_traversal->IdiomOverridesCode; c7 <- err:array_traversal->EarlyReturnInLoop
  uncovered clauses bring in: control_flow (6.13), loop_variable (5.30), for_loop (5.28)
  not yet read: own edges of control_flow, own edges of for_loop, own edges of loop_variable, pre:array_initializer->indexing, pre:array_traversal->running_extreme, pre:for_loop->array_traversal, pre:indexing->array_bounds, pre:indexing->array_traversal, pre:length_field->array_traversal, pre:loop_control->for_loop, pre:loop_control->increment_operators, pre:loop_variable->loop_control
--- depth 2: current concepts ['array_traversal', 'loop_control', 'indexing', 'control_flow', 'loop_variable', 'for_loop']
  array_traversal (concept edges): 4 candidates -> kept pre:array_traversal->running_extreme (0.45), pre:length_field->array_traversal (0.30), pre:for_loop->array_traversal (0.25)
    pre:array_traversal->running_extreme -> confirmed (0.38) "max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes; For any array, this code prints its largest element"
    pre:length_field->array_traversal -> confirmed (0.26) "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
    pre:for_loop->array_traversal -> confirmed (0.21) "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
  loop_control (concept edges): 3 candidates -> kept pre:loop_variable->loop_control (0.55), pre:loop_control->for_loop (0.40), pre:loop_control->increment_operators (0.05)
    pre:loop_variable->loop_control -> confirmed (0.44) "The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
    pre:loop_control->for_loop -> confirmed (0.28) "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
    pre:loop_control->increment_operators -> not applied (0.00) ""
  indexing (concept edges): 2 candidates -> kept pre:array_initializer->indexing (0.50), pre:indexing->array_bounds (0.50)
    pre:array_initializer->indexing -> confirmed (0.42) "max starts as the first element, 3; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
    pre:indexing->array_bounds -> confirmed (0.45) "because a[0] is already in max, and i < a.length stops at the last index without going past the end; max starts as the first element, 3"
  control_flow (misconceptions): 11 candidates -> kept mis:control_flow->IfConditionWatched (0.40), mis:control_flow->ProgramEndsAfterLoop (0.35), mis:control_flow->ProgramLooksAhead (0.25)
    mis:control_flow->IfConditionWatched -> correct (0.28) "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes"
    mis:control_flow->ProgramEndsAfterLoop -> correct (0.28) "It prints 8"
    mis:control_flow->ProgramLooksAhead -> not applied (0.00) ""
  control_flow (level ways): 15 candidates -> kept lvl:control_flow@L2#0 (0.45), lvl:control_flow@L2#1 (0.30), lvl:control_flow@L3#1 (0.25)
    lvl:control_flow@L2#0 -> shown (0.32) "max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
    lvl:control_flow@L2#1 -> shown (0.26) "It prints 8; max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes"
    lvl:control_flow@L3#1 -> shown (0.15) "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
  loop_variable (misconceptions): 7 candidates -> kept mis:loop_variable->LoopOutputSameEachPass (0.45), mis:loop_variable->LoopVariableLimitsValues (0.30), mis:loop_variable->ForInitRepeats (0.25)
    mis:loop_variable->LoopOutputSameEachPass -> correct (0.34) "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes"
    mis:loop_variable->LoopVariableLimitsValues -> correct (0.18) "It prints 8; The loop then looks at every later element and, whenever one is bigger than max, max takes its value"
    mis:loop_variable->ForInitRepeats -> correct (0.17) "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1"
  loop_variable (level ways): 13 candidates -> kept lvl:loop_variable@L3#0 (0.40), lvl:loop_variable@L3#2 (0.35), lvl:loop_variable@L2#1 (0.25)
    lvl:loop_variable@L3#0 -> shown (0.24) "The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
    lvl:loop_variable@L3#2 -> shown (0.24) "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
    lvl:loop_variable@L2#1 -> shown (0.17) "The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
  for_loop (misconceptions): 20 candidates -> kept mis:for_loop->IdiomOverridesCode (0.45), err:for_loop->WrongIterationCount (0.35), mis:for_loop->ForIsConditional (0.20)
    mis:for_loop->IdiomOverridesCode -> correct (0.38) "The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
    err:for_loop->WrongIterationCount -> correct (0.28) "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
    mis:for_loop->ForIsConditional -> correct (0.17) "The loop then looks at every later element and, whenever one is bigger than max, max takes its value"
  for_loop (level ways): 24 candidates -> kept lvl:for_loop@L3#2 (0.50), lvl:for_loop@L4#5 (0.25), lvl:for_loop@L3#8 (0.25)
    lvl:for_loop@L3#2 -> shown (0.40) "The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
    lvl:for_loop@L4#5 -> not applied (0.00) ""
    lvl:for_loop@L3#8 -> shown (0.20) "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; For any array, this code prints its largest element"
  kept: pre:indexing->array_bounds [confirmed, tier 2, 0.45], pre:loop_variable->loop_control [confirmed, tier 2, 0.44], pre:array_initializer->indexing [confirmed, tier 2, 0.42]
  reached across pre:indexing->array_bounds, entered next: array_bounds
  reached across pre:array_initializer->indexing, entered next: array_initializer
  clause coverage: c1 <- mis:control_flow->ProgramEndsAfterLoop; c2 <- mis:indexing->ArrayIndexStartsAtOne; c3 <- err:array_traversal->EarlyReturnInLoop; c4 <- pre:array_traversal->running_extreme; c5 <- mis:array_traversal->IdiomOverridesCode; c6 <- mis:array_traversal->IdiomOverridesCode; c7 <- err:array_traversal->EarlyReturnInLoop
  not yet read: own edges of array_bounds, own edges of array_initializer, pre:control_flow->if_statement, pre:for_loop->loop_body, pre:for_loop->loop_scope, pre:statement->control_flow
--- depth 3: current concepts ['array_bounds', 'indexing', 'loop_variable', 'loop_control', 'array_initializer', 'control_flow', 'for_loop']
  array_bounds (misconceptions): 2 candidates -> kept mis:array_bounds->OffByOneBound (0.85), mis:array_bounds->OutOfBoundsElementsAreNull (0.15)
    mis:array_bounds->OffByOneBound -> correct (0.72) "because a[0] is already in max, and i < a.length stops at the last index without going past the end"
    mis:array_bounds->OutOfBoundsElementsAreNull -> not applied (0.00) ""
  array_bounds (level ways): 14 candidates -> kept lvl:array_bounds@L3#0 (0.40), lvl:array_bounds@L4#0 (0.35), lvl:array_bounds@L3#1 (0.25)
    lvl:array_bounds@L3#0 -> shown (0.29) "The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
    lvl:array_bounds@L4#0 -> not applied (0.00) ""
    lvl:array_bounds@L3#1 -> not applied (0.00) ""
  indexing (concept edges): 1 candidates -> kept pre:indexing->array_traversal (1.00)
    pre:indexing->array_traversal -> confirmed (0.85) "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
  loop_control (concept edges): 2 candidates -> kept pre:loop_control->for_loop (0.85), pre:loop_control->increment_operators (0.15)
    pre:loop_control->for_loop -> confirmed (0.59) "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
    pre:loop_control->increment_operators -> not applied (0.00) ""
  array_initializer (misconceptions): 2 candidates -> kept mis:array_initializer->ArrayInitializerContentsInBrackets (0.60), mis:array_initializer->ArrayBracketCountIsLength (0.40)
    mis:array_initializer->ArrayInitializerContentsInBrackets -> not applied (0.00) ""
    mis:array_initializer->ArrayBracketCountIsLength -> correct (0.24) "It prints 8; so after 8 it never changes; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
  array_initializer (level ways): 14 candidates -> kept lvl:array_initializer@L2#1 (0.50), lvl:array_initializer@L2#0 (0.30), lvl:array_initializer@L4#0 (0.20)
    lvl:array_initializer@L2#1 -> shown (0.30) "max starts as the first element, 3"
    lvl:array_initializer@L2#0 -> not applied (0.00) ""
    lvl:array_initializer@L4#0 -> not applied (0.00) ""
  control_flow (concept edges): 2 candidates -> kept pre:control_flow->if_statement (0.60), pre:statement->control_flow (0.40)
    pre:control_flow->if_statement -> confirmed (0.54) "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes"
    pre:statement->control_flow -> confirmed (0.28) "max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes"
  for_loop (concept edges): 3 candidates -> kept pre:for_loop->array_traversal (0.55), pre:for_loop->loop_body (0.40), pre:for_loop->loop_scope (0.05)
    pre:for_loop->array_traversal -> confirmed (0.47) "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
    pre:for_loop->loop_body -> confirmed (0.32) "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes"
    pre:for_loop->loop_scope -> not applied (0.00) ""
  kept: pre:indexing->array_traversal [confirmed, tier 2, 0.85], mis:array_bounds->OffByOneBound [correct, tier 2, 0.72], pre:loop_control->for_loop [confirmed, tier 2, 0.59]
  clause coverage: c1 <- mis:control_flow->ProgramEndsAfterLoop; c2 <- mis:indexing->ArrayIndexStartsAtOne; c3 <- err:array_traversal->EarlyReturnInLoop; c4 <- pre:array_traversal->running_extreme; c5 <- mis:array_traversal->IdiomOverridesCode; c6 <- mis:array_traversal->IdiomOverridesCode; c7 <- err:array_traversal->EarlyReturnInLoop
  not yet read: pre:array_declaration->array_initializer, pre:array_initializer->length_field
  root-cause walk: held on [], broken at [], prerequisites {'array_initializer': ['array_declaration'], 'indexing': ['array_initializer'], 'length_field': ['array_initializer'], 'running_extreme': ['array_traversal'], 'increment_operators': ['assignment', 'loop_control'], 'if_statement': ['boolean_expression', 'control_flow'], 'boolean_expression': ['comparison_operators'], 'array_declaration': ['data_structure'], 'data_structure': ['data_type'], 'comparison_operators': ['expression'], 'array_traversal': ['for_loop', 'indexing', 'length_field'], 'loop_body': ['for_loop'], 'loop_scope': ['for_loop'], 'array_bounds': ['indexing'], 'for_loop': ['loop_control'], 'loop_control': ['loop_variable'], 'control_flow': ['statement'], 'println': ['statement']}
  level way lvl:indexing@L3#1 not counted: confidence 0.60 is not above 0.60
  level way lvl:control_flow@L3#1 not counted: confidence 0.60 is not above 0.60
  level way lvl:loop_variable@L3#0 not counted: confidence 0.60 is not above 0.60
  level array_bounds: L3 via relation_to_neighbour "The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
  level array_initializer: L2 via output_prediction "max starts as the first element, 3"
  level array_traversal: L3 via relation_to_neighbour "max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
  level control_flow: L2 via line_by_line_trace "max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
  level for_loop: L3 via relation_to_neighbour "The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
  level indexing: L3 via relation_to_neighbour "The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
  level loop_control: L3 via relation_to_neighbour "The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
  level loop_variable: L3 via purpose_of_the_whole "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end"
```

## 8. Full diagnosis JSON
```json
{
 "scenario": "MY08",
 "settings": {
  "width": 3,
  "depth": 3,
  "prune_tools": "llm",
  "model": "claude-opus-5-5",
  "backend": "claude-cli",
  "rule_fixes": true,
  "level_v2": true,
  "l4_after_l3": true,
  "l4_as_l3": true
 },
 "clauses": [
  "It prints 8",
  "max starts as the first element, 3",
  "The loop then looks at every later element and, whenever one is bigger than max, max takes its value",
  "so after 8 it never changes",
  "The loop starts at i = 1",
  "because a[0] is already in max, and i < a.length stops at the last index without going past the end",
  "For any array, this code prints its largest element"
 ],
 "start_concepts": [
  "array_traversal",
  "loop_control",
  "indexing"
 ],
 "held_misconceptions": [],
 "error_evidence": [],
 "shadowed": [],
 "broken_edges": [],
 "root_cause": null,
 "levels": {
  "array_bounds": {
   "level": "L3",
   "way": "relation_to_neighbour",
   "quote": "The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "edge": "lvl:array_bounds@L3#0",
   "source": "level_way",
   "also_shown": []
  },
  "array_initializer": {
   "level": "L2",
   "way": "output_prediction",
   "quote": "max starts as the first element, 3",
   "edge": "lvl:array_initializer@L2#1",
   "source": "level_way",
   "also_shown": []
  },
  "array_traversal": {
   "level": "L3",
   "way": "relation_to_neighbour",
   "quote": "max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "edge": "lvl:array_traversal@L3#6",
   "source": "level_way",
   "also_shown": [
    "L3 purpose_of_the_whole",
    "L3 relation_to_neighbour"
   ]
  },
  "control_flow": {
   "level": "L2",
   "way": "line_by_line_trace",
   "quote": "max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "edge": "lvl:control_flow@L2#0",
   "source": "level_way",
   "also_shown": [
    "L2 output_prediction"
   ]
  },
  "for_loop": {
   "level": "L3",
   "way": "relation_to_neighbour",
   "quote": "The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "edge": "lvl:for_loop@L3#2",
   "source": "level_way",
   "also_shown": [
    "L3 purpose_of_the_whole"
   ]
  },
  "indexing": {
   "level": "L3",
   "way": "relation_to_neighbour",
   "quote": "The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "edge": "lvl:indexing@L3#6",
   "source": "level_way",
   "also_shown": [
    "L2 output_prediction"
   ]
  },
  "loop_control": {
   "level": "L3",
   "way": "relation_to_neighbour",
   "quote": "The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "edge": "lvl:loop_control@L3#5",
   "source": "level_way",
   "also_shown": [
    "L3 purpose_of_the_whole",
    "L2 output_prediction"
   ]
  },
  "loop_variable": {
   "level": "L3",
   "way": "purpose_of_the_whole",
   "quote": "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "edge": "lvl:loop_variable@L3#2",
   "source": "level_way",
   "also_shown": [
    "L2 output_prediction"
   ]
  }
 },
 "overall_level": "L3",
 "paths": [
  {
   "depth": 1,
   "source": "loop_control",
   "edge": "mis:loop_control->OffByOneBound",
   "target": "OffByOneBound",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    6
   ],
   "quote": "because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.9,
   "prune_score": 0.45,
   "score": 0.405,
   "logic": "i < n and i <= n mean the same, so the loop runs until i equals n and the last pass can use a[n].",
   "twin_logic": "for (i = 0; i < n; i++) runs n times with i going up to n - 1; with <= it runs n + 1 times and reaches i = n.",
   "role": "primary"
  },
  {
   "depth": 1,
   "source": "indexing",
   "edge": "mis:indexing->ArrayIndexStartsAtOne",
   "target": "ArrayIndexStartsAtOne",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    2,
    6
   ],
   "quote": "max starts as the first element, 3; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.92,
   "prune_score": 0.4,
   "score": 0.368,
   "logic": "The first element of a is a[1].",
   "twin_logic": "Numbering begins with 0; the first element is a[0].",
   "role": "primary"
  },
  {
   "depth": 1,
   "source": "array_traversal",
   "edge": "mis:array_traversal->IdiomOverridesCode",
   "target": "IdiomOverridesCode",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    5,
    6
   ],
   "quote": "The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.9,
   "prune_score": 0.4,
   "score": 0.36,
   "logic": "An array loop processes the whole array from index 0 to length-1 and increments its index at the end of the body, whatever the code says.",
   "twin_logic": "The loop visits exactly the indices that its initialisation, guard and update produce, in the order in which its statements are written.",
   "role": "primary"
  },
  {
   "depth": 2,
   "source": "indexing",
   "edge": "pre:indexing->array_bounds",
   "target": "array_bounds",
   "kind": "prerequisite",
   "label": "confirmed",
   "clauses": [
    6,
    2
   ],
   "quote": "because a[0] is already in max, and i < a.length stops at the last index without going past the end; max starts as the first element, 3",
   "confidence": 0.9,
   "prune_score": 0.5,
   "score": 0.45,
   "logic": "Valid indexes run from 0 to a.length - 1; any other index throws an exception when it is used.",
   "twin_logic": null
  },
  {
   "depth": 2,
   "source": "loop_control",
   "edge": "pre:loop_variable->loop_control",
   "target": "loop_variable",
   "kind": "prerequisite",
   "label": "confirmed",
   "clauses": [
    5,
    6
   ],
   "quote": "The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.8,
   "prune_score": 0.55,
   "score": 0.44,
   "logic": "The init, condition and update all act on the loop variable: the init sets it, the condition tests it, the update changes it.",
   "twin_logic": null
  },
  {
   "depth": 2,
   "source": "indexing",
   "edge": "pre:array_initializer->indexing",
   "target": "array_initializer",
   "kind": "prerequisite",
   "label": "confirmed",
   "clauses": [
    2,
    6
   ],
   "quote": "max starts as the first element, 3; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.85,
   "prune_score": 0.5,
   "score": 0.425,
   "logic": "The values listed in braces are stored at indices 0, 1, 2, ... in order, and a[i] reads the value at index i.",
   "twin_logic": null
  },
  {
   "depth": 3,
   "source": "indexing",
   "edge": "pre:indexing->array_traversal",
   "target": "array_traversal",
   "kind": "prerequisite",
   "label": "confirmed",
   "clauses": [
    3,
    5,
    6
   ],
   "quote": "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.85,
   "prune_score": 1.0,
   "score": 0.85,
   "logic": "A traversal uses the loop variable i as the index, so a[i] reaches a different element on each pass.",
   "twin_logic": null
  },
  {
   "depth": 3,
   "source": "array_bounds",
   "edge": "mis:array_bounds->OffByOneBound",
   "target": "OffByOneBound",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    6
   ],
   "quote": "because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.85,
   "prune_score": 0.85,
   "score": 0.7225,
   "logic": "< vs <= and 0..n vs 0..n-1 are interchangeable",
   "twin_logic": "for (i = 0; i < n; i++) runs n times with i going up to n - 1; with <= it runs n + 1 times and reaches i = n.",
   "role": "context"
  },
  {
   "depth": 3,
   "source": "loop_control",
   "edge": "pre:loop_control->for_loop",
   "target": "for_loop",
   "kind": "prerequisite",
   "label": "confirmed",
   "clauses": [
    3,
    5,
    6
   ],
   "quote": "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.7,
   "prune_score": 0.85,
   "score": 0.595,
   "logic": "The for header is exactly the three control slots, and the body runs after the test and before the update on each pass.",
   "twin_logic": null
  }
 ],
 "evidence": [
  {
   "depth": 1,
   "source": "array_traversal",
   "edge": "mis:array_traversal->IdiomOverridesCode",
   "target": "IdiomOverridesCode",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    5,
    6
   ],
   "quote": "The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.9,
   "prune_score": 0.4,
   "score": 0.36,
   "logic": "An array loop processes the whole array from index 0 to length-1 and increments its index at the end of the body, whatever the code says.",
   "twin_logic": "The loop visits exactly the indices that its initialisation, guard and update produce, in the order in which its statements are written.",
   "role": "primary"
  },
  {
   "depth": 1,
   "source": "array_traversal",
   "edge": "mis:array_traversal->OffByOneBound",
   "target": "OffByOneBound",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    6
   ],
   "quote": "because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.9,
   "prune_score": 0.35,
   "score": 0.315,
   "logic": "< vs <= and 0..n vs 0..n-1 are interchangeable",
   "twin_logic": "for (i = 0; i < n; i++) runs n times with i going up to n - 1; with <= it runs n + 1 times and reaches i = n.",
   "role": "context"
  },
  {
   "depth": 1,
   "source": "array_traversal",
   "edge": "err:array_traversal->EarlyReturnInLoop",
   "target": "EarlyReturnInLoop",
   "kind": "error",
   "label": "correct",
   "clauses": [
    3,
    7
   ],
   "quote": "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; For any array, this code prints its largest element",
   "confidence": 0.6,
   "prune_score": 0.25,
   "score": 0.15,
   "logic": "Leaves a traversal loop with return before every element has been processed.",
   "twin_logic": "A result that depends on all elements is known only after the loop ends.",
   "role": "primary"
  },
  {
   "depth": 1,
   "source": "array_traversal",
   "edge": "lvl:array_traversal@L3#6",
   "target": "array_traversal@L3",
   "kind": "level",
   "label": "shown",
   "clauses": [
    2,
    3,
    4,
    6
   ],
   "quote": "max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.72,
   "prune_score": 0.4,
   "score": 0.288,
   "logic": "The running maximum is found in one traversal that keeps the largest value seen so far, starting from Double.NEGATIVE_INFINITY.",
   "twin_logic": null,
   "level": "L3",
   "way": "relation_to_neighbour"
  },
  {
   "depth": 1,
   "source": "array_traversal",
   "edge": "lvl:array_traversal@L3#8",
   "target": "array_traversal@L3",
   "kind": "level",
   "label": "shown",
   "clauses": [
    2,
    3,
    7
   ],
   "quote": "max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; For any array, this code prints its largest element",
   "confidence": 0.85,
   "prune_score": 0.3,
   "score": 0.255,
   "logic": "Plan/role: the index is a stepper, and the loop carries out a Soloway-style plan (accumulate/sum with a gatherer, count, search, find the extreme, copy) once for each element.",
   "twin_logic": null,
   "level": "L3",
   "way": "purpose_of_the_whole"
  },
  {
   "depth": 1,
   "source": "array_traversal",
   "edge": "lvl:array_traversal@L3#2",
   "target": "array_traversal@L3",
   "kind": "level",
   "label": "shown",
   "clauses": [
    2,
    5,
    6
   ],
   "quote": "max starts as the first element, 3; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.8,
   "prune_score": 0.3,
   "score": 0.24,
   "logic": "for (int i = 0; i < a.length; i++) gives i every valid index exactly once, in increasing order; the bound must be < a.length, not <=.",
   "twin_logic": null,
   "level": "L3",
   "way": "relation_to_neighbour"
  },
  {
   "depth": 1,
   "source": "loop_control",
   "edge": "mis:loop_control->OffByOneBound",
   "target": "OffByOneBound",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    6
   ],
   "quote": "because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.9,
   "prune_score": 0.45,
   "score": 0.405,
   "logic": "i < n and i <= n mean the same, so the loop runs until i equals n and the last pass can use a[n].",
   "twin_logic": "for (i = 0; i < n; i++) runs n times with i going up to n - 1; with <= it runs n + 1 times and reaches i = n.",
   "role": "primary"
  },
  {
   "depth": 1,
   "source": "loop_control",
   "edge": "mis:loop_control->IdiomOverridesCode",
   "target": "IdiomOverridesCode",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    3,
    5,
    6
   ],
   "quote": "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.85,
   "prune_score": 0.35,
   "score": 0.2975,
   "logic": "An array loop processes the whole array from index 0 to length-1 and increments its index at the end of the body, whatever the code says.",
   "twin_logic": "The loop visits exactly the indices that its initialisation, guard and update produce, in the order in which its statements are written.",
   "role": "context"
  },
  {
   "depth": 1,
   "source": "loop_control",
   "edge": "err:loop_control->WrongIterationCount",
   "target": "WrongIterationCount",
   "kind": "error",
   "label": "correct",
   "clauses": [
    5,
    6
   ],
   "quote": "The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.8,
   "prune_score": 0.2,
   "score": 0.16,
   "logic": "Updates the loop counter so that the loop runs the wrong number of times.",
   "twin_logic": "The init, test and update together decide the number of passes; trace them to check the count.",
   "role": "context"
  },
  {
   "depth": 1,
   "source": "loop_control",
   "edge": "lvl:loop_control@L3#5",
   "target": "loop_control@L3",
   "kind": "level",
   "label": "shown",
   "clauses": [
    5,
    6
   ],
   "quote": "The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.72,
   "prune_score": 0.45,
   "score": 0.324,
   "logic": "The initialization and the condition of a loop fix how many times it runs; one wrong bound makes it run once too many or too few.",
   "twin_logic": null,
   "level": "L3",
   "way": "relation_to_neighbour"
  },
  {
   "depth": 1,
   "source": "loop_control",
   "edge": "lvl:loop_control@L3#6",
   "target": "loop_control@L3",
   "kind": "level",
   "label": "shown",
   "clauses": [
    3,
    5,
    6,
    7
   ],
   "quote": "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end; For any array, this code prints its largest element",
   "confidence": 0.8,
   "prune_score": 0.3,
   "score": 0.24,
   "logic": "Plan: counter-controlled loop - the loop variable is a stepper that walks a predictable sequence of values (0..N-1, 1..N, every 2nd value) and fixes the number of passes in advance.",
   "twin_logic": null,
   "level": "L3",
   "way": "purpose_of_the_whole"
  },
  {
   "depth": 1,
   "source": "loop_control",
   "edge": "lvl:loop_control@L2#1",
   "target": "loop_control@L2",
   "kind": "level",
   "label": "shown",
   "clauses": [
    3,
    5,
    6
   ],
   "quote": "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.8,
   "prune_score": 0.25,
   "score": 0.2,
   "logic": "The number of passes and the values seen follow from the three parts: for (int i = 0; i <= N; i++) makes N+1 passes with i = 0..N; with i < N it makes N passes; i += 2 visits every second value.",
   "twin_logic": null,
   "level": "L2",
   "way": "output_prediction"
  },
  {
   "depth": 1,
   "source": "indexing",
   "edge": "mis:indexing->ArrayIndexStartsAtOne",
   "target": "ArrayIndexStartsAtOne",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    2,
    6
   ],
   "quote": "max starts as the first element, 3; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.92,
   "prune_score": 0.4,
   "score": 0.368,
   "logic": "The first element of a is a[1].",
   "twin_logic": "Numbering begins with 0; the first element is a[0].",
   "role": "primary"
  },
  {
   "depth": 1,
   "source": "indexing",
   "edge": "mis:indexing->ArrayRangeInclusive",
   "target": "ArrayRangeInclusive",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    6
   ],
   "quote": "because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.85,
   "prune_score": 0.35,
   "score": 0.2975,
   "logic": "new int[n] has slots 0 to n, inclusive.",
   "twin_logic": "The slots are 0 to n - 1.",
   "role": "primary"
  },
  {
   "depth": 1,
   "source": "indexing",
   "edge": "mis:indexing->IndexIsValue",
   "target": "IndexIsValue",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    2,
    3,
    6
   ],
   "quote": "max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.8,
   "prune_score": 0.25,
   "score": 0.2,
   "logic": "i and a[i] are the same thing, so the position is the stored value.",
   "twin_logic": "i is a position; a[i] is the value stored at that position.",
   "role": "primary"
  },
  {
   "depth": 1,
   "source": "indexing",
   "edge": "lvl:indexing@L3#1",
   "target": "indexing@L3",
   "kind": "level",
   "label": "shown",
   "clauses": [
    3,
    5,
    6
   ],
   "quote": "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.6,
   "prune_score": 0.4,
   "score": 0.24,
   "logic": "A traversal uses the loop variable as the index, so the same expression a[i] reaches a different element on each pass.",
   "twin_logic": null,
   "level": "L3",
   "way": "relation_to_neighbour"
  },
  {
   "depth": 1,
   "source": "indexing",
   "edge": "lvl:indexing@L3#6",
   "target": "indexing@L3",
   "kind": "level",
   "label": "shown",
   "clauses": [
    5,
    6
   ],
   "quote": "The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.7,
   "prune_score": 0.35,
   "score": 0.245,
   "logic": "Indices start at 0, so the last element is a[N-1]; misreading this convention is the usual source of off-by-one errors.",
   "twin_logic": null,
   "level": "L3",
   "way": "relation_to_neighbour"
  },
  {
   "depth": 1,
   "source": "indexing",
   "edge": "lvl:indexing@L2#1",
   "target": "indexing@L2",
   "kind": "level",
   "label": "shown",
   "clauses": [
    2
   ],
   "quote": "max starts as the first element, 3",
   "confidence": 0.7,
   "prune_score": 0.25,
   "score": 0.175,
   "logic": "Result: a[i] has the element type and the value currently stored at position i. For int[] a = {5, 7, 9}, a[1] is 7 and a[0] + a[2] is 14.",
   "twin_logic": null,
   "level": "L2",
   "way": "output_prediction"
  },
  {
   "depth": 2,
   "source": "array_traversal",
   "edge": "pre:array_traversal->running_extreme",
   "target": "running_extreme",
   "kind": "prerequisite",
   "label": "confirmed",
   "clauses": [
    2,
    3,
    4,
    7
   ],
   "quote": "max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes; For any array, this code prints its largest element",
   "confidence": 0.85,
   "prune_score": 0.45,
   "score": 0.3825,
   "logic": "The running maximum is found by traversing the array once, keeping the largest value seen so far (starting from Double.NEGATIVE_INFINITY).",
   "twin_logic": null
  },
  {
   "depth": 2,
   "source": "array_traversal",
   "edge": "pre:length_field->array_traversal",
   "target": "length_field",
   "kind": "prerequisite",
   "label": "confirmed",
   "clauses": [
    3,
    5,
    6
   ],
   "quote": "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.85,
   "prune_score": 0.3,
   "score": 0.255,
   "logic": "A traversal loop runs its index from 0 while it is below a.length, so it visits every element once.",
   "twin_logic": null
  },
  {
   "depth": 2,
   "source": "array_traversal",
   "edge": "pre:for_loop->array_traversal",
   "target": "for_loop",
   "kind": "prerequisite",
   "label": "confirmed",
   "clauses": [
    3,
    5,
    6
   ],
   "quote": "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.85,
   "prune_score": 0.25,
   "score": 0.2125,
   "logic": "for (int i = 0; i < a.length; i++) gives i every valid index exactly once, in increasing order.",
   "twin_logic": null
  },
  {
   "depth": 2,
   "source": "loop_control",
   "edge": "pre:loop_variable->loop_control",
   "target": "loop_variable",
   "kind": "prerequisite",
   "label": "confirmed",
   "clauses": [
    5,
    6
   ],
   "quote": "The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.8,
   "prune_score": 0.55,
   "score": 0.44,
   "logic": "The init, condition and update all act on the loop variable: the init sets it, the condition tests it, the update changes it.",
   "twin_logic": null
  },
  {
   "depth": 2,
   "source": "loop_control",
   "edge": "pre:loop_control->for_loop",
   "target": "for_loop",
   "kind": "prerequisite",
   "label": "confirmed",
   "clauses": [
    3,
    5,
    6
   ],
   "quote": "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.7,
   "prune_score": 0.4,
   "score": 0.28,
   "logic": "The for header is exactly the three control slots, and the body runs after the test and before the update on each pass.",
   "twin_logic": null
  },
  {
   "depth": 2,
   "source": "indexing",
   "edge": "pre:array_initializer->indexing",
   "target": "array_initializer",
   "kind": "prerequisite",
   "label": "confirmed",
   "clauses": [
    2,
    6
   ],
   "quote": "max starts as the first element, 3; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.85,
   "prune_score": 0.5,
   "score": 0.425,
   "logic": "The values listed in braces are stored at indices 0, 1, 2, ... in order, and a[i] reads the value at index i.",
   "twin_logic": null
  },
  {
   "depth": 2,
   "source": "indexing",
   "edge": "pre:indexing->array_bounds",
   "target": "array_bounds",
   "kind": "prerequisite",
   "label": "confirmed",
   "clauses": [
    6,
    2
   ],
   "quote": "because a[0] is already in max, and i < a.length stops at the last index without going past the end; max starts as the first element, 3",
   "confidence": 0.9,
   "prune_score": 0.5,
   "score": 0.45,
   "logic": "Valid indexes run from 0 to a.length - 1; any other index throws an exception when it is used.",
   "twin_logic": null
  },
  {
   "depth": 2,
   "source": "control_flow",
   "edge": "mis:control_flow->IfConditionWatched",
   "target": "IfConditionWatched",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    3,
    4
   ],
   "quote": "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes",
   "confidence": 0.7,
   "prune_score": 0.4,
   "score": 0.28,
   "logic": "An if statement watches its condition while the program runs and fires as soon as the condition becomes true (if = whenever).",
   "twin_logic": "An if condition is tested once, when control reaches the if statement; later changes to the variables do not trigger the branch.",
   "role": "context"
  },
  {
   "depth": 2,
   "source": "control_flow",
   "edge": "mis:control_flow->ProgramEndsAfterLoop",
   "target": "ProgramEndsAfterLoop",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    1
   ],
   "quote": "It prints 8",
   "confidence": 0.8,
   "prune_score": 0.35,
   "score": 0.28,
   "logic": "When a loop finishes the program ends, so code after the loop never runs.",
   "twin_logic": "When the loop condition becomes false, control continues with the first statement after the loop.",
   "role": "context"
  },
  {
   "depth": 2,
   "source": "control_flow",
   "edge": "lvl:control_flow@L2#0",
   "target": "control_flow@L2",
   "kind": "level",
   "label": "shown",
   "clauses": [
    2,
    3,
    4,
    5,
    6
   ],
   "quote": "max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.7,
   "prune_score": 0.45,
   "score": 0.315,
   "logic": "Execute the statement at the current point; when it completes normally, control passes to the next statement in the block. An if evaluates its condition once and then runs at most one branch; a loop evaluates its condition before each pass; after an if or a loop finishes, control continues with the statement after it.",
   "twin_logic": null,
   "level": "L2",
   "way": "line_by_line_trace"
  },
  {
   "depth": 2,
   "source": "control_flow",
   "edge": "lvl:control_flow@L2#1",
   "target": "control_flow@L2",
   "kind": "level",
   "label": "shown",
   "clauses": [
    1,
    2,
    3,
    4
   ],
   "quote": "It prints 8; max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes",
   "confidence": 0.85,
   "prune_score": 0.3,
   "score": 0.255,
   "logic": "The output is the sequence of print statements that control actually reaches, in the order reached: e.g. TenHellos prints 1st, 2nd, 3rd Hello once each, then 4th to 10th Hello from the loop.",
   "twin_logic": null,
   "level": "L2",
   "way": "output_prediction"
  },
  {
   "depth": 2,
   "source": "control_flow",
   "edge": "lvl:control_flow@L3#1",
   "target": "control_flow@L3",
   "kind": "level",
   "label": "shown",
   "clauses": [
    3,
    4,
    6
   ],
   "quote": "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.6,
   "prune_score": 0.25,
   "score": 0.15,
   "logic": "An if changes the default top-to-bottom flow: its condition is tested once when control reaches it, its block runs only if true, and in both cases control then continues with the next statement.",
   "twin_logic": null,
   "level": "L3",
   "way": "relation_to_neighbour"
  },
  {
   "depth": 2,
   "source": "loop_variable",
   "edge": "mis:loop_variable->LoopOutputSameEachPass",
   "target": "LoopOutputSameEachPass",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    3,
    4
   ],
   "quote": "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes",
   "confidence": 0.75,
   "prune_score": 0.45,
   "score": 0.3375,
   "logic": "A loop prints the same thing on every pass; the changing loop variable does not affect what the body does.",
   "twin_logic": "The body uses the current value of the loop variable, so its output can differ on each pass.",
   "role": "primary"
  },
  {
   "depth": 2,
   "source": "loop_variable",
   "edge": "mis:loop_variable->LoopVariableLimitsValues",
   "target": "LoopVariableLimitsValues",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    1,
    3
   ],
   "quote": "It prints 8; The loop then looks at every later element and, whenever one is bigger than max, max takes its value",
   "confidence": 0.6,
   "prune_score": 0.3,
   "score": 0.18,
   "logic": "The range of the loop variable limits the values that can be read or printed inside the loop.",
   "twin_logic": "The loop variable only counts passes; other values read or printed in the body are not bounded by it.",
   "role": "primary"
  },
  {
   "depth": 2,
   "source": "loop_variable",
   "edge": "mis:loop_variable->ForInitRepeats",
   "target": "ForInitRepeats",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    3,
    5
   ],
   "quote": "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1",
   "confidence": 0.7,
   "prune_score": 0.25,
   "score": 0.175,
   "logic": "The initialization of a for loop runs again after a pass of the body.",
   "twin_logic": "The initialization runs exactly once, before the first condition test.",
   "role": "context"
  },
  {
   "depth": 2,
   "source": "loop_variable",
   "edge": "lvl:loop_variable@L3#0",
   "target": "loop_variable@L3",
   "kind": "level",
   "label": "shown",
   "clauses": [
    5,
    6
   ],
   "quote": "The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.6,
   "prune_score": 0.4,
   "score": 0.24,
   "logic": "The init, condition and update all act on the loop variable: the init sets it, the condition tests it, the update changes it.",
   "twin_logic": null,
   "level": "L3",
   "way": "relation_to_neighbour"
  },
  {
   "depth": 2,
   "source": "loop_variable",
   "edge": "lvl:loop_variable@L3#2",
   "target": "loop_variable@L3",
   "kind": "level",
   "label": "shown",
   "clauses": [
    3,
    5,
    6
   ],
   "quote": "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.7,
   "prune_score": 0.35,
   "score": 0.245,
   "logic": "Role: stepper - a variable stepping through a systematic, predictable succession of values; it counts passes and often serves as an index.",
   "twin_logic": null,
   "level": "L3",
   "way": "purpose_of_the_whole"
  },
  {
   "depth": 2,
   "source": "loop_variable",
   "edge": "lvl:loop_variable@L2#1",
   "target": "loop_variable@L2",
   "kind": "level",
   "label": "shown",
   "clauses": [
    5,
    6
   ],
   "quote": "The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.7,
   "prune_score": 0.25,
   "score": 0.175,
   "logic": "Across passes the loop variable takes a predictable sequence of values, e.g. 4, 5, ..., 10 in TenHellos, and after a while loop it holds the first value that failed the test (11).",
   "twin_logic": null,
   "level": "L2",
   "way": "output_prediction"
  },
  {
   "depth": 2,
   "source": "for_loop",
   "edge": "mis:for_loop->IdiomOverridesCode",
   "target": "IdiomOverridesCode",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    5,
    6
   ],
   "quote": "The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.85,
   "prune_score": 0.45,
   "score": 0.3825,
   "logic": "An array loop processes the whole array from index 0 to length-1 and increments its index at the end of the body, whatever the code says.",
   "twin_logic": "The loop visits exactly the indices that its initialisation, guard and update produce, in the order in which its statements are written.",
   "role": "context"
  },
  {
   "depth": 2,
   "source": "for_loop",
   "edge": "err:for_loop->WrongIterationCount",
   "target": "WrongIterationCount",
   "kind": "error",
   "label": "correct",
   "clauses": [
    3,
    6
   ],
   "quote": "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.8,
   "prune_score": 0.35,
   "score": 0.28,
   "logic": "Updates the loop counter so that the loop runs the wrong number of times.",
   "twin_logic": "The init, test and update together decide the number of passes; trace them to check the count.",
   "role": "primary"
  },
  {
   "depth": 2,
   "source": "for_loop",
   "edge": "mis:for_loop->ForIsConditional",
   "target": "ForIsConditional",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    3
   ],
   "quote": "The loop then looks at every later element and, whenever one is bigger than max, max takes its value",
   "confidence": 0.85,
   "prune_score": 0.2,
   "score": 0.17,
   "logic": "The body of a for statement executes at most once.",
   "twin_logic": "The body of a for statement runs once for every pass on which the condition is true, which can be many times.",
   "role": "primary"
  },
  {
   "depth": 2,
   "source": "for_loop",
   "edge": "lvl:for_loop@L3#2",
   "target": "for_loop@L3",
   "kind": "level",
   "label": "shown",
   "clauses": [
    5,
    6
   ],
   "quote": "The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.8,
   "prune_score": 0.5,
   "score": 0.4,
   "logic": "for (int i = 0; i < N; i++) gives i each valid index 0..N-1 exactly once in increasing order, the standard way to process every array element.",
   "twin_logic": null,
   "level": "L3",
   "way": "relation_to_neighbour"
  },
  {
   "depth": 2,
   "source": "for_loop",
   "edge": "lvl:for_loop@L3#8",
   "target": "for_loop@L3",
   "kind": "level",
   "label": "shown",
   "clauses": [
    3,
    7
   ],
   "quote": "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; For any array, this code prints its largest element",
   "confidence": 0.8,
   "prune_score": 0.25,
   "score": 0.2,
   "logic": "Plan: counted loop / counter-controlled repetition - do the body a known number of times, with the loop variable as a stepper (index, term number, trial number).",
   "twin_logic": null,
   "level": "L3",
   "way": "purpose_of_the_whole"
  },
  {
   "depth": 3,
   "source": "array_bounds",
   "edge": "mis:array_bounds->OffByOneBound",
   "target": "OffByOneBound",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    6
   ],
   "quote": "because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.85,
   "prune_score": 0.85,
   "score": 0.7225,
   "logic": "< vs <= and 0..n vs 0..n-1 are interchangeable",
   "twin_logic": "for (i = 0; i < n; i++) runs n times with i going up to n - 1; with <= it runs n + 1 times and reaches i = n.",
   "role": "context"
  },
  {
   "depth": 3,
   "source": "array_bounds",
   "edge": "lvl:array_bounds@L3#0",
   "target": "array_bounds@L3",
   "kind": "level",
   "label": "shown",
   "clauses": [
    5,
    6
   ],
   "quote": "The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.72,
   "prune_score": 0.4,
   "score": 0.288,
   "logic": "Every index value used in a[i] must satisfy 0 <= i <= a.length-1; the last element is a[a.length-1].",
   "twin_logic": null,
   "level": "L3",
   "way": "relation_to_neighbour"
  },
  {
   "depth": 3,
   "source": "indexing",
   "edge": "pre:indexing->array_traversal",
   "target": "array_traversal",
   "kind": "prerequisite",
   "label": "confirmed",
   "clauses": [
    3,
    5,
    6
   ],
   "quote": "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.85,
   "prune_score": 1.0,
   "score": 0.85,
   "logic": "A traversal uses the loop variable i as the index, so a[i] reaches a different element on each pass.",
   "twin_logic": null
  },
  {
   "depth": 3,
   "source": "loop_control",
   "edge": "pre:loop_control->for_loop",
   "target": "for_loop",
   "kind": "prerequisite",
   "label": "confirmed",
   "clauses": [
    3,
    5,
    6
   ],
   "quote": "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.7,
   "prune_score": 0.85,
   "score": 0.595,
   "logic": "The for header is exactly the three control slots, and the body runs after the test and before the update on each pass.",
   "twin_logic": null
  },
  {
   "depth": 3,
   "source": "array_initializer",
   "edge": "mis:array_initializer->ArrayBracketCountIsLength",
   "target": "ArrayBracketCountIsLength",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    1,
    4,
    6
   ],
   "quote": "It prints 8; so after 8 it never changes; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.6,
   "prune_score": 0.4,
   "score": 0.24,
   "logic": "The number of brackets in an array type or initializer is the array's length.",
   "twin_logic": "Brackets give the number of dimensions; the length is set at creation.",
   "role": "context"
  },
  {
   "depth": 3,
   "source": "array_initializer",
   "edge": "lvl:array_initializer@L2#1",
   "target": "array_initializer@L2",
   "kind": "level",
   "label": "shown",
   "clauses": [
    2
   ],
   "quote": "max starts as the first element, 3",
   "confidence": 0.6,
   "prune_score": 0.5,
   "score": 0.3,
   "logic": "Result: int[] a = {1, 2, 3}; gives a.length == 3, a[0] == 1, a[2] == 3. String[] suit = {\"Clubs\", \"Diamonds\", \"Hearts\", \"Spades\"}; gives suit.length == 4.",
   "twin_logic": null,
   "level": "L2",
   "way": "output_prediction"
  },
  {
   "depth": 3,
   "source": "control_flow",
   "edge": "pre:control_flow->if_statement",
   "target": "if_statement",
   "kind": "prerequisite",
   "label": "confirmed",
   "clauses": [
    3,
    4
   ],
   "quote": "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes",
   "confidence": 0.9,
   "prune_score": 0.6,
   "score": 0.54,
   "logic": "An if changes the default top-to-bottom flow by running a block only when its condition is true.",
   "twin_logic": null
  },
  {
   "depth": 3,
   "source": "control_flow",
   "edge": "pre:statement->control_flow",
   "target": "statement",
   "kind": "prerequisite",
   "label": "confirmed",
   "clauses": [
    2,
    3,
    4
   ],
   "quote": "max starts as the first element, 3; The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes",
   "confidence": 0.7,
   "prune_score": 0.4,
   "score": 0.28,
   "logic": "Control flow is the order in which statements run.",
   "twin_logic": null
  },
  {
   "depth": 3,
   "source": "for_loop",
   "edge": "pre:for_loop->array_traversal",
   "target": "array_traversal",
   "kind": "prerequisite",
   "label": "confirmed",
   "clauses": [
    3,
    5,
    6
   ],
   "quote": "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
   "confidence": 0.85,
   "prune_score": 0.55,
   "score": 0.4675,
   "logic": "for (int i = 0; i < a.length; i++) gives i every valid index exactly once, in increasing order.",
   "twin_logic": null
  },
  {
   "depth": 3,
   "source": "for_loop",
   "edge": "pre:for_loop->loop_body",
   "target": "loop_body",
   "kind": "prerequisite",
   "label": "confirmed",
   "clauses": [
    3,
    4
   ],
   "quote": "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes",
   "confidence": 0.8,
   "prune_score": 0.4,
   "score": 0.32,
   "logic": "The statements in braces after the for header are the loop body; they run once on every pass, between the test and the increment, exactly as in a while loop.",
   "twin_logic": null
  }
 ],
 "clause_coverage": {
  "It prints 8": "mis:control_flow->ProgramEndsAfterLoop",
  "max starts as the first element, 3": "lvl:array_traversal@L3#6",
  "The loop then looks at every later element and, whenever one is bigger than max, max takes its value": "err:array_traversal->EarlyReturnInLoop",
  "so after 8 it never changes": "lvl:array_traversal@L3#6",
  "The loop starts at i = 1": "mis:array_traversal->IdiomOverridesCode",
  "because a[0] is already in max, and i < a.length stops at the last index without going past the end": "mis:array_traversal->IdiomOverridesCode",
  "For any array, this code prints its largest element": "err:array_traversal->EarlyReturnInLoop"
 },
 "unexplained_clauses": [],
 "stop_reason": "max depth",
 "depth_reached": 3,
 "llm_calls": 1,
 "llm_cache_hits": 71,
 "llm_calls_by_step": {
  "prune": 23,
  "label": 48
 },
 "level_v2": {
  "wrong_ways": [],
  "not_counted": [
   {
    "concept": "indexing",
    "edge": "lvl:indexing@L3#1",
    "level": "L3",
    "way": "relation_to_neighbour",
    "quote": "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
    "confidence": 0.6,
    "reason": "confidence 0.60 is not above 0.60"
   },
   {
    "concept": "control_flow",
    "edge": "lvl:control_flow@L3#1",
    "level": "L3",
    "way": "relation_to_neighbour",
    "quote": "The loop then looks at every later element and, whenever one is bigger than max, max takes its value; so after 8 it never changes; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
    "confidence": 0.6,
    "reason": "confidence 0.60 is not above 0.60"
   },
   {
    "concept": "loop_variable",
    "edge": "lvl:loop_variable@L3#0",
    "level": "L3",
    "way": "relation_to_neighbour",
    "quote": "The loop starts at i = 1; because a[0] is already in max, and i < a.length stops at the last index without going past the end",
    "confidence": 0.6,
    "reason": "confidence 0.60 is not above 0.60"
   }
  ]
 },
 "overall_level_stage7": "L3",
 "overall": {
  "rule": "LP_level_classified",
  "components": {
   "array_bounds": "L3",
   "array_initializer": "L2",
   "array_traversal": "L3",
   "control_flow": "L2",
   "for_loop": "L3",
   "indexing": "L3",
   "loop_control": "L3",
   "loop_variable": "L3"
  },
  "shares": {
   "L2": 0.25,
   "L3": 0.75
  },
  "coherent": true,
  "largest_share": "L3",
  "base_level": "L3",
  "decided_by": "largest share",
  "l4_check": "no L4"
 }
}
```
