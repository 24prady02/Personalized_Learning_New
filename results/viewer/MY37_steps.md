# Think on the Graph: every output of the run MY37
## 0. Input
Program:
```java
int[] a = {1, 2, 3, 4};
for (int i = 0; i < a.length; i++) {
    int t = a[i];
    a[i] = a[a.length - 1 - i];
    a[a.length - 1 - i] = t;
}
for (int i = 0; i < a.length; i++) {
    System.out.print(a[i] + " ");
}
```
Question: The programmer wanted to reverse the array. What does this print, and what is wrong?

Student's answer: 1 2 3 4, unchanged. Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back. The loop should only run while i < a.length / 2
Settings: width 3, depth 3, prune llm, backend claude-cli, model claude-opus-5-5
## 1. Stage 1: the subgraph G from the code (no model)
Masked code (string and char literals and comments blanked; this is what the patterns see):
```
int[] a = {1, 2, 3, 4};
for (int i = 0; i < a.length; i++) {
    int t = a[i];
    a[i] = a[a.length - 1 - i];
    a[a.length - 1 - i] = t;
}
for (int i = 0; i < a.length; i++) {
    System.out.print(a[i] + " ");
}
```
Which code text tagged which concept (a generic concept fires on almost any Java line; it starts the walk only if the answer repeats its tag):
| concept | generic | channel | matched text | line |
|---|---|---|---|---|
| arithmetic_operators | False | pattern | 'h - 1' | 4 |
| array_bounds | False | pattern | 'i < a.length' | 2 |
| array_declaration | False | pattern | 'int[] a' | 1 |
| array_exchange | False | pattern | '= a[i];\n    a[i] = a[a.length - 1 - i];\n    a[a.length - 1 - i] = t;' | 3 |
| array_initializer | False | pattern | '= {' | 1 |
| array_reversal | False | pattern | '[a.length - 1 - i]' | 4 |
| array_traversal | False | pattern | 'for (int i = 0; i < a.length' | 2 |
| array_traversal | False | pattern | 'for (int i = 0; i < a.length; i++) {\n    int t = a[i]' | 2 |
| assignment | True | pattern | '=' | 1 |
| boolean_expression | False | pattern | 'for (int i = 0; i < a.length;' | 2 |
| comparison_operators | False | pattern | 'for (int i = 0; i <' | 2 |
| control_flow | False | pattern | 'for (' | 2 |
| data_structure | False | pattern | 'int[]' | 1 |
| data_type | True | pattern | 'int' | 1 |
| expression | True | pattern | 'i <' | 2 |
| expression | True | pattern | '= {1, 2, 3, 4};' | 1 |
| for_loop | False | pattern | 'for (' | 2 |
| increment_operators | False | pattern | '++' | 2 |
| indexing | False | pattern | 'a[i]' | 3 |
| length_field | False | pattern | '.length' | 2 |
| loop_body | False | pattern | 'for (' | 2 |
| loop_control | False | signal | 'for (int i = 0; i < a.length; i++)' | 2 |
| loop_scope | False | pattern | 'for (int i' | 2 |
| loop_variable | False | pattern | 'for (int i =' | 2 |
| print | False | pattern | 'System.out.print(' | 8 |
| print | False | pattern | 'System.out.print(' | 8 |
| statement | True | pattern | ';' | 1 |
| string_concatenation | False | pattern | '+ " "' | 8 |
| string_literal | True | pattern | '" "' | 8 |

G: 26 concept nodes (5 generic), 28 concept edges, 157 misconception / error edges, 115 misconception / error nodes, 130 level nodes, 179 level-misconception links, 2 connected piece(s).
Note: concept nodes form 2 pieces (the KG has no edge between them): arithmetic_operators,array_bounds,array_declaration,array_exchange,array_initializer,array_reversal,array_traversal,assignment,boolean_expression,comparison_operators,data_structure,data_type,expression,for_loop,increment_operators,indexing,length_field,loop_body,loop_control,loop_scope,loop_variable,string_concatenation | control_flow,print,statement,string_literal

Concept edges of G (the links the walk can read; `pre:` = prerequisite A -> B, `par:` = parallel):
| edge | type | rule (logic) |
|---|---|---|
| par:assignment~comparison_operators | parallel | x = y stores the value of y in x (a statement with a side effect); x == y only tests whether the two values are equal and gives a boolean. Writing = where == is meant is a compile error with int operands and a silent bug with boolean operands. |
| par:string_concatenation~arithmetic_operators | parallel | + adds when both operands are numbers and concatenates when either operand is a String, converting the other operand to a String. It is left-associative, so 1 + 2 + "3" is "33" but "1" + 2 + 3 is "123". |
| pre:arithmetic_operators->expression | prerequisite | An operator combines operand values a and b into a new value, so operators build larger expressions from smaller ones. |
| pre:array_declaration->array_initializer | prerequisite | int[] a = {1, 2, 3}; declares the array variable and creates and fills the array in one statement. |
| pre:array_exchange->array_reversal | prerequisite | Reversal exchanges a[i] with a[N-1-i] for each i in the first half of the array. |
| pre:array_initializer->indexing | prerequisite | The values listed in braces are stored at indices 0, 1, 2, ... in order, and a[i] reads the value at index i. |
| pre:array_initializer->length_field | prerequisite | An array made from a literal has as many elements as values listed, and a.length gives that number. |
| pre:array_traversal->array_reversal | prerequisite | Reversal traverses only the first half of the array (i < N/2), exchanging each a[i] with its mirror a[N-1-i]. |
| pre:assignment->array_exchange | prerequisite | The exchange is three assignments in a fixed order through a temporary variable. |
| pre:assignment->increment_operators | prerequisite | i++ is shorthand for the assignment i = i + 1. |
| pre:comparison_operators->boolean_expression | prerequisite | A comparison such as x < y produces a boolean result; comparisons together with boolean logic provide the basis for decision-making. |
| pre:data_structure->array_declaration | prerequisite | An array is a data structure: one name for a sequence of values of the same type, organised by index. |
| pre:data_type->data_structure | prerequisite | A data structure organizes many values of a data type; the array holds a sequence of values of one type. |
| pre:expression->comparison_operators | prerequisite | Comparison operators build expressions whose value is a boolean, so one must already know what an expression is to understand a < b. |
| pre:for_loop->array_traversal | prerequisite | for (int i = 0; i < a.length; i++) gives i every valid index exactly once, in increasing order. |
| pre:for_loop->loop_body | prerequisite | The statements in braces after the for header are the loop body; they run once on every pass, between the test and the increment, exactly as in a while loop. |
| pre:for_loop->loop_scope | prerequisite | A variable declared in the for header exists only from its declaration to the end of the for statement's block. |
| pre:indexing->array_bounds | prerequisite | Valid indexes run from 0 to a.length - 1; any other index throws an exception when it is used. |
| pre:indexing->array_exchange | prerequisite | An exchange reads and writes a[i] and a[j] by index. |
| pre:indexing->array_traversal | prerequisite | A traversal uses the loop variable i as the index, so a[i] reaches a different element on each pass. |
| pre:length_field->array_reversal | prerequisite | Reversal pairs a[i] with a[a.length-1-i], counting back from the last index a.length-1. |
| pre:length_field->array_traversal | prerequisite | A traversal loop runs its index from 0 while it is below a.length, so it visits every element once. |
| pre:loop_control->for_loop | prerequisite | The for header is exactly the three control slots, and the body runs after the test and before the update on each pass. |
| pre:loop_control->increment_operators | prerequisite | The loop update i = i + 1 comes first; ++ (and +=) are then introduced as shorthand for that update. |
| pre:loop_variable->loop_control | prerequisite | The init, condition and update all act on the loop variable: the init sets it, the condition tests it, the update changes it. |
| pre:statement->control_flow | prerequisite | Control flow is the order in which statements run. |
| pre:statement->print | prerequisite | System.out.print(s); is itself a statement, so it runs at its own place in the sequence of statements. |
| pre:string_literal->print | prerequisite | print("s") outputs exactly the characters between the quotes, without the quotes. |

Misconception / error edges per concept (count), and level ways per concept (count):
| concept | misconception / error edges | level ways (L1-L4 + L0 non-misconception) |
|---|---|---|
| arithmetic_operators | 3 | 18 |
| array_bounds | 2 | 14 |
| array_declaration | 4 | 13 |
| array_exchange | 1 | 17 |
| array_initializer | 2 | 14 |
| array_reversal | 2 | 15 |
| array_traversal | 6 | 22 |
| assignment | 15 | 24 |
| boolean_expression | 8 | 19 |
| comparison_operators | 8 | 20 |
| control_flow | 11 | 15 |
| data_structure | 0 | 11 |
| data_type | 2 | 14 |
| expression | 8 | 19 |
| for_loop | 20 | 24 |
| increment_operators | 5 | 16 |
| indexing | 8 | 21 |
| length_field | 2 | 15 |
| loop_body | 12 | 14 |
| loop_control | 11 | 19 |
| loop_scope | 5 | 14 |
| loop_variable | 7 | 13 |
| print | 3 | 15 |
| statement | 5 | 19 |
| string_concatenation | 3 | 16 |
| string_literal | 4 | 16 |

Figure 1: C:\Users\magnu\OneDrive\Desktop\ES_VIterbi_Personalized_Learning\results\viewer\MY37_figure01.png

Figure 2: C:\Users\magnu\OneDrive\Desktop\ES_VIterbi_Personalized_Learning\results\viewer\MY37_figure02.png

## 2. Clauses and start concepts (no model)
The answer split into clauses (at sentence ends, ';', and before 'because' / 'so'; quotes removed):
| clause | text |
|---|---|
| c1 | 1 2 3 4, unchanged |
| c2 | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back |
| c3 | The loop should only run while i < a.length / 2 |

start: generic concepts whose tagging text occurs in the answer: assignment, expression

start: BM25 of the answer against each tagged concept: array_reversal 27.24 (hits 1), array_traversal 26.53 (hits 2), loop_control 25.01 (hits 1), array_initializer 24.62 (hits 1), for_loop 23.10 (hits 1), length_field 21.59 (hits 1), array_declaration 21.40 (hits 1), indexing 20.44 (hits 1), array_bounds 19.11 (hits 1), string_concatenation 18.89 (hits 1), assignment 18.87 (hits 1), arithmetic_operators 16.65 (hits 1), loop_body 15.48 (hits 1), increment_operators 15.42 (hits 1), array_exchange 13.04 (hits 1), control_flow 12.59 (hits 1), loop_variable 12.53 (hits 1), boolean_expression 10.37 (hits 1), comparison_operators 8.30 (hits 1), loop_scope 8.24 (hits 1), expression 8.17 (hits 2), print 5.36 (hits 2), data_structure 1.09 (hits 1)

start: chosen array_reversal, array_traversal, loop_control

start concepts (3): array_reversal, array_traversal, loop_control

Start concepts: array_reversal, array_traversal, loop_control

Figure 3: C:\Users\magnu\OneDrive\Desktop\ES_VIterbi_Personalized_Learning\results\viewer\MY37_figure03.png

## 3. The walk, depth by depth
At each depth, for each current concept: the edges offered (a concept entering as a start concept offers its misconception / error edges and its level ways, as two families; otherwise it offers its concept edges), the prune prompt and the model's reply, then the label prompt(s) and the model's reply, parsed into label / clauses / confidence. Score = prune score x confidence.

### Depth 1: current concepts 'array_reversal', 'array_traversal', 'loop_control'

#### array_reversal, misconceptions: 2 edges offered
Edges offered:
| edge |
|---|
| mis:array_reversal->OffByOneBound \| wrong rule: < vs <= and 0..n vs 0..n-1 are interchangeable \| right rule: for (i = 0; i < n; i++) runs n times with i going up to n - 1; with <= it runs n + 1 times and reaches i = n. |
| mis:array_reversal->ReverseFullLength \| wrong rule: Reversing an array needs a swap for every one of the n positions. \| right rule: Swapping for i < n/2 is enough; going to n undoes the reversal. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
mis:array_reversal->ReverseFullLength (0.90), mis:array_reversal->OffByOneBound (0.10)
```
Kept by pruning: mis:array_reversal->ReverseFullLength (0.90), mis:array_reversal->OffByOneBound (0.10)

Label prompt for the misconception / error edges (judged together). The model saw the program, the question, the numbered clauses, and these edges with their wrong rule and right rule:
| edge |
|---|
| mis:array_reversal->ReverseFullLength \| wrong rule: Reversing an array needs a swap for every one of the n positions. \| right rule: Swapping for i < n/2 is enough; going to n undoes the reversal. |
| mis:array_reversal->OffByOneBound \| wrong rule: < vs <= and 0..n vs 0..n-1 are interchangeable \| right rule: for (i = 0; i < n; i++) runs n times with i going up to n - 1; with <= it runs n + 1 times and reaches i = n. |
Model's reply:
```
mis:array_reversal->ReverseFullLength | correct | clauses: 1, 2, 3 | confidence: 0.95
mis:array_reversal->OffByOneBound | not applied | clauses: none | confidence: 0.85
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| mis:array_reversal->ReverseFullLength | correct | 0.9 | 0.95 | 0.85 | c1, c2, c3 | 1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| mis:array_reversal->OffByOneBound | not applied |  |  | 0.0 |  |  |

#### array_reversal, level ways: 15 edges offered
Edges offered:
| edge |
|---|
| lvl:array_reversal@L0#0 \| level L0 way everyday_reading: Folk meaning: 'reverse every element' suggests one swap per position, so the loop runs over all n positions. Java rule: each exchange moves two elements, so n/2 exchanges (i < N/2) reverse the array, and n exchanges reverse it twice, restoring the original. |
| lvl:array_reversal@L0#2 \| level L0 way inconsistent_trace: Points to LT: for i from 0 while i < N/2, save a[i] in temp, copy a[N-1-i] to a[i], and copy temp to a[N-1-i]. Inconsistent application: the trace exchanges a mirror pair on some passes but only copies one way on others, or computes the mirror with an updated i. (here mixing in: "Reversing an array needs a swap for every one of the n positions") |
| lvl:array_reversal@L1#0 \| level L1 way names_the_element: Identity: in-place reversal rearranges an array so that a[i] and a[N-1-i] trade places for every i, without a second array. |
| lvl:array_reversal@L1#1 \| level L1 way states_the_rule: Declarative: for (int i = 0; i < N/2; i++) { temp = b[i]; b[i] = b[N-1-i]; b[N-1-i] = temp; }. |
| lvl:array_reversal@L2#0 \| level L2 way line_by_line_trace: Sequencing: pass i exchanges the i-th pair from the outside in: (0, N-1), (1, N-2), ... For odd N the middle element is never touched, because N/2 rounds down. |
| lvl:array_reversal@L2#1 \| level L2 way output_prediction: Result: {1, 2, 3, 4, 5} becomes {5, 4, 3, 2, 1} with the same length and the same values. |
| lvl:array_reversal@L2#2 \| level L2 way one_step_execution: State transition: each pass changes exactly two elements, a[i] and a[N-1-i] (plus temp); other elements and N are unchanged. |
| lvl:array_reversal@L3#0 \| level L3 way relation_to_neighbour: Reversal is a loop of exchanges a[i] <-> a[N-1-i], so it inherits the exchange idiom and its temporary variable. |
| lvl:array_reversal@L3#1 \| level L3 way relation_to_neighbour: Reversal traverses only the first half (i < N/2) while indexing the second half through the mirror index. |
| lvl:array_reversal@L3#2 \| level L3 way purpose_of_the_whole: Plan/role: a two-ended mirror-swap plan in which the array plays the role of an organizer, its elements rearranged in place. |
| lvl:array_reversal@L4#0 \| level L4 way predict_a_change: Conservation: the multiset of values is preserved (only exchanges are used). Reversal is its own inverse: reversing twice, or running the loop to N instead of N/2, gives back the original order. |
| lvl:array_reversal@L4#1 \| level L4 way transfer_to_a_new_program: Applicability: reverse in place when the original order is no longer needed and memory matters. When the original must be kept, copy into a new array (b[N-1-i] = a[i]) or just traverse backwards. |
| lvl:array_reversal@L4#2 \| level L4 way diagnose_an_error: rule broken: Only the first half is traversed. Kind: silent logic error. Trigger class: the loop runs i < N, so every pair is swapped twice and the array ends unchanged |
| lvl:array_reversal@L4#3 \| level L4 way diagnose_an_error: rule broken: The mirror index is N-1-i. Kind: run-time exception. Trigger class: the mirror is written a[N-i], which is a[N] at i = 0 (ArrayIndexOutOfBoundsException) |
| lvl:array_reversal@L4#4 \| level L4 way diagnose_an_error: rule broken: The exchange needs a temporary variable. Kind: silent logic error. Trigger class: a[i] = a[N-1-i]; a[N-1-i] = a[i]; leaves the array a palindrome of its second half |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{lvl:array_reversal@L4#2 (Score: 0.6)}
{lvl:array_reversal@L4#0 (Score: 0.25)}
{lvl:array_reversal@L3#1 (Score: 0.15)}
```
Kept by pruning: lvl:array_reversal@L4#2 (0.60), lvl:array_reversal@L4#0 (0.25), lvl:array_reversal@L3#1 (0.15)

Label prompt for level way lvl:array_reversal@L4#2 (the model saw the concept, the way's name 'diagnose an error', its text, where the way stops and whether the words must be correct; no level):
> rule broken: Only the first half is traversed. Kind: silent logic error. Trigger class: the loop runs i < N, so every pair is swapped twice and the array ends unchanged
>
> Where this way stops: Locating and fixing the mistake for one given failing case is L3. A compiler-flagged slip fixed from the message is weak evidence.

Model's reply:
```
Label: shown
Clauses: 2, 3
Confidence: 0.8
```

Label prompt for level way lvl:array_reversal@L4#0 (the model saw the concept, the way's name 'predict a change', its text, where the way stops and whether the words must be correct; no level):
> Conservation: the multiset of values is preserved (only exchanges are used). Reversal is its own inverse: reversing twice, or running the loop to N instead of N/2, gives back the original order.
>
> Where this way stops: Re-tracing the changed code value by value is L2 on the new code. Adapting given code to a familiar variant may be only relational.

Model's reply:
```
Label: shown
Clauses: 2, 3
Confidence: 0.8
```

Label prompt for level way lvl:array_reversal@L3#1 (the model saw the concept, the way's name 'relation to neighbour', its text, where the way stops and whether the words must be correct; no level):
> Reversal traverses only the first half (i < N/2) while indexing the second half through the mirror index.
>
> Where this way stops: Two correct but separate rules are L1. Executing the two in sequence is L2. A relational answer may be correct or a relational error.

Model's reply:
```
Label: shown
Clauses: 2, 3
Confidence: 0.85
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| lvl:array_reversal@L4#2 | shown | 0.6 | 0.8 | 0.48 | c2, c3 | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| lvl:array_reversal@L4#0 | shown | 0.25 | 0.8 | 0.2 | c2, c3 | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| lvl:array_reversal@L3#1 | shown | 0.15 | 0.85 | 0.13 | c2, c3 | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |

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
mis:array_traversal->IdiomOverridesCode (0.40), mis:array_traversal->ArrayUseScansAllCells (0.35), mis:array_traversal->ElementBoundToOldIndex (0.25)
```
Kept by pruning: mis:array_traversal->IdiomOverridesCode (0.40), mis:array_traversal->ArrayUseScansAllCells (0.35), mis:array_traversal->ElementBoundToOldIndex (0.25)

Label prompt for the misconception / error edges (judged together). The model saw the program, the question, the numbered clauses, and these edges with their wrong rule and right rule:
| edge |
|---|
| mis:array_traversal->IdiomOverridesCode \| wrong rule: An array loop processes the whole array from index 0 to length-1 and increments its index at the end of the body, whatever the code says. \| right rule: The loop visits exactly the indices that its initialisation, guard and update produce, in the order in which its statements are written. |
| mis:array_traversal->ArrayUseScansAllCells \| wrong rule: Using an array means every cell must be scanned. \| right rule: Arrays allow random access: a[i] reaches one element directly, and a loop visits only the elements the task needs. |
| mis:array_traversal->ElementBoundToOldIndex \| wrong rule: After i changes, X[i] still refers to the element at the old value of i. \| right rule: a[i] is evaluated with the current value of i each time it is used. |
Model's reply:
```
mis:array_traversal->IdiomOverridesCode | correct | clauses: 1, 2 | confidence: 0.8
mis:array_traversal->ArrayUseScansAllCells | correct | clauses: 3 | confidence: 0.8
mis:array_traversal->ElementBoundToOldIndex | correct | clauses: 2 | confidence: 0.7
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| mis:array_traversal->IdiomOverridesCode | correct | 0.4 | 0.8 | 0.32 | c1, c2 | 1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back |
| mis:array_traversal->ArrayUseScansAllCells | correct | 0.35 | 0.8 | 0.28 | c3 | The loop should only run while i < a.length / 2 |
| mis:array_traversal->ElementBoundToOldIndex | correct | 0.25 | 0.7 | 0.17 | c2 | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back |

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
{lvl:array_traversal@L3#4 (Score: 0.6)}
{lvl:array_traversal@L2#1 (Score: 0.2)}
{lvl:array_traversal@L2#0 (Score: 0.2)}
```
Kept by pruning: lvl:array_traversal@L3#4 (0.60), lvl:array_traversal@L2#1 (0.20), lvl:array_traversal@L2#0 (0.20)

Label prompt for level way lvl:array_traversal@L3#4 (the model saw the concept, the way's name 'relation to neighbour', its text, where the way stops and whether the words must be correct; no level):
> Reversal traverses only the first half (i < N/2), exchanging each a[i] with its mirror a[N-1-i].
>
> Where this way stops: Two correct but separate rules are L1. Executing the two in sequence is L2. A relational answer may be correct or a relational error.

Model's reply:
```
Label: shown
Clauses: 2, 3
Confidence: 0.85
```

Label prompt for level way lvl:array_traversal@L2#1 (the model saw only the concept, the way's name 'output prediction' and its text; no level):
> Result: the body runs a.length times, and the result depends on the body. Squaring each element of {1, 2, 3, 4, 5} leaves {1, 4, 9, 16, 25}; summing leaves the total in the accumulator.

Model's reply:
```
Label: shown
Clauses: 1, 2
Confidence: 0.85
```

Label prompt for level way lvl:array_traversal@L2#0 (the model saw only the concept, the way's name 'line by line trace' and its text; no level):
> Sequencing: i = 0; test i < a.length; body using a[i]; i++; test; ... When i == a.length the test fails and the body is not executed, so a[a.length] is never touched.

Model's reply:
```
Label: shown
Clauses: 1, 2
Confidence: 0.7
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| lvl:array_traversal@L3#4 | shown | 0.6 | 0.85 | 0.51 | c2, c3 | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| lvl:array_traversal@L2#1 | shown | 0.2 | 0.85 | 0.17 | c1, c2 | 1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back |
| lvl:array_traversal@L2#0 | shown | 0.2 | 0.7 | 0.14 | c1, c2 | 1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back |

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
err:loop_control->WrongIterationCount (0.60), mis:loop_control->IdiomOverridesCode (0.25), mis:loop_control->OffByOneBound (0.15)
```
Kept by pruning: err:loop_control->WrongIterationCount (0.60), mis:loop_control->IdiomOverridesCode (0.25), mis:loop_control->OffByOneBound (0.15)

Label prompt for the misconception / error edges (judged together). The model saw the program, the question, the numbered clauses, and these edges with their wrong rule and right rule:
| edge |
|---|
| err:loop_control->WrongIterationCount \| wrong rule: Updates the loop counter so that the loop runs the wrong number of times. \| right rule: The init, test and update together decide the number of passes; trace them to check the count. |
| mis:loop_control->IdiomOverridesCode \| wrong rule: An array loop processes the whole array from index 0 to length-1 and increments its index at the end of the body, whatever the code says. \| right rule: The loop visits exactly the indices that its initialisation, guard and update produce, in the order in which its statements are written. |
| mis:loop_control->OffByOneBound \| wrong rule: i < n and i <= n mean the same, so the loop runs until i equals n and the last pass can use a[n]. \| right rule: for (i = 0; i < n; i++) runs n times with i going up to n - 1; with <= it runs n + 1 times and reaches i = n. |
Model's reply:
```
err:loop_control->WrongIterationCount | correct | clauses: 1, 2, 3 | confidence: 0.9
mis:loop_control->IdiomOverridesCode | not applied | clauses: none | confidence: 0.75
mis:loop_control->OffByOneBound | not applied | clauses: none | confidence: 0.85
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| err:loop_control->WrongIterationCount | correct | 0.6 | 0.9 | 0.54 | c1, c2, c3 | 1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| mis:loop_control->IdiomOverridesCode | not applied |  |  | 0.0 |  |  |
| mis:loop_control->OffByOneBound | not applied |  |  | 0.0 |  |  |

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
{lvl:loop_control@L4#1 (Score: 0.5)}
{lvl:loop_control@L3#5 (Score: 0.3)}
{lvl:loop_control@L2#1 (Score: 0.2)}
```
Kept by pruning: lvl:loop_control@L4#1 (0.50), lvl:loop_control@L3#5 (0.30), lvl:loop_control@L2#1 (0.20)

Label prompt for level way lvl:loop_control@L4#1 (the model saw the concept, the way's name 'diagnose an error', its text, where the way stops and whether the words must be correct; no level):
> rule broken: The number of passes is fixed by the init, the test and the update together. Kind: silent logic error. Trigger class: Wrong start value, < vs <=, a wrong step, or an extra update of the counter in the body (or outside the loop): the loop runs too few or too many passes (off by one, or skips values).
>
> Where this way stops: Locating and fixing the mistake for one given failing case is L3. A compiler-flagged slip fixed from the message is weak evidence.

Model's reply:
```
Label: shown
Clauses: 2, 3
Confidence: 0.82
```

Label prompt for level way lvl:loop_control@L3#5 (the model saw the concept, the way's name 'relation to neighbour', its text, where the way stops and whether the words must be correct; no level):
> The initialization and the condition of a loop fix how many times it runs; one wrong bound makes it run once too many or too few.
>
> Where this way stops: Two correct but separate rules are L1. Executing the two in sequence is L2. A relational answer may be correct or a relational error.

Model's reply:
```
Label: shown
Clauses: 2, 3
Confidence: 0.8
```

Label prompt for level way lvl:loop_control@L2#1 (the model saw only the concept, the way's name 'output prediction' and its text; no level):
> The number of passes and the values seen follow from the three parts: for (int i = 0; i <= N; i++) makes N+1 passes with i = 0..N; with i < N it makes N passes; i += 2 visits every second value.

Model's reply:
```
Label: shown
Clauses: 2, 3
Confidence: 0.85
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| lvl:loop_control@L4#1 | shown | 0.5 | 0.82 | 0.41 | c2, c3 | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| lvl:loop_control@L3#5 | shown | 0.3 | 0.8 | 0.24 | c2, c3 | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| lvl:loop_control@L2#1 | shown | 0.2 | 0.85 | 0.17 | c2, c3 | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |

**Kept on a path at this depth** (best N in tiers: held misconception / broken edge, then held error, then correct / confirmed / shown):

mis:array_reversal->ReverseFullLength [correct, tier 2, 0.85], err:loop_control->WrongIterationCount [correct, tier 2, 0.54], lvl:array_traversal@L3#4 [shown, tier 2, 0.51]

**Clause coverage after this depth:**
| clause | text | covered by |
|---|---|---|
| c1 | 1 2 3 4, unchanged | mis:array_reversal->ReverseFullLength |
| c2 | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back | mis:array_reversal->ReverseFullLength |
| c3 | The loop should only run while i < a.length / 2 | mis:array_reversal->ReverseFullLength |

**Graph check, not yet read (the walk may not stop while these remain):** pre:array_exchange->array_reversal, pre:array_traversal->array_reversal, pre:for_loop->array_traversal, pre:indexing->array_traversal, pre:length_field->array_reversal, pre:length_field->array_traversal, pre:loop_control->for_loop, pre:loop_control->increment_operators, pre:loop_variable->loop_control

Figure 4 (the graph after depth 1): C:\Users\magnu\OneDrive\Desktop\ES_VIterbi_Personalized_Learning\results\viewer\MY37_figure04.png

### Depth 2: current concepts 'array_reversal', 'array_traversal', 'loop_control'

#### array_reversal, concept edges: 3 edges offered
Edges offered:
| edge |
|---|
| pre:array_exchange->array_reversal \| rule: Reversal exchanges a[i] with a[N-1-i] for each i in the first half of the array. |
| pre:array_traversal->array_reversal \| rule: Reversal traverses only the first half of the array (i < N/2), exchanging each a[i] with its mirror a[N-1-i]. |
| pre:length_field->array_reversal \| rule: Reversal pairs a[i] with a[a.length-1-i], counting back from the last index a.length-1. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{pre:array_traversal->array_reversal (Score: 0.5)}
{pre:array_exchange->array_reversal (Score: 0.3)}
{pre:length_field->array_reversal (Score: 0.2)}
```
Kept by pruning: pre:array_traversal->array_reversal (0.50), pre:array_exchange->array_reversal (0.30), pre:length_field->array_reversal (0.20)

Label prompt for concept edge pre:array_traversal->array_reversal (array_traversal -> array_reversal, prerequisite):
> Reversal traverses only the first half of the array (i < N/2), exchanging each a[i] with its mirror a[N-1-i].

Model's reply:
```
Label: confirmed
Clauses: 1, 2, 3
Confidence: 0.95
```

Label prompt for concept edge pre:array_exchange->array_reversal (array_exchange -> array_reversal, prerequisite):
> Reversal exchanges a[i] with a[N-1-i] for each i in the first half of the array.

Model's reply:
```
Label: confirmed
Clauses: 2, 3
Confidence: 0.95
```

Label prompt for concept edge pre:length_field->array_reversal (length_field -> array_reversal, prerequisite):
> Reversal pairs a[i] with a[a.length-1-i], counting back from the last index a.length-1.

Model's reply:
```
Label: confirmed
Clauses: 2
Confidence: 0.85
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| pre:array_traversal->array_reversal | confirmed | 0.5 | 0.95 | 0.47 | c1, c2, c3 | 1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| pre:array_exchange->array_reversal | confirmed | 0.3 | 0.95 | 0.28 | c2, c3 | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| pre:length_field->array_reversal | confirmed | 0.2 | 0.85 | 0.17 | c2 | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back |

#### array_traversal, concept edges: 3 edges offered
Edges offered:
| edge |
|---|
| pre:array_traversal->array_reversal \| rule: Reversal traverses only the first half of the array (i < N/2), exchanging each a[i] with its mirror a[N-1-i]. |
| pre:for_loop->array_traversal \| rule: for (int i = 0; i < a.length; i++) gives i every valid index exactly once, in increasing order. |
| pre:indexing->array_traversal \| rule: A traversal uses the loop variable i as the index, so a[i] reaches a different element on each pass. |
| pre:length_field->array_traversal \| rule: A traversal loop runs its index from 0 while it is below a.length, so it visits every element once. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
pre:length_field->array_traversal (0.45), pre:for_loop->array_traversal (0.35), pre:indexing->array_traversal (0.20)
```
Kept by pruning: pre:length_field->array_traversal (0.45), pre:for_loop->array_traversal (0.35), pre:indexing->array_traversal (0.20)

Label prompt for concept edge pre:length_field->array_traversal (length_field -> array_traversal, prerequisite):
> A traversal loop runs its index from 0 while it is below a.length, so it visits every element once.

Model's reply:
```
Label: confirmed
Clauses: 2, 3
Confidence: 0.85
```

Label prompt for concept edge pre:for_loop->array_traversal (for_loop -> array_traversal, prerequisite):
> for (int i = 0; i < a.length; i++) gives i every valid index exactly once, in increasing order.

Model's reply:
```
Label: confirmed
Clauses: 1, 2, 3
Confidence: 0.9
```

Label prompt for concept edge pre:indexing->array_traversal (indexing -> array_traversal, prerequisite):
> A traversal uses the loop variable i as the index, so a[i] reaches a different element on each pass.

Model's reply:
```
Label: confirmed
Clauses: 2
Confidence: 0.8
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| pre:length_field->array_traversal | confirmed | 0.45 | 0.85 | 0.38 | c2, c3 | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| pre:for_loop->array_traversal | confirmed | 0.35 | 0.9 | 0.32 | c1, c2, c3 | 1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| pre:indexing->array_traversal | confirmed | 0.2 | 0.8 | 0.16 | c2 | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back |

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
Clauses: 2, 3
Confidence: 0.8
```

Label prompt for concept edge pre:loop_control->for_loop (loop_control -> for_loop, prerequisite):
> The for header is exactly the three control slots, and the body runs after the test and before the update on each pass.

Model's reply:
```
Label: confirmed
Clauses: 2, 3
Confidence: 0.85
```

Label prompt for concept edge pre:loop_control->increment_operators (loop_control -> increment_operators, prerequisite):
> The loop update i = i + 1 comes first; ++ (and +=) are then introduced as shorthand for that update.

Model's reply:
```
Label: not applied
Clauses: none
Confidence: 0.6
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| pre:loop_variable->loop_control | confirmed | 0.55 | 0.8 | 0.44 | c2, c3 | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| pre:loop_control->for_loop | confirmed | 0.4 | 0.85 | 0.34 | c2, c3 | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| pre:loop_control->increment_operators | not applied |  |  | 0.0 |  |  |

**Kept on a path at this depth** (best N in tiers: held misconception / broken edge, then held error, then correct / confirmed / shown):

pre:array_traversal->array_reversal [confirmed, tier 2, 0.47], pre:loop_variable->loop_control [confirmed, tier 2, 0.44], pre:length_field->array_traversal [confirmed, tier 2, 0.38]

reached across pre:loop_variable->loop_control, entered next: loop_variable

reached across pre:length_field->array_traversal, entered next: length_field

**Clause coverage after this depth:**
| clause | text | covered by |
|---|---|---|
| c1 | 1 2 3 4, unchanged | mis:array_reversal->ReverseFullLength |
| c2 | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back | mis:array_reversal->ReverseFullLength |
| c3 | The loop should only run while i < a.length / 2 | mis:array_reversal->ReverseFullLength |

**Graph check, not yet read (the walk may not stop while these remain):** own edges of length_field, own edges of loop_variable

Figure 5 (the graph after depth 2): C:\Users\magnu\OneDrive\Desktop\ES_VIterbi_Personalized_Learning\results\viewer\MY37_figure05.png

### Depth 3: current concepts 'array_traversal', 'array_reversal', 'loop_variable', 'loop_control', 'length_field'

#### array_traversal, concept edges: 2 edges offered
Edges offered:
| edge |
|---|
| pre:array_traversal->array_reversal \| rule: Reversal traverses only the first half of the array (i < N/2), exchanging each a[i] with its mirror a[N-1-i]. |
| pre:for_loop->array_traversal \| rule: for (int i = 0; i < a.length; i++) gives i every valid index exactly once, in increasing order. |
| pre:indexing->array_traversal \| rule: A traversal uses the loop variable i as the index, so a[i] reaches a different element on each pass. |
| pre:length_field->array_traversal \| rule: A traversal loop runs its index from 0 while it is below a.length, so it visits every element once. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
pre:for_loop->array_traversal (0.70), pre:indexing->array_traversal (0.30)
```
Kept by pruning: pre:for_loop->array_traversal (0.70), pre:indexing->array_traversal (0.30)

Label prompt for concept edge pre:for_loop->array_traversal (for_loop -> array_traversal, prerequisite):
> for (int i = 0; i < a.length; i++) gives i every valid index exactly once, in increasing order.

Model's reply:
```
Label: confirmed
Clauses: 1, 2, 3
Confidence: 0.9
```

Label prompt for concept edge pre:indexing->array_traversal (indexing -> array_traversal, prerequisite):
> A traversal uses the loop variable i as the index, so a[i] reaches a different element on each pass.

Model's reply:
```
Label: confirmed
Clauses: 2
Confidence: 0.8
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| pre:for_loop->array_traversal | confirmed | 0.7 | 0.9 | 0.63 | c1, c2, c3 | 1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| pre:indexing->array_traversal | confirmed | 0.3 | 0.8 | 0.24 | c2 | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back |

#### array_reversal, concept edges: 2 edges offered
Edges offered:
| edge |
|---|
| pre:array_exchange->array_reversal \| rule: Reversal exchanges a[i] with a[N-1-i] for each i in the first half of the array. |
| pre:array_traversal->array_reversal \| rule: Reversal traverses only the first half of the array (i < N/2), exchanging each a[i] with its mirror a[N-1-i]. |
| pre:length_field->array_reversal \| rule: Reversal pairs a[i] with a[a.length-1-i], counting back from the last index a.length-1. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
pre:array_exchange->array_reversal (0.75), pre:length_field->array_reversal (0.25)
```
Kept by pruning: pre:array_exchange->array_reversal (0.75), pre:length_field->array_reversal (0.25)

Label prompt for concept edge pre:array_exchange->array_reversal (array_exchange -> array_reversal, prerequisite):
> Reversal exchanges a[i] with a[N-1-i] for each i in the first half of the array.

Model's reply:
```
Label: confirmed
Clauses: 2, 3
Confidence: 0.95
```

Label prompt for concept edge pre:length_field->array_reversal (length_field -> array_reversal, prerequisite):
> Reversal pairs a[i] with a[a.length-1-i], counting back from the last index a.length-1.

Model's reply:
```
Label: confirmed
Clauses: 2
Confidence: 0.85
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| pre:array_exchange->array_reversal | confirmed | 0.75 | 0.95 | 0.71 | c2, c3 | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| pre:length_field->array_reversal | confirmed | 0.25 | 0.85 | 0.21 | c2 | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back |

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
mis:loop_variable->LoopOutputSameEachPass (0.50), mis:loop_variable->LoopVariableLimitsValues (0.25), mis:loop_variable->LoopUpdateChangesDirection (0.25)
```
Kept by pruning: mis:loop_variable->LoopOutputSameEachPass (0.50), mis:loop_variable->LoopVariableLimitsValues (0.25), mis:loop_variable->LoopUpdateChangesDirection (0.25)

Label prompt for the misconception / error edges (judged together). The model saw the program, the question, the numbered clauses, and these edges with their wrong rule and right rule:
| edge |
|---|
| mis:loop_variable->LoopOutputSameEachPass \| wrong rule: A loop prints the same thing on every pass; the changing loop variable does not affect what the body does. \| right rule: The body uses the current value of the loop variable, so its output can differ on each pass. |
| mis:loop_variable->LoopVariableLimitsValues \| wrong rule: The range of the loop variable limits the values that can be read or printed inside the loop. \| right rule: The loop variable only counts passes; other values read or printed in the body are not bounded by it. |
| mis:loop_variable->LoopUpdateChangesDirection \| wrong rule: The update of the loop variable can change from pass to pass (e.g. switch direction) although the code is the same. \| right rule: The update expression is the same on every pass; the loop variable changes by the rule written in the update. |
Model's reply:
```
mis:loop_variable->LoopOutputSameEachPass | correct | clauses: 2 | confidence: 0.85
mis:loop_variable->LoopVariableLimitsValues | not applied | clauses: none | confidence: 0.8
mis:loop_variable->LoopUpdateChangesDirection | not applied | clauses: none | confidence: 0.7
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| mis:loop_variable->LoopOutputSameEachPass | correct | 0.5 | 0.85 | 0.42 | c2 | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back |
| mis:loop_variable->LoopVariableLimitsValues | not applied |  |  | 0.0 |  |  |
| mis:loop_variable->LoopUpdateChangesDirection | not applied |  |  | 0.0 |  |  |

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
{lvl:loop_variable@L2#1 (Score: 0.4)}
{lvl:loop_variable@L4#0 (Score: 0.35)}
{lvl:loop_variable@L2#0 (Score: 0.25)}
```
Kept by pruning: lvl:loop_variable@L2#1 (0.40), lvl:loop_variable@L4#0 (0.35), lvl:loop_variable@L2#0 (0.25)

Label prompt for level way lvl:loop_variable@L2#1 (the model saw only the concept, the way's name 'output prediction' and its text; no level):
> Across passes the loop variable takes a predictable sequence of values, e.g. 4, 5, ..., 10 in TenHellos, and after a while loop it holds the first value that failed the test (11).

Model's reply:
```
Label: shown
Clauses: 2
Confidence: 0.75
```

Label prompt for level way lvl:loop_variable@L4#0 (the model saw the concept, the way's name 'predict a change', its text, where the way stops and whether the words must be correct; no level):
> Shifting the start and the bound by the same amount keeps the number of passes but changes the values the body sees; assigning to the loop variable inside the body changes the pass count.
>
> Where this way stops: Re-tracing the changed code value by value is L2 on the new code. Adapting given code to a familiar variant may be only relational.

Model's reply:
```
Label: not shown
Clauses: none
Confidence: 0.7
```

Label prompt for level way lvl:loop_variable@L2#0 (the model saw only the concept, the way's name 'line by line trace' and its text; no level):
> Its value is set by the init, read by the test, read by the body, then changed by the update, and the cycle repeats; the body sees the value set by the previous update.

Model's reply:
```
Label: shown
Clauses: 2
Confidence: 0.75
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| lvl:loop_variable@L2#1 | shown | 0.4 | 0.75 | 0.3 | c2 | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back |
| lvl:loop_variable@L4#0 | not applied |  |  | 0.0 |  |  |
| lvl:loop_variable@L2#0 | shown | 0.25 | 0.75 | 0.19 | c2 | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back |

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
Clauses: 2, 3
Confidence: 0.85
```

Label prompt for concept edge pre:loop_control->increment_operators (loop_control -> increment_operators, prerequisite):
> The loop update i = i + 1 comes first; ++ (and +=) are then introduced as shorthand for that update.

Model's reply:
```
Label: not applied
Clauses: none
Confidence: 0.6
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| pre:loop_control->for_loop | confirmed | 0.85 | 0.85 | 0.72 | c2, c3 | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| pre:loop_control->increment_operators | not applied |  |  | 0.0 |  |  |

#### length_field, misconceptions: 2 edges offered
Edges offered:
| edge |
|---|
| mis:length_field->ArrayHasLengthMethod \| wrong rule: The size of an array is found by calling a.length(). \| right rule: An array's size is the field a.length, written without parentheses. |
| mis:length_field->ArrayLengthCannotBeZero \| wrong rule: An array cannot have length 0. \| right rule: new int[0] is a legal array of length 0. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{mis:length_field->ArrayHasLengthMethod (Score: 0.9)}
{mis:length_field->ArrayLengthCannotBeZero (Score: 0.1)}
```
Kept by pruning: mis:length_field->ArrayHasLengthMethod (0.90), mis:length_field->ArrayLengthCannotBeZero (0.10)

Label prompt for the misconception / error edges (judged together). The model saw the program, the question, the numbered clauses, and these edges with their wrong rule and right rule:
| edge |
|---|
| mis:length_field->ArrayHasLengthMethod \| wrong rule: The size of an array is found by calling a.length(). \| right rule: An array's size is the field a.length, written without parentheses. |
| mis:length_field->ArrayLengthCannotBeZero \| wrong rule: An array cannot have length 0. \| right rule: new int[0] is a legal array of length 0. |
Model's reply:
```
mis:length_field->ArrayHasLengthMethod | correct | clauses: 3 | confidence: 0.75
mis:length_field->ArrayLengthCannotBeZero | not applied | clauses: none | confidence: 0.95
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| mis:length_field->ArrayHasLengthMethod | correct | 0.9 | 0.75 | 0.68 | c3 | The loop should only run while i < a.length / 2 |
| mis:length_field->ArrayLengthCannotBeZero | not applied |  |  | 0.0 |  |  |

#### length_field, level ways: 15 edges offered
Edges offered:
| edge |
|---|
| lvl:length_field@L0#0 \| level L0 way everyday_reading: Folk meaning: 'length' is something you ask for, like s.length() for a String, and in everyday counting 'length 10' suggests the last item is number 10. Java rule: a.length is a final field written without parentheses, equal to the number of elements, so the last index is a.length-1. |
| lvl:length_field@L0#2 \| level L0 way inconsistent_trace: Points to LT: a.length is read every time the loop test i < a.length runs. Inconsistent application: the trace uses a.length as the last valid index on some passes (as if the test were <=). (here mixing in: "you call length() instead of using the length field") |
| lvl:length_field@L1#0 \| level L1 way names_the_element: Identity: a.length is the public final instance field that every array has, holding its number of elements. |
| lvl:length_field@L1#1 \| level L1 way states_the_rule: Declarative: the length of array a is written a.length (no parentheses); it equals the size given at creation, may be zero, cannot be assigned, and the last element is a[a.length-1]. |
| lvl:length_field@L2#0 \| level L2 way line_by_line_trace: Sequencing: a is evaluated first (a null a throws NullPointerException), then the length field of the array a refers to now is read. In 'for (int i = 0; i < a.length; i++)' it is re-read at each test. |
| lvl:length_field@L2#1 \| level L2 way output_prediction: Result: an int >= 0 equal to the number of elements: new double[8].length is 8, {1, 2, 3}.length is 3, and the last element is a[a.length-1]. |
| lvl:length_field@L2#2 \| level L2 way one_step_execution: State transition: reading a.length changes nothing. Assigning 'a.length = 5' is impossible (a final field), so only making a refer to a different array changes the value later read as a.length. |
| lvl:length_field@L3#0 \| level L3 way relation_to_neighbour: The n given to new becomes a.length and stays fixed for that array object. |
| lvl:length_field@L3#1 \| level L3 way relation_to_neighbour: args is an ordinary String[], so args.length is its length field and counts the command-line arguments (0 when none are typed). |
| lvl:length_field@L3#2 \| level L3 way purpose_of_the_whole: Plan/role: a fixed value (Sajaniemi) that lets code adapt to any array size instead of a hard-coded magic number, e.g. loop bounds and the last element. |
| lvl:length_field@L4#0 \| level L4 way predict_a_change: Conservation: for a given array object a.length never changes, so loops bounded by a.length stay correct when the array is created with a different size. Reassigning a to another array changes a.length. |
| lvl:length_field@L4#1 \| level L4 way transfer_to_a_new_program: Applicability: use a.length wherever code must follow the array's real size (loop bounds, last element, copying); use a[i].length for each row of a possibly ragged 2-D array; use s.length() for Strings. |
| lvl:length_field@L4#2 \| level L4 way diagnose_an_error: rule broken: length is a field, not a method. Kind: compile-time. Trigger class: a.length() is written for an array (cannot find symbol: method length()) |
| lvl:length_field@L4#3 \| level L4 way diagnose_an_error: rule broken: length is final and cannot be assigned. Kind: compile-time. Trigger class: 'a.length = n;' (cannot assign a value to final variable length) |
| lvl:length_field@L4#4 \| level L4 way diagnose_an_error: rule broken: The last valid index is a.length-1. Kind: run-time exception. Trigger class: a[a.length] or a loop with i <= a.length (ArrayIndexOutOfBoundsException) |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{lvl:length_field@L2#0 (Score: 0.4)}
{lvl:length_field@L4#1 (Score: 0.35)}
{lvl:length_field@L3#2 (Score: 0.25)}
```
Kept by pruning: lvl:length_field@L2#0 (0.40), lvl:length_field@L4#1 (0.35), lvl:length_field@L3#2 (0.25)

Label prompt for level way lvl:length_field@L2#0 (the model saw only the concept, the way's name 'line by line trace' and its text; no level):
> Sequencing: a is evaluated first (a null a throws NullPointerException), then the length field of the array a refers to now is read. In 'for (int i = 0; i < a.length; i++)' it is re-read at each test.

Model's reply:
```
Label: not shown
Clauses: none
Confidence: 0.7
```

Label prompt for level way lvl:length_field@L4#1 (the model saw the concept, the way's name 'transfer to a new program', its text, where the way stops and whether the words must be correct; no level):
> Applicability: use a.length wherever code must follow the array's real size (loop bounds, last element, copying); use a[i].length for each row of a possibly ragged 2-D array; use s.length() for Strings.
>
> Where this way stops: Reproducing or slightly varying a familiar program is L1 to L3.

Model's reply:
```
Label: not shown
Clauses: none
Confidence: 0.75
```

Label prompt for level way lvl:length_field@L3#2 (the model saw the concept, the way's name 'purpose of the whole', its text, where the way stops and whether the words must be correct; no level):
> Plan/role: a fixed value (Sajaniemi) that lets code adapt to any array size instead of a hard-coded magic number, e.g. loop bounds and the last element.
>
> Where this way stops: Narrating the lines is L2. A purpose induced from a few traced cases is L2. A wrong purpose is still L3, but with an error.

Model's reply:
```
Label: not shown
Clauses: none
Confidence: 0.7
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| lvl:length_field@L2#0 | not applied |  |  | 0.0 |  |  |
| lvl:length_field@L4#1 | not applied |  |  | 0.0 |  |  |
| lvl:length_field@L3#2 | not applied |  |  | 0.0 |  |  |

**Kept on a path at this depth** (best N in tiers: held misconception / broken edge, then held error, then correct / confirmed / shown):

pre:loop_control->for_loop [confirmed, tier 2, 0.72], pre:array_exchange->array_reversal [confirmed, tier 2, 0.71], mis:length_field->ArrayHasLengthMethod [correct, tier 2, 0.68]

reached across pre:loop_control->for_loop, entered next: for_loop

reached across pre:array_exchange->array_reversal, entered next: array_exchange

**Clause coverage after this depth:**
| clause | text | covered by |
|---|---|---|
| c1 | 1 2 3 4, unchanged | mis:array_reversal->ReverseFullLength |
| c2 | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back | mis:array_reversal->ReverseFullLength |
| c3 | The loop should only run while i < a.length / 2 | mis:array_reversal->ReverseFullLength |

**Graph check, not yet read (the walk may not stop while these remain):** own edges of array_exchange, own edges of for_loop, pre:array_initializer->length_field

Figure 6 (the graph after depth 3): C:\Users\magnu\OneDrive\Desktop\ES_VIterbi_Personalized_Learning\results\viewer\MY37_figure06.png

### Depth 4: current concepts 'for_loop', 'array_exchange'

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
err:for_loop->WrongIterationCount (0.60), mis:for_loop->IdiomOverridesCode (0.25), mis:for_loop->ForIsConditional (0.15)
```
Kept by pruning: err:for_loop->WrongIterationCount (0.60), mis:for_loop->IdiomOverridesCode (0.25), mis:for_loop->ForIsConditional (0.15)

Label prompt for the misconception / error edges (judged together). The model saw the program, the question, the numbered clauses, and these edges with their wrong rule and right rule:
| edge |
|---|
| err:for_loop->WrongIterationCount \| wrong rule: Updates the loop counter so that the loop runs the wrong number of times. \| right rule: The init, test and update together decide the number of passes; trace them to check the count. |
| mis:for_loop->IdiomOverridesCode \| wrong rule: An array loop processes the whole array from index 0 to length-1 and increments its index at the end of the body, whatever the code says. \| right rule: The loop visits exactly the indices that its initialisation, guard and update produce, in the order in which its statements are written. |
| mis:for_loop->ForIsConditional \| wrong rule: The body of a for statement executes at most once. \| right rule: The body of a for statement runs once for every pass on which the condition is true, which can be many times. |
Model's reply:
```
err:for_loop->WrongIterationCount | correct | clauses: 2, 3 | confidence: 0.85
mis:for_loop->IdiomOverridesCode | not applied | clauses: none | confidence: 0.75
mis:for_loop->ForIsConditional | correct | clauses: 1, 2 | confidence: 0.8
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| err:for_loop->WrongIterationCount | correct | 0.6 | 0.85 | 0.51 | c2, c3 | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| mis:for_loop->IdiomOverridesCode | not applied |  |  | 0.0 |  |  |
| mis:for_loop->ForIsConditional | correct | 0.15 | 0.8 | 0.12 | c1, c2 | 1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back |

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
{lvl:for_loop@L4#5 (Score: 0.5)}
{lvl:for_loop@L2#0 (Score: 0.3)}
{lvl:for_loop@L3#2 (Score: 0.2)}
```
Kept by pruning: lvl:for_loop@L4#5 (0.50), lvl:for_loop@L2#0 (0.30), lvl:for_loop@L3#2 (0.20)

Label prompt for level way lvl:for_loop@L4#5 (the model saw the concept, the way's name 'diagnose an error', its text, where the way stops and whether the words must be correct; no level):
> rule broken: The number of passes is fixed by the init, the test and the update together. Kind: silent logic error. Trigger class: Wrong start value, < vs <=, a wrong step, or an extra update of the counter in the body (or outside the loop): the loop runs too few or too many passes (off by one, or skips values).
>
> Where this way stops: Locating and fixing the mistake for one given failing case is L3. A compiler-flagged slip fixed from the message is weak evidence.

Model's reply:
```
Label: shown
Clauses: 2, 3
Confidence: 0.8
```

Label prompt for level way lvl:for_loop@L2#0 (the model saw only the concept, the way's name 'line by line trace' and its text; no level):
> Run the initializer once; then repeatedly: test the condition (stop if false), execute the body, run the update.

Model's reply:
```
Label: shown
Clauses: 2, 3
Confidence: 0.8
```

Label prompt for level way lvl:for_loop@L3#2 (the model saw the concept, the way's name 'relation to neighbour', its text, where the way stops and whether the words must be correct; no level):
> for (int i = 0; i < N; i++) gives i each valid index 0..N-1 exactly once in increasing order, the standard way to process every array element.
>
> Where this way stops: Two correct but separate rules are L1. Executing the two in sequence is L2. A relational answer may be correct or a relational error.

Model's reply:
```
Label: shown
Clauses: 2, 3
Confidence: 0.8
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| lvl:for_loop@L4#5 | shown | 0.5 | 0.8 | 0.4 | c2, c3 | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| lvl:for_loop@L2#0 | shown | 0.3 | 0.8 | 0.24 | c2, c3 | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| lvl:for_loop@L3#2 | shown | 0.2 | 0.8 | 0.16 | c2, c3 | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |

#### array_exchange, misconceptions: 1 edges offered
Edges offered:
| edge |
|---|
| mis:array_exchange->SwapWithoutTemp \| wrong rule: a[i] = a[j]; a[j] = a[i]; exchanges the two values. \| right rule: A temporary variable must save a[i] before it is overwritten. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{mis:array_exchange->SwapWithoutTemp (Score: 1.0)}
```
Kept by pruning: mis:array_exchange->SwapWithoutTemp (1.00)

Label prompt for the misconception / error edges (judged together). The model saw the program, the question, the numbered clauses, and these edges with their wrong rule and right rule:
| edge |
|---|
| mis:array_exchange->SwapWithoutTemp \| wrong rule: a[i] = a[j]; a[j] = a[i]; exchanges the two values. \| right rule: A temporary variable must save a[i] before it is overwritten. |
Model's reply:
```
mis:array_exchange->SwapWithoutTemp | not applied | clauses: none | confidence: 0.8
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| mis:array_exchange->SwapWithoutTemp | not applied |  |  | 0.0 |  |  |

#### array_exchange, level ways: 17 edges offered
Edges offered:
| edge |
|---|
| lvl:array_exchange@L0#0 \| level L0 way everyday_reading: Folk meaning: in everyday life two people swap objects simultaneously, and in maths 'a = b, b = a' reads as a symmetric relation. Java rule: assignments run one at a time, so the first overwrites a value that must be saved in a temporary first. |
| lvl:array_exchange@L0#2 \| level L0 way inconsistent_trace: Points to LT: save a[i] in t, copy a[j] into a[i], copy t into a[j], in that order. Inconsistent application: the trace performs the second assignment with the old a[i] (as if both happened at once) on some passes. (here mixing in: "a[i] = a[j]; a[j] = a[i]; exchanges the two values") |
| lvl:array_exchange@L1#0 \| level L1 way names_the_element: Identity: the exchange idiom, three assignments through a temporary variable that trade the values of two array elements. |
| lvl:array_exchange@L1#1 \| level L1 way states_the_rule: Declarative: T t = a[i]; a[i] = a[j]; a[j] = t; where t has the element type T. |
| lvl:array_exchange@L2#0 \| level L2 way line_by_line_trace: Sequencing: (1) t receives a[i]; (2) a[i] receives a[j]; (3) a[j] receives t. Each statement uses the state left by the previous one. |
| lvl:array_exchange@L2#1 \| level L2 way output_prediction: Result: the values at i and j have traded places. With i = 1 and j = 4 in the deck, 3 of Clubs ends in deck[1] and 2 of Diamonds in deck[4]. |
| lvl:array_exchange@L2#2 \| level L2 way one_step_execution: State transition: exactly two elements (and t) change; when i == j nothing changes. |
| lvl:array_exchange@L3#0 \| level L3 way relation_to_neighbour: The exchange reads and writes elements only through their indices a[i] and a[j], which must both be in bounds. |
| lvl:array_exchange@L3#1 \| level L3 way relation_to_neighbour: Each of the three steps is an ordinary assignment whose left side is a single variable (here an array element), executed in order. |
| lvl:array_exchange@L3#2 \| level L3 way relation_to_neighbour: Shuffling is a loop of exchanges with random partner positions; using exchanges guarantees the same cards before and after. |
| lvl:array_exchange@L3#3 \| level L3 way relation_to_neighbour: Reversal exchanges a[i] with a[N-1-i] for each i in the first half. |
| lvl:array_exchange@L3#4 \| level L3 way purpose_of_the_whole: Plan/role: t is a Sajaniemi temporary. The exchange reorders an array (the array as organizer) without changing its set of values, the building block of shuffling, reversing and sorting. |
| lvl:array_exchange@L4#0 \| level L4 way predict_a_change: Conservation: the set of values in the array is unchanged; doing the same exchange again restores the original order; i == j leaves the array unchanged. Changing the order of the three statements breaks it. |
| lvl:array_exchange@L4#1 \| level L4 way transfer_to_a_new_program: Applicability: use the exchange whenever two elements must change places (shuffle, reverse, sort, permute). It is not a copy: to duplicate a value, use one assignment. |
| lvl:array_exchange@L4#2 \| level L4 way diagnose_an_error: rule broken: The old value must be saved before it is overwritten. Kind: silent logic error. Trigger class: a[i] = a[j]; a[j] = a[i]; (or the three statements reordered), with a[i] != a[j], leaves both elements equal to the old a[j] |
| lvl:array_exchange@L4#3 \| level L4 way diagnose_an_error: rule broken: The temporary must have the element type. Kind: compile-time. Trigger class: int t = deck[i]; for a String[] deck (incompatible types) |
| lvl:array_exchange@L4#4 \| level L4 way diagnose_an_error: rule broken: Both indices must be legal. Kind: run-time exception. Trigger class: i or j outside 0..a.length-1 (ArrayIndexOutOfBoundsException) |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{lvl:array_exchange@L4#0 (Score: 0.45)}
{lvl:array_exchange@L3#3 (Score: 0.4)}
{lvl:array_exchange@L2#1 (Score: 0.15)}
```
Kept by pruning: lvl:array_exchange@L4#0 (0.45), lvl:array_exchange@L3#3 (0.40), lvl:array_exchange@L2#1 (0.15)

Label prompt for level way lvl:array_exchange@L4#0 (the model saw the concept, the way's name 'predict a change', its text, where the way stops and whether the words must be correct; no level):
> Conservation: the set of values in the array is unchanged; doing the same exchange again restores the original order; i == j leaves the array unchanged. Changing the order of the three statements breaks it.
>
> Where this way stops: Re-tracing the changed code value by value is L2 on the new code. Adapting given code to a familiar variant may be only relational.

Model's reply:
```
Label: shown
Clauses: 2
Confidence: 0.8
```

Label prompt for level way lvl:array_exchange@L3#3 (the model saw the concept, the way's name 'relation to neighbour', its text, where the way stops and whether the words must be correct; no level):
> Reversal exchanges a[i] with a[N-1-i] for each i in the first half.
>
> Where this way stops: Two correct but separate rules are L1. Executing the two in sequence is L2. A relational answer may be correct or a relational error.

Model's reply:
```
Label: shown
Clauses: 2, 3
Confidence: 0.8
```

Label prompt for level way lvl:array_exchange@L2#1 (the model saw only the concept, the way's name 'output prediction' and its text; no level):
> Result: the values at i and j have traded places. With i = 1 and j = 4 in the deck, 3 of Clubs ends in deck[1] and 2 of Diamonds in deck[4].

Model's reply:
```
Label: shown
Clauses: 2
Confidence: 0.7
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| lvl:array_exchange@L4#0 | shown | 0.45 | 0.8 | 0.36 | c2 | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back |
| lvl:array_exchange@L3#3 | shown | 0.4 | 0.8 | 0.32 | c2, c3 | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| lvl:array_exchange@L2#1 | shown | 0.15 | 0.7 | 0.1 | c2 | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back |

**Kept on a path at this depth** (best N in tiers: held misconception / broken edge, then held error, then correct / confirmed / shown):

err:for_loop->WrongIterationCount [correct, tier 2, 0.51], lvl:for_loop@L4#5 [shown, tier 2, 0.40], lvl:array_exchange@L4#0 [shown, tier 2, 0.36]

**Clause coverage after this depth:**
| clause | text | covered by |
|---|---|---|
| c1 | 1 2 3 4, unchanged | mis:array_reversal->ReverseFullLength |
| c2 | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back | mis:array_reversal->ReverseFullLength |
| c3 | The loop should only run while i < a.length / 2 | mis:array_reversal->ReverseFullLength |

**Graph check, not yet read (the walk may not stop while these remain):** pre:array_initializer->length_field, pre:assignment->array_exchange, pre:for_loop->loop_body, pre:for_loop->loop_scope, pre:indexing->array_exchange

Figure 7 (the graph after depth 4): C:\Users\magnu\OneDrive\Desktop\ES_VIterbi_Personalized_Learning\results\viewer\MY37_figure07.png

## 4. Diagnosis (rules over the labelled graph, no model)
Root-cause walk: held on [], broken at [], prerequisites {'expression': ['arithmetic_operators'], 'array_initializer': ['array_declaration'], 'array_reversal': ['array_exchange', 'array_traversal', 'length_field'], 'indexing': ['array_initializer'], 'length_field': ['array_initializer'], 'array_exchange': ['assignment', 'indexing'], 'increment_operators': ['assignment', 'loop_control'], 'boolean_expression': ['comparison_operators'], 'array_declaration': ['data_structure'], 'data_structure': ['data_type'], 'comparison_operators': ['expression'], 'array_traversal': ['for_loop', 'indexing', 'length_field'], 'loop_body': ['for_loop'], 'loop_scope': ['for_loop'], 'array_bounds': ['indexing'], 'for_loop': ['loop_control'], 'loop_control': ['loop_variable'], 'control_flow': ['statement'], 'print': ['statement', 'string_literal']}
- array_exchange: L3 via predict_a_change "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back"
- array_reversal: L3 via diagnose_an_error "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2"
- array_traversal: L3 via relation_to_neighbour "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2"
- for_loop: L3 via diagnose_an_error "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2"
- loop_control: L3 via diagnose_an_error "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2"
- loop_variable: L2 via output_prediction "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back"

**Stop:** max depth at depth 4; prompts {'prune': 20, 'label': 43}, fresh model calls 1, cache hits 63

### Held misconceptions
(none)

### Broken concept edges
(none)

### Root cause: none

### Level per concept
| concept | level | way | misconception | source | quote | rule | also | note |
|---|---|---|---|---|---|---|---|---|
| array_exchange | L3 | predict_a_change |  | level_way | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back |  | L3 relation_to_neighbour, L2 output_prediction |  |
| array_reversal | L3 | diagnose_an_error |  | level_way | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |  | L3 predict_a_change, L3 relation_to_neighbour |  |
| array_traversal | L3 | relation_to_neighbour |  | level_way | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |  | L2 output_prediction, L2 line_by_line_trace |  |
| for_loop | L3 | diagnose_an_error |  | level_way | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |  | L3 relation_to_neighbour, L2 line_by_line_trace |  |
| loop_control | L3 | diagnose_an_error |  | level_way | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |  | L3 relation_to_neighbour, L2 output_prediction |  |
| loop_variable | L2 | output_prediction |  | level_way | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back |  | L2 line_by_line_trace |  |

### Overall level: L3

### The L4 check (after the overall level; this project's own step)

Base level (the rule of overall_level.py: a held mistake -> L0, otherwise the largest share): **L3**

The base level is L3, so the answer is checked once against the question. Scope of the question (what the code and the question contain): concepts arithmetic_operators, array_bounds, array_declaration, array_exchange, array_initializer, array_reversal, array_traversal, assignment, block, boolean_expression, comparison_operators, control_flow, data_structure, data_type, declaration, expression, for_loop, identifier, increment_operators, indexing, int, length_field, literal, loop_body, loop_control, loop_scope, loop_variable, primitive_type, print, standard_output, statement, string_concatenation, string_literal, variable; code elements `" ( ) + ++ , - . ; < = System [ ] a for i int length out print t { }`

Every L4 way of every component was put to the model in one question (beyond / within / not shown). A beyond label counts only with a confidence above the floor, on clauses that are not all clauses of a held misconception, and when the rules find something new in its clauses:
| concept | way | label | clauses | confidence | new thing (model) | new kinds (rules) | counts | why |
|---|---|---|---|---|---|---|---|---|
| array_exchange | predict a change | within | c2 | 0.75 |  |  | no | within |
| array_exchange | transfer to a new program | not shown |  | 0.85 |  |  | no | not shown |
| array_exchange | diagnose an error | not shown |  | 0.9 |  |  | no | not shown |
| array_exchange | diagnose an error | not shown |  | 0.95 |  |  | no | not shown |
| array_exchange | diagnose an error | not shown |  | 0.95 |  |  | no | not shown |
| array_reversal | predict a change | within | c1, c2 | 0.75 |  |  | no | within |
| array_reversal | transfer to a new program | not shown |  | 0.9 |  |  | no | not shown |
| array_reversal | diagnose an error | beyond | c2, c3 | 0.6 | the corrected bound i < a.length / 2 |  | no | beyond, but confidence 0.60 is not above 0.60 |
| array_reversal | diagnose an error | not shown |  | 0.95 |  |  | no | not shown |
| array_reversal | diagnose an error | not shown |  | 0.9 |  |  | no | not shown |
| array_traversal | predict a change | not shown |  | 0.85 |  |  | no | not shown |
| array_traversal | diagnose an error | not shown |  | 0.95 |  |  | no | not shown |
| array_traversal | transfer to a new program | not shown |  | 0.9 |  |  | no | not shown |
| array_traversal | diagnose an error | not shown |  | 0.95 |  |  | no | not shown |
| array_traversal | diagnose an error | not shown |  | 0.85 |  |  | no | not shown |
| array_traversal | diagnose an error | not shown |  | 0.95 |  |  | no | not shown |
| for_loop | predict a change | not shown |  | 0.9 |  |  | no | not shown |
| for_loop | diagnose an error | not shown |  | 0.95 |  |  | no | not shown |
| for_loop | diagnose an error | not shown |  | 0.95 |  |  | no | not shown |
| for_loop | transfer to a new program | not shown |  | 0.9 |  |  | no | not shown |
| for_loop | diagnose an error | not shown |  | 0.95 |  |  | no | not shown |
| for_loop | diagnose an error | within | c2, c3 | 0.5 |  |  | no | within |
| for_loop | diagnose an error | not shown |  | 0.95 |  |  | no | not shown |
| for_loop | diagnose an error | not shown |  | 0.95 |  |  | no | not shown |
| loop_control | predict a change | not shown |  | 0.7 |  |  | no | not shown |
| loop_control | diagnose an error | within | c2, c3 | 0.5 |  |  | no | within |
| loop_control | transfer to a new program | not shown |  | 0.9 |  |  | no | not shown |
| loop_control | diagnose an error | not shown |  | 0.95 |  |  | no | not shown |
| loop_control | diagnose an error | not shown |  | 0.95 |  |  | no | not shown |
| loop_variable | predict a change | not shown |  | 0.9 |  |  | no | not shown |
| loop_variable | transfer to a new program | not shown |  | 0.9 |  |  | no | not shown |
| loop_variable | diagnose an error | not shown |  | 0.9 |  |  | no | not shown |

**Final overall level: L3** (decided by: largest share)

Clause coverage (final):
| clause | covered by |
|---|---|
| 1 2 3 4, unchanged | mis:array_reversal->ReverseFullLength |
| Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back | mis:array_reversal->ReverseFullLength |
| The loop should only run while i < a.length / 2 | mis:array_reversal->ReverseFullLength |

Figure 8 (final picture): C:\Users\magnu\OneDrive\Desktop\ES_VIterbi_Personalized_Learning\results\viewer\MY37_figure08.png

## 5. Every labelled edge (the evidence list, kept or not)
| depth | source | edge | kind | label | prune_score | confidence | score | clauses | quote |
|---|---|---|---|---|---|---|---|---|---|
| 1 | array_reversal | mis:array_reversal->ReverseFullLength | misconception | correct | 0.9 | 0.95 | 0.855 | [1, 2, 3] | 1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| 1 | array_reversal | lvl:array_reversal@L4#2 | level | shown | 0.6 | 0.8 | 0.48 | [2, 3] | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| 1 | array_reversal | lvl:array_reversal@L4#0 | level | shown | 0.25 | 0.8 | 0.2 | [2, 3] | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| 1 | array_reversal | lvl:array_reversal@L3#1 | level | shown | 0.15 | 0.85 | 0.1275 | [2, 3] | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| 1 | array_traversal | mis:array_traversal->IdiomOverridesCode | misconception | correct | 0.4 | 0.8 | 0.32 | [1, 2] | 1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back |
| 1 | array_traversal | mis:array_traversal->ArrayUseScansAllCells | misconception | correct | 0.35 | 0.8 | 0.28 | [3] | The loop should only run while i < a.length / 2 |
| 1 | array_traversal | mis:array_traversal->ElementBoundToOldIndex | misconception | correct | 0.25 | 0.7 | 0.175 | [2] | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back |
| 1 | array_traversal | lvl:array_traversal@L3#4 | level | shown | 0.6 | 0.85 | 0.51 | [2, 3] | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| 1 | array_traversal | lvl:array_traversal@L2#1 | level | shown | 0.2 | 0.85 | 0.17 | [1, 2] | 1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back |
| 1 | array_traversal | lvl:array_traversal@L2#0 | level | shown | 0.2 | 0.7 | 0.14 | [1, 2] | 1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back |
| 1 | loop_control | err:loop_control->WrongIterationCount | error | correct | 0.6 | 0.9 | 0.54 | [1, 2, 3] | 1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| 1 | loop_control | lvl:loop_control@L4#1 | level | shown | 0.5 | 0.82 | 0.41 | [2, 3] | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| 1 | loop_control | lvl:loop_control@L3#5 | level | shown | 0.3 | 0.8 | 0.24 | [2, 3] | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| 1 | loop_control | lvl:loop_control@L2#1 | level | shown | 0.2 | 0.85 | 0.17 | [2, 3] | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| 2 | array_reversal | pre:array_traversal->array_reversal | prerequisite | confirmed | 0.5 | 0.95 | 0.475 | [1, 2, 3] | 1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| 2 | array_reversal | pre:array_exchange->array_reversal | prerequisite | confirmed | 0.3 | 0.95 | 0.285 | [2, 3] | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| 2 | array_reversal | pre:length_field->array_reversal | prerequisite | confirmed | 0.2 | 0.85 | 0.17 | [2] | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back |
| 2 | array_traversal | pre:length_field->array_traversal | prerequisite | confirmed | 0.45 | 0.85 | 0.3825 | [2, 3] | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| 2 | array_traversal | pre:for_loop->array_traversal | prerequisite | confirmed | 0.35 | 0.9 | 0.315 | [1, 2, 3] | 1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| 2 | array_traversal | pre:indexing->array_traversal | prerequisite | confirmed | 0.2 | 0.8 | 0.16 | [2] | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back |
| 2 | loop_control | pre:loop_variable->loop_control | prerequisite | confirmed | 0.55 | 0.8 | 0.44 | [2, 3] | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| 2 | loop_control | pre:loop_control->for_loop | prerequisite | confirmed | 0.4 | 0.85 | 0.34 | [2, 3] | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| 3 | array_traversal | pre:for_loop->array_traversal | prerequisite | confirmed | 0.7 | 0.9 | 0.63 | [1, 2, 3] | 1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| 3 | array_traversal | pre:indexing->array_traversal | prerequisite | confirmed | 0.3 | 0.8 | 0.24 | [2] | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back |
| 3 | array_reversal | pre:array_exchange->array_reversal | prerequisite | confirmed | 0.75 | 0.95 | 0.7125 | [2, 3] | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| 3 | array_reversal | pre:length_field->array_reversal | prerequisite | confirmed | 0.25 | 0.85 | 0.2125 | [2] | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back |
| 3 | loop_variable | mis:loop_variable->LoopOutputSameEachPass | misconception | correct | 0.5 | 0.85 | 0.425 | [2] | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back |
| 3 | loop_variable | lvl:loop_variable@L2#1 | level | shown | 0.4 | 0.75 | 0.3 | [2] | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back |
| 3 | loop_variable | lvl:loop_variable@L2#0 | level | shown | 0.25 | 0.75 | 0.1875 | [2] | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back |
| 3 | loop_control | pre:loop_control->for_loop | prerequisite | confirmed | 0.85 | 0.85 | 0.7225 | [2, 3] | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| 3 | length_field | mis:length_field->ArrayHasLengthMethod | misconception | correct | 0.9 | 0.75 | 0.675 | [3] | The loop should only run while i < a.length / 2 |
| 4 | for_loop | err:for_loop->WrongIterationCount | error | correct | 0.6 | 0.85 | 0.51 | [2, 3] | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| 4 | for_loop | mis:for_loop->ForIsConditional | misconception | correct | 0.15 | 0.8 | 0.12 | [1, 2] | 1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back |
| 4 | for_loop | lvl:for_loop@L4#5 | level | shown | 0.5 | 0.8 | 0.4 | [2, 3] | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| 4 | for_loop | lvl:for_loop@L2#0 | level | shown | 0.3 | 0.8 | 0.24 | [2, 3] | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| 4 | for_loop | lvl:for_loop@L3#2 | level | shown | 0.2 | 0.8 | 0.16 | [2, 3] | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| 4 | array_exchange | lvl:array_exchange@L4#0 | level | shown | 0.45 | 0.8 | 0.36 | [2] | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back |
| 4 | array_exchange | lvl:array_exchange@L3#3 | level | shown | 0.4 | 0.8 | 0.32 | [2, 3] | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2 |
| 4 | array_exchange | lvl:array_exchange@L2#1 | level | shown | 0.15 | 0.7 | 0.105 | [2] | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back |

## 6. The paths (what the keep step kept, depth by depth)
| depth | source | edge | kind | label | score | clauses |
|---|---|---|---|---|---|---|
| 1 | array_reversal | mis:array_reversal->ReverseFullLength | misconception | correct | 0.855 | [1, 2, 3] |
| 1 | loop_control | err:loop_control->WrongIterationCount | error | correct | 0.54 | [1, 2, 3] |
| 1 | array_traversal | lvl:array_traversal@L3#4 | level | shown | 0.51 | [2, 3] |
| 2 | array_reversal | pre:array_traversal->array_reversal | prerequisite | confirmed | 0.475 | [1, 2, 3] |
| 2 | loop_control | pre:loop_variable->loop_control | prerequisite | confirmed | 0.44 | [2, 3] |
| 2 | array_traversal | pre:length_field->array_traversal | prerequisite | confirmed | 0.3825 | [2, 3] |
| 3 | loop_control | pre:loop_control->for_loop | prerequisite | confirmed | 0.7225 | [2, 3] |
| 3 | array_reversal | pre:array_exchange->array_reversal | prerequisite | confirmed | 0.7125 | [2, 3] |
| 3 | length_field | mis:length_field->ArrayHasLengthMethod | misconception | correct | 0.675 | [3] |
| 4 | for_loop | err:for_loop->WrongIterationCount | error | correct | 0.51 | [2, 3] |
| 4 | for_loop | lvl:for_loop@L4#5 | level | shown | 0.4 | [2, 3] |
| 4 | array_exchange | lvl:array_exchange@L4#0 | level | shown | 0.36 | [2] |

## 7. Raw traversal log
```
clauses: 1 2 3 4, unchanged | Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back | The loop should only run while i < a.length / 2
start: generic concepts whose tagging text occurs in the answer: assignment, expression
start: BM25 of the answer against each tagged concept: array_reversal 27.24 (hits 1), array_traversal 26.53 (hits 2), loop_control 25.01 (hits 1), array_initializer 24.62 (hits 1), for_loop 23.10 (hits 1), length_field 21.59 (hits 1), array_declaration 21.40 (hits 1), indexing 20.44 (hits 1), array_bounds 19.11 (hits 1), string_concatenation 18.89 (hits 1), assignment 18.87 (hits 1), arithmetic_operators 16.65 (hits 1), loop_body 15.48 (hits 1), increment_operators 15.42 (hits 1), array_exchange 13.04 (hits 1), control_flow 12.59 (hits 1), loop_variable 12.53 (hits 1), boolean_expression 10.37 (hits 1), comparison_operators 8.30 (hits 1), loop_scope 8.24 (hits 1), expression 8.17 (hits 2), print 5.36 (hits 2), data_structure 1.09 (hits 1)
start: chosen array_reversal, array_traversal, loop_control
start concepts (3): array_reversal, array_traversal, loop_control
--- depth 1: current concepts ['array_reversal', 'array_traversal', 'loop_control']
  array_reversal (misconceptions): 2 candidates -> kept mis:array_reversal->ReverseFullLength (0.90), mis:array_reversal->OffByOneBound (0.10)
    mis:array_reversal->ReverseFullLength -> correct (0.85) "1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2"
    mis:array_reversal->OffByOneBound -> not applied (0.00) ""
  array_reversal (level ways): 15 candidates -> kept lvl:array_reversal@L4#2 (0.60), lvl:array_reversal@L4#0 (0.25), lvl:array_reversal@L3#1 (0.15)
    lvl:array_reversal@L4#2 -> shown (0.48) "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2"
    lvl:array_reversal@L4#0 -> shown (0.20) "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2"
    lvl:array_reversal@L3#1 -> shown (0.13) "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2"
  array_traversal (misconceptions): 6 candidates -> kept mis:array_traversal->IdiomOverridesCode (0.40), mis:array_traversal->ArrayUseScansAllCells (0.35), mis:array_traversal->ElementBoundToOldIndex (0.25)
    mis:array_traversal->IdiomOverridesCode -> correct (0.32) "1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back"
    mis:array_traversal->ArrayUseScansAllCells -> correct (0.28) "The loop should only run while i < a.length / 2"
    mis:array_traversal->ElementBoundToOldIndex -> correct (0.17) "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back"
  array_traversal (level ways): 22 candidates -> kept lvl:array_traversal@L3#4 (0.60), lvl:array_traversal@L2#1 (0.20), lvl:array_traversal@L2#0 (0.20)
    lvl:array_traversal@L3#4 -> shown (0.51) "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2"
    lvl:array_traversal@L2#1 -> shown (0.17) "1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back"
    lvl:array_traversal@L2#0 -> shown (0.14) "1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back"
  loop_control (misconceptions): 11 candidates -> kept err:loop_control->WrongIterationCount (0.60), mis:loop_control->IdiomOverridesCode (0.25), mis:loop_control->OffByOneBound (0.15)
    err:loop_control->WrongIterationCount -> correct (0.54) "1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2"
    mis:loop_control->IdiomOverridesCode -> not applied (0.00) ""
    mis:loop_control->OffByOneBound -> not applied (0.00) ""
  loop_control (level ways): 19 candidates -> kept lvl:loop_control@L4#1 (0.50), lvl:loop_control@L3#5 (0.30), lvl:loop_control@L2#1 (0.20)
    lvl:loop_control@L4#1 -> shown (0.41) "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2"
    lvl:loop_control@L3#5 -> shown (0.24) "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2"
    lvl:loop_control@L2#1 -> shown (0.17) "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2"
  kept: mis:array_reversal->ReverseFullLength [correct, tier 2, 0.85], err:loop_control->WrongIterationCount [correct, tier 2, 0.54], lvl:array_traversal@L3#4 [shown, tier 2, 0.51]
  clause coverage: c1 <- mis:array_reversal->ReverseFullLength; c2 <- mis:array_reversal->ReverseFullLength; c3 <- mis:array_reversal->ReverseFullLength
  not yet read: pre:array_exchange->array_reversal, pre:array_traversal->array_reversal, pre:for_loop->array_traversal, pre:indexing->array_traversal, pre:length_field->array_reversal, pre:length_field->array_traversal, pre:loop_control->for_loop, pre:loop_control->increment_operators, pre:loop_variable->loop_control
--- depth 2: current concepts ['array_reversal', 'array_traversal', 'loop_control']
  array_reversal (concept edges): 3 candidates -> kept pre:array_traversal->array_reversal (0.50), pre:array_exchange->array_reversal (0.30), pre:length_field->array_reversal (0.20)
    pre:array_traversal->array_reversal -> confirmed (0.47) "1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2"
    pre:array_exchange->array_reversal -> confirmed (0.28) "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2"
    pre:length_field->array_reversal -> confirmed (0.17) "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back"
  array_traversal (concept edges): 3 candidates -> kept pre:length_field->array_traversal (0.45), pre:for_loop->array_traversal (0.35), pre:indexing->array_traversal (0.20)
    pre:length_field->array_traversal -> confirmed (0.38) "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2"
    pre:for_loop->array_traversal -> confirmed (0.32) "1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2"
    pre:indexing->array_traversal -> confirmed (0.16) "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back"
  loop_control (concept edges): 3 candidates -> kept pre:loop_variable->loop_control (0.55), pre:loop_control->for_loop (0.40), pre:loop_control->increment_operators (0.05)
    pre:loop_variable->loop_control -> confirmed (0.44) "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2"
    pre:loop_control->for_loop -> confirmed (0.34) "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2"
    pre:loop_control->increment_operators -> not applied (0.00) ""
  kept: pre:array_traversal->array_reversal [confirmed, tier 2, 0.47], pre:loop_variable->loop_control [confirmed, tier 2, 0.44], pre:length_field->array_traversal [confirmed, tier 2, 0.38]
  reached across pre:loop_variable->loop_control, entered next: loop_variable
  reached across pre:length_field->array_traversal, entered next: length_field
  clause coverage: c1 <- mis:array_reversal->ReverseFullLength; c2 <- mis:array_reversal->ReverseFullLength; c3 <- mis:array_reversal->ReverseFullLength
  not yet read: own edges of length_field, own edges of loop_variable
--- depth 3: current concepts ['array_traversal', 'array_reversal', 'loop_variable', 'loop_control', 'length_field']
  array_traversal (concept edges): 2 candidates -> kept pre:for_loop->array_traversal (0.70), pre:indexing->array_traversal (0.30)
    pre:for_loop->array_traversal -> confirmed (0.63) "1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2"
    pre:indexing->array_traversal -> confirmed (0.24) "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back"
  array_reversal (concept edges): 2 candidates -> kept pre:array_exchange->array_reversal (0.75), pre:length_field->array_reversal (0.25)
    pre:array_exchange->array_reversal -> confirmed (0.71) "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2"
    pre:length_field->array_reversal -> confirmed (0.21) "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back"
  loop_variable (misconceptions): 7 candidates -> kept mis:loop_variable->LoopOutputSameEachPass (0.50), mis:loop_variable->LoopVariableLimitsValues (0.25), mis:loop_variable->LoopUpdateChangesDirection (0.25)
    mis:loop_variable->LoopOutputSameEachPass -> correct (0.42) "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back"
    mis:loop_variable->LoopVariableLimitsValues -> not applied (0.00) ""
    mis:loop_variable->LoopUpdateChangesDirection -> not applied (0.00) ""
  loop_variable (level ways): 13 candidates -> kept lvl:loop_variable@L2#1 (0.40), lvl:loop_variable@L4#0 (0.35), lvl:loop_variable@L2#0 (0.25)
    lvl:loop_variable@L2#1 -> shown (0.30) "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back"
    lvl:loop_variable@L4#0 -> not applied (0.00) ""
    lvl:loop_variable@L2#0 -> shown (0.19) "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back"
  loop_control (concept edges): 2 candidates -> kept pre:loop_control->for_loop (0.85), pre:loop_control->increment_operators (0.15)
    pre:loop_control->for_loop -> confirmed (0.72) "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2"
    pre:loop_control->increment_operators -> not applied (0.00) ""
  length_field (misconceptions): 2 candidates -> kept mis:length_field->ArrayHasLengthMethod (0.90), mis:length_field->ArrayLengthCannotBeZero (0.10)
    mis:length_field->ArrayHasLengthMethod -> correct (0.68) "The loop should only run while i < a.length / 2"
    mis:length_field->ArrayLengthCannotBeZero -> not applied (0.00) ""
  length_field (level ways): 15 candidates -> kept lvl:length_field@L2#0 (0.40), lvl:length_field@L4#1 (0.35), lvl:length_field@L3#2 (0.25)
    lvl:length_field@L2#0 -> not applied (0.00) ""
    lvl:length_field@L4#1 -> not applied (0.00) ""
    lvl:length_field@L3#2 -> not applied (0.00) ""
  kept: pre:loop_control->for_loop [confirmed, tier 2, 0.72], pre:array_exchange->array_reversal [confirmed, tier 2, 0.71], mis:length_field->ArrayHasLengthMethod [correct, tier 2, 0.68]
  reached across pre:loop_control->for_loop, entered next: for_loop
  reached across pre:array_exchange->array_reversal, entered next: array_exchange
  clause coverage: c1 <- mis:array_reversal->ReverseFullLength; c2 <- mis:array_reversal->ReverseFullLength; c3 <- mis:array_reversal->ReverseFullLength
  not yet read: own edges of array_exchange, own edges of for_loop, pre:array_initializer->length_field
--- depth 4: current concepts ['for_loop', 'array_exchange'] (closing round: own edges only)
  for_loop (misconceptions): 20 candidates -> kept err:for_loop->WrongIterationCount (0.60), mis:for_loop->IdiomOverridesCode (0.25), mis:for_loop->ForIsConditional (0.15)
    err:for_loop->WrongIterationCount -> correct (0.51) "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2"
    mis:for_loop->IdiomOverridesCode -> not applied (0.00) ""
    mis:for_loop->ForIsConditional -> correct (0.12) "1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back"
  for_loop (level ways): 24 candidates -> kept lvl:for_loop@L4#5 (0.50), lvl:for_loop@L2#0 (0.30), lvl:for_loop@L3#2 (0.20)
    lvl:for_loop@L4#5 -> shown (0.40) "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2"
    lvl:for_loop@L2#0 -> shown (0.24) "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2"
    lvl:for_loop@L3#2 -> shown (0.16) "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2"
  array_exchange (misconceptions): 1 candidates -> kept mis:array_exchange->SwapWithoutTemp (1.00)
    mis:array_exchange->SwapWithoutTemp -> not applied (0.00) ""
  array_exchange (level ways): 17 candidates -> kept lvl:array_exchange@L4#0 (0.45), lvl:array_exchange@L3#3 (0.40), lvl:array_exchange@L2#1 (0.15)
    lvl:array_exchange@L4#0 -> shown (0.36) "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back"
    lvl:array_exchange@L3#3 -> shown (0.32) "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2"
    lvl:array_exchange@L2#1 -> shown (0.10) "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back"
  kept: err:for_loop->WrongIterationCount [correct, tier 2, 0.51], lvl:for_loop@L4#5 [shown, tier 2, 0.40], lvl:array_exchange@L4#0 [shown, tier 2, 0.36]
  clause coverage: c1 <- mis:array_reversal->ReverseFullLength; c2 <- mis:array_reversal->ReverseFullLength; c3 <- mis:array_reversal->ReverseFullLength
  not yet read: pre:array_initializer->length_field, pre:assignment->array_exchange, pre:for_loop->loop_body, pre:for_loop->loop_scope, pre:indexing->array_exchange
  root-cause walk: held on [], broken at [], prerequisites {'expression': ['arithmetic_operators'], 'array_initializer': ['array_declaration'], 'array_reversal': ['array_exchange', 'array_traversal', 'length_field'], 'indexing': ['array_initializer'], 'length_field': ['array_initializer'], 'array_exchange': ['assignment', 'indexing'], 'increment_operators': ['assignment', 'loop_control'], 'boolean_expression': ['comparison_operators'], 'array_declaration': ['data_structure'], 'data_structure': ['data_type'], 'comparison_operators': ['expression'], 'array_traversal': ['for_loop', 'indexing', 'length_field'], 'loop_body': ['for_loop'], 'loop_scope': ['for_loop'], 'array_bounds': ['indexing'], 'for_loop': ['loop_control'], 'loop_control': ['loop_variable'], 'control_flow': ['statement'], 'print': ['statement', 'string_literal']}
  level array_exchange: L3 via predict_a_change "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back"
  level array_reversal: L3 via diagnose_an_error "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2"
  level array_traversal: L3 via relation_to_neighbour "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2"
  level for_loop: L3 via diagnose_an_error "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2"
  level loop_control: L3 via diagnose_an_error "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2"
  level loop_variable: L2 via output_prediction "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back"
```

## 8. Full diagnosis JSON
```json
{
 "scenario": "MY37",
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
  "1 2 3 4, unchanged",
  "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back",
  "The loop should only run while i < a.length / 2"
 ],
 "start_concepts": [
  "array_reversal",
  "array_traversal",
  "loop_control"
 ],
 "held_misconceptions": [],
 "error_evidence": [],
 "shadowed": [],
 "broken_edges": [],
 "root_cause": null,
 "levels": {
  "array_exchange": {
   "level": "L3",
   "way": "predict_a_change",
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back",
   "edge": "lvl:array_exchange@L4#0",
   "source": "level_way",
   "also_shown": [
    "L3 relation_to_neighbour",
    "L2 output_prediction"
   ]
  },
  "array_reversal": {
   "level": "L3",
   "way": "diagnose_an_error",
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "edge": "lvl:array_reversal@L4#2",
   "source": "level_way",
   "also_shown": [
    "L3 predict_a_change",
    "L3 relation_to_neighbour"
   ]
  },
  "array_traversal": {
   "level": "L3",
   "way": "relation_to_neighbour",
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "edge": "lvl:array_traversal@L3#4",
   "source": "level_way",
   "also_shown": [
    "L2 output_prediction",
    "L2 line_by_line_trace"
   ]
  },
  "for_loop": {
   "level": "L3",
   "way": "diagnose_an_error",
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "edge": "lvl:for_loop@L4#5",
   "source": "level_way",
   "also_shown": [
    "L3 relation_to_neighbour",
    "L2 line_by_line_trace"
   ]
  },
  "loop_control": {
   "level": "L3",
   "way": "diagnose_an_error",
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "edge": "lvl:loop_control@L4#1",
   "source": "level_way",
   "also_shown": [
    "L3 relation_to_neighbour",
    "L2 output_prediction"
   ]
  },
  "loop_variable": {
   "level": "L2",
   "way": "output_prediction",
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back",
   "edge": "lvl:loop_variable@L2#1",
   "source": "level_way",
   "also_shown": [
    "L2 line_by_line_trace"
   ]
  }
 },
 "overall_level": "L3",
 "paths": [
  {
   "depth": 1,
   "source": "array_reversal",
   "edge": "mis:array_reversal->ReverseFullLength",
   "target": "ReverseFullLength",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    1,
    2,
    3
   ],
   "quote": "1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "confidence": 0.95,
   "prune_score": 0.9,
   "score": 0.855,
   "logic": "Reversing an array needs a swap for every one of the n positions.",
   "twin_logic": "Swapping for i < n/2 is enough; going to n undoes the reversal.",
   "role": "primary"
  },
  {
   "depth": 1,
   "source": "loop_control",
   "edge": "err:loop_control->WrongIterationCount",
   "target": "WrongIterationCount",
   "kind": "error",
   "label": "correct",
   "clauses": [
    1,
    2,
    3
   ],
   "quote": "1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "confidence": 0.9,
   "prune_score": 0.6,
   "score": 0.54,
   "logic": "Updates the loop counter so that the loop runs the wrong number of times.",
   "twin_logic": "The init, test and update together decide the number of passes; trace them to check the count.",
   "role": "context"
  },
  {
   "depth": 1,
   "source": "array_traversal",
   "edge": "lvl:array_traversal@L3#4",
   "target": "array_traversal@L3",
   "kind": "level",
   "label": "shown",
   "clauses": [
    2,
    3
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "confidence": 0.85,
   "prune_score": 0.6,
   "score": 0.51,
   "logic": "Reversal traverses only the first half (i < N/2), exchanging each a[i] with its mirror a[N-1-i].",
   "twin_logic": null,
   "level": "L3",
   "way": "relation_to_neighbour"
  },
  {
   "depth": 2,
   "source": "array_reversal",
   "edge": "pre:array_traversal->array_reversal",
   "target": "array_traversal",
   "kind": "prerequisite",
   "label": "confirmed",
   "clauses": [
    1,
    2,
    3
   ],
   "quote": "1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "confidence": 0.95,
   "prune_score": 0.5,
   "score": 0.475,
   "logic": "Reversal traverses only the first half of the array (i < N/2), exchanging each a[i] with its mirror a[N-1-i].",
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
    2,
    3
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "confidence": 0.8,
   "prune_score": 0.55,
   "score": 0.44,
   "logic": "The init, condition and update all act on the loop variable: the init sets it, the condition tests it, the update changes it.",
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
    2,
    3
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "confidence": 0.85,
   "prune_score": 0.45,
   "score": 0.3825,
   "logic": "A traversal loop runs its index from 0 while it is below a.length, so it visits every element once.",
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
    2,
    3
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "confidence": 0.85,
   "prune_score": 0.85,
   "score": 0.7225,
   "logic": "The for header is exactly the three control slots, and the body runs after the test and before the update on each pass.",
   "twin_logic": null
  },
  {
   "depth": 3,
   "source": "array_reversal",
   "edge": "pre:array_exchange->array_reversal",
   "target": "array_exchange",
   "kind": "prerequisite",
   "label": "confirmed",
   "clauses": [
    2,
    3
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "confidence": 0.95,
   "prune_score": 0.75,
   "score": 0.7125,
   "logic": "Reversal exchanges a[i] with a[N-1-i] for each i in the first half of the array.",
   "twin_logic": null
  },
  {
   "depth": 3,
   "source": "length_field",
   "edge": "mis:length_field->ArrayHasLengthMethod",
   "target": "ArrayHasLengthMethod",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    3
   ],
   "quote": "The loop should only run while i < a.length / 2",
   "confidence": 0.75,
   "prune_score": 0.9,
   "score": 0.675,
   "logic": "The size of an array is found by calling a.length().",
   "twin_logic": "An array's size is the field a.length, written without parentheses.",
   "role": "primary"
  },
  {
   "depth": 4,
   "source": "for_loop",
   "edge": "err:for_loop->WrongIterationCount",
   "target": "WrongIterationCount",
   "kind": "error",
   "label": "correct",
   "clauses": [
    2,
    3
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "confidence": 0.85,
   "prune_score": 0.6,
   "score": 0.51,
   "logic": "Updates the loop counter so that the loop runs the wrong number of times.",
   "twin_logic": "The init, test and update together decide the number of passes; trace them to check the count.",
   "role": "primary"
  },
  {
   "depth": 4,
   "source": "for_loop",
   "edge": "lvl:for_loop@L4#5",
   "target": "for_loop@L4",
   "kind": "level",
   "label": "shown",
   "clauses": [
    2,
    3
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "confidence": 0.8,
   "prune_score": 0.5,
   "score": 0.4,
   "logic": "rule broken: The number of passes is fixed by the init, the test and the update together. Kind: silent logic error. Trigger class: Wrong start value, < vs <=, a wrong step, or an extra update of the counter in the body (or outside the loop): the loop runs too few or too many passes (off by one, or skips values).",
   "twin_logic": null,
   "level": "L4",
   "way": "diagnose_an_error"
  },
  {
   "depth": 4,
   "source": "array_exchange",
   "edge": "lvl:array_exchange@L4#0",
   "target": "array_exchange@L4",
   "kind": "level",
   "label": "shown",
   "clauses": [
    2
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back",
   "confidence": 0.8,
   "prune_score": 0.45,
   "score": 0.36,
   "logic": "Conservation: the set of values in the array is unchanged; doing the same exchange again restores the original order; i == j leaves the array unchanged. Changing the order of the three statements breaks it.",
   "twin_logic": null,
   "level": "L4",
   "way": "predict_a_change"
  }
 ],
 "evidence": [
  {
   "depth": 1,
   "source": "array_reversal",
   "edge": "mis:array_reversal->ReverseFullLength",
   "target": "ReverseFullLength",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    1,
    2,
    3
   ],
   "quote": "1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "confidence": 0.95,
   "prune_score": 0.9,
   "score": 0.855,
   "logic": "Reversing an array needs a swap for every one of the n positions.",
   "twin_logic": "Swapping for i < n/2 is enough; going to n undoes the reversal.",
   "role": "primary"
  },
  {
   "depth": 1,
   "source": "array_reversal",
   "edge": "lvl:array_reversal@L4#2",
   "target": "array_reversal@L4",
   "kind": "level",
   "label": "shown",
   "clauses": [
    2,
    3
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "confidence": 0.8,
   "prune_score": 0.6,
   "score": 0.48,
   "logic": "rule broken: Only the first half is traversed. Kind: silent logic error. Trigger class: the loop runs i < N, so every pair is swapped twice and the array ends unchanged",
   "twin_logic": null,
   "level": "L4",
   "way": "diagnose_an_error"
  },
  {
   "depth": 1,
   "source": "array_reversal",
   "edge": "lvl:array_reversal@L4#0",
   "target": "array_reversal@L4",
   "kind": "level",
   "label": "shown",
   "clauses": [
    2,
    3
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "confidence": 0.8,
   "prune_score": 0.25,
   "score": 0.2,
   "logic": "Conservation: the multiset of values is preserved (only exchanges are used). Reversal is its own inverse: reversing twice, or running the loop to N instead of N/2, gives back the original order.",
   "twin_logic": null,
   "level": "L4",
   "way": "predict_a_change"
  },
  {
   "depth": 1,
   "source": "array_reversal",
   "edge": "lvl:array_reversal@L3#1",
   "target": "array_reversal@L3",
   "kind": "level",
   "label": "shown",
   "clauses": [
    2,
    3
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "confidence": 0.85,
   "prune_score": 0.15,
   "score": 0.1275,
   "logic": "Reversal traverses only the first half (i < N/2) while indexing the second half through the mirror index.",
   "twin_logic": null,
   "level": "L3",
   "way": "relation_to_neighbour"
  },
  {
   "depth": 1,
   "source": "array_traversal",
   "edge": "mis:array_traversal->IdiomOverridesCode",
   "target": "IdiomOverridesCode",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    1,
    2
   ],
   "quote": "1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back",
   "confidence": 0.8,
   "prune_score": 0.4,
   "score": 0.32,
   "logic": "An array loop processes the whole array from index 0 to length-1 and increments its index at the end of the body, whatever the code says.",
   "twin_logic": "The loop visits exactly the indices that its initialisation, guard and update produce, in the order in which its statements are written.",
   "role": "primary"
  },
  {
   "depth": 1,
   "source": "array_traversal",
   "edge": "mis:array_traversal->ArrayUseScansAllCells",
   "target": "ArrayUseScansAllCells",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    3
   ],
   "quote": "The loop should only run while i < a.length / 2",
   "confidence": 0.8,
   "prune_score": 0.35,
   "score": 0.28,
   "logic": "Using an array means every cell must be scanned.",
   "twin_logic": "Arrays allow random access: a[i] reaches one element directly, and a loop visits only the elements the task needs.",
   "role": "primary"
  },
  {
   "depth": 1,
   "source": "array_traversal",
   "edge": "mis:array_traversal->ElementBoundToOldIndex",
   "target": "ElementBoundToOldIndex",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    2
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back",
   "confidence": 0.7,
   "prune_score": 0.25,
   "score": 0.175,
   "logic": "After i changes, X[i] still refers to the element at the old value of i.",
   "twin_logic": "a[i] is evaluated with the current value of i each time it is used.",
   "role": "context"
  },
  {
   "depth": 1,
   "source": "array_traversal",
   "edge": "lvl:array_traversal@L3#4",
   "target": "array_traversal@L3",
   "kind": "level",
   "label": "shown",
   "clauses": [
    2,
    3
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "confidence": 0.85,
   "prune_score": 0.6,
   "score": 0.51,
   "logic": "Reversal traverses only the first half (i < N/2), exchanging each a[i] with its mirror a[N-1-i].",
   "twin_logic": null,
   "level": "L3",
   "way": "relation_to_neighbour"
  },
  {
   "depth": 1,
   "source": "array_traversal",
   "edge": "lvl:array_traversal@L2#1",
   "target": "array_traversal@L2",
   "kind": "level",
   "label": "shown",
   "clauses": [
    1,
    2
   ],
   "quote": "1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back",
   "confidence": 0.85,
   "prune_score": 0.2,
   "score": 0.17,
   "logic": "Result: the body runs a.length times, and the result depends on the body. Squaring each element of {1, 2, 3, 4, 5} leaves {1, 4, 9, 16, 25}; summing leaves the total in the accumulator.",
   "twin_logic": null,
   "level": "L2",
   "way": "output_prediction"
  },
  {
   "depth": 1,
   "source": "array_traversal",
   "edge": "lvl:array_traversal@L2#0",
   "target": "array_traversal@L2",
   "kind": "level",
   "label": "shown",
   "clauses": [
    1,
    2
   ],
   "quote": "1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back",
   "confidence": 0.7,
   "prune_score": 0.2,
   "score": 0.14,
   "logic": "Sequencing: i = 0; test i < a.length; body using a[i]; i++; test; ... When i == a.length the test fails and the body is not executed, so a[a.length] is never touched.",
   "twin_logic": null,
   "level": "L2",
   "way": "line_by_line_trace"
  },
  {
   "depth": 1,
   "source": "loop_control",
   "edge": "err:loop_control->WrongIterationCount",
   "target": "WrongIterationCount",
   "kind": "error",
   "label": "correct",
   "clauses": [
    1,
    2,
    3
   ],
   "quote": "1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "confidence": 0.9,
   "prune_score": 0.6,
   "score": 0.54,
   "logic": "Updates the loop counter so that the loop runs the wrong number of times.",
   "twin_logic": "The init, test and update together decide the number of passes; trace them to check the count.",
   "role": "context"
  },
  {
   "depth": 1,
   "source": "loop_control",
   "edge": "lvl:loop_control@L4#1",
   "target": "loop_control@L4",
   "kind": "level",
   "label": "shown",
   "clauses": [
    2,
    3
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "confidence": 0.82,
   "prune_score": 0.5,
   "score": 0.41,
   "logic": "rule broken: The number of passes is fixed by the init, the test and the update together. Kind: silent logic error. Trigger class: Wrong start value, < vs <=, a wrong step, or an extra update of the counter in the body (or outside the loop): the loop runs too few or too many passes (off by one, or skips values).",
   "twin_logic": null,
   "level": "L4",
   "way": "diagnose_an_error"
  },
  {
   "depth": 1,
   "source": "loop_control",
   "edge": "lvl:loop_control@L3#5",
   "target": "loop_control@L3",
   "kind": "level",
   "label": "shown",
   "clauses": [
    2,
    3
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "confidence": 0.8,
   "prune_score": 0.3,
   "score": 0.24,
   "logic": "The initialization and the condition of a loop fix how many times it runs; one wrong bound makes it run once too many or too few.",
   "twin_logic": null,
   "level": "L3",
   "way": "relation_to_neighbour"
  },
  {
   "depth": 1,
   "source": "loop_control",
   "edge": "lvl:loop_control@L2#1",
   "target": "loop_control@L2",
   "kind": "level",
   "label": "shown",
   "clauses": [
    2,
    3
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "confidence": 0.85,
   "prune_score": 0.2,
   "score": 0.17,
   "logic": "The number of passes and the values seen follow from the three parts: for (int i = 0; i <= N; i++) makes N+1 passes with i = 0..N; with i < N it makes N passes; i += 2 visits every second value.",
   "twin_logic": null,
   "level": "L2",
   "way": "output_prediction"
  },
  {
   "depth": 2,
   "source": "array_reversal",
   "edge": "pre:array_traversal->array_reversal",
   "target": "array_traversal",
   "kind": "prerequisite",
   "label": "confirmed",
   "clauses": [
    1,
    2,
    3
   ],
   "quote": "1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "confidence": 0.95,
   "prune_score": 0.5,
   "score": 0.475,
   "logic": "Reversal traverses only the first half of the array (i < N/2), exchanging each a[i] with its mirror a[N-1-i].",
   "twin_logic": null
  },
  {
   "depth": 2,
   "source": "array_reversal",
   "edge": "pre:array_exchange->array_reversal",
   "target": "array_exchange",
   "kind": "prerequisite",
   "label": "confirmed",
   "clauses": [
    2,
    3
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "confidence": 0.95,
   "prune_score": 0.3,
   "score": 0.285,
   "logic": "Reversal exchanges a[i] with a[N-1-i] for each i in the first half of the array.",
   "twin_logic": null
  },
  {
   "depth": 2,
   "source": "array_reversal",
   "edge": "pre:length_field->array_reversal",
   "target": "length_field",
   "kind": "prerequisite",
   "label": "confirmed",
   "clauses": [
    2
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back",
   "confidence": 0.85,
   "prune_score": 0.2,
   "score": 0.17,
   "logic": "Reversal pairs a[i] with a[a.length-1-i], counting back from the last index a.length-1.",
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
    2,
    3
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "confidence": 0.85,
   "prune_score": 0.45,
   "score": 0.3825,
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
    1,
    2,
    3
   ],
   "quote": "1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "confidence": 0.9,
   "prune_score": 0.35,
   "score": 0.315,
   "logic": "for (int i = 0; i < a.length; i++) gives i every valid index exactly once, in increasing order.",
   "twin_logic": null
  },
  {
   "depth": 2,
   "source": "array_traversal",
   "edge": "pre:indexing->array_traversal",
   "target": "indexing",
   "kind": "prerequisite",
   "label": "confirmed",
   "clauses": [
    2
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back",
   "confidence": 0.8,
   "prune_score": 0.2,
   "score": 0.16,
   "logic": "A traversal uses the loop variable i as the index, so a[i] reaches a different element on each pass.",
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
    2,
    3
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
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
    2,
    3
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "confidence": 0.85,
   "prune_score": 0.4,
   "score": 0.34,
   "logic": "The for header is exactly the three control slots, and the body runs after the test and before the update on each pass.",
   "twin_logic": null
  },
  {
   "depth": 3,
   "source": "array_traversal",
   "edge": "pre:for_loop->array_traversal",
   "target": "for_loop",
   "kind": "prerequisite",
   "label": "confirmed",
   "clauses": [
    1,
    2,
    3
   ],
   "quote": "1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "confidence": 0.9,
   "prune_score": 0.7,
   "score": 0.63,
   "logic": "for (int i = 0; i < a.length; i++) gives i every valid index exactly once, in increasing order.",
   "twin_logic": null
  },
  {
   "depth": 3,
   "source": "array_traversal",
   "edge": "pre:indexing->array_traversal",
   "target": "indexing",
   "kind": "prerequisite",
   "label": "confirmed",
   "clauses": [
    2
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back",
   "confidence": 0.8,
   "prune_score": 0.3,
   "score": 0.24,
   "logic": "A traversal uses the loop variable i as the index, so a[i] reaches a different element on each pass.",
   "twin_logic": null
  },
  {
   "depth": 3,
   "source": "array_reversal",
   "edge": "pre:array_exchange->array_reversal",
   "target": "array_exchange",
   "kind": "prerequisite",
   "label": "confirmed",
   "clauses": [
    2,
    3
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "confidence": 0.95,
   "prune_score": 0.75,
   "score": 0.7125,
   "logic": "Reversal exchanges a[i] with a[N-1-i] for each i in the first half of the array.",
   "twin_logic": null
  },
  {
   "depth": 3,
   "source": "array_reversal",
   "edge": "pre:length_field->array_reversal",
   "target": "length_field",
   "kind": "prerequisite",
   "label": "confirmed",
   "clauses": [
    2
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back",
   "confidence": 0.85,
   "prune_score": 0.25,
   "score": 0.2125,
   "logic": "Reversal pairs a[i] with a[a.length-1-i], counting back from the last index a.length-1.",
   "twin_logic": null
  },
  {
   "depth": 3,
   "source": "loop_variable",
   "edge": "mis:loop_variable->LoopOutputSameEachPass",
   "target": "LoopOutputSameEachPass",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    2
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back",
   "confidence": 0.85,
   "prune_score": 0.5,
   "score": 0.425,
   "logic": "A loop prints the same thing on every pass; the changing loop variable does not affect what the body does.",
   "twin_logic": "The body uses the current value of the loop variable, so its output can differ on each pass.",
   "role": "primary"
  },
  {
   "depth": 3,
   "source": "loop_variable",
   "edge": "lvl:loop_variable@L2#1",
   "target": "loop_variable@L2",
   "kind": "level",
   "label": "shown",
   "clauses": [
    2
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back",
   "confidence": 0.75,
   "prune_score": 0.4,
   "score": 0.3,
   "logic": "Across passes the loop variable takes a predictable sequence of values, e.g. 4, 5, ..., 10 in TenHellos, and after a while loop it holds the first value that failed the test (11).",
   "twin_logic": null,
   "level": "L2",
   "way": "output_prediction"
  },
  {
   "depth": 3,
   "source": "loop_variable",
   "edge": "lvl:loop_variable@L2#0",
   "target": "loop_variable@L2",
   "kind": "level",
   "label": "shown",
   "clauses": [
    2
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back",
   "confidence": 0.75,
   "prune_score": 0.25,
   "score": 0.1875,
   "logic": "Its value is set by the init, read by the test, read by the body, then changed by the update, and the cycle repeats; the body sees the value set by the previous update.",
   "twin_logic": null,
   "level": "L2",
   "way": "line_by_line_trace"
  },
  {
   "depth": 3,
   "source": "loop_control",
   "edge": "pre:loop_control->for_loop",
   "target": "for_loop",
   "kind": "prerequisite",
   "label": "confirmed",
   "clauses": [
    2,
    3
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "confidence": 0.85,
   "prune_score": 0.85,
   "score": 0.7225,
   "logic": "The for header is exactly the three control slots, and the body runs after the test and before the update on each pass.",
   "twin_logic": null
  },
  {
   "depth": 3,
   "source": "length_field",
   "edge": "mis:length_field->ArrayHasLengthMethod",
   "target": "ArrayHasLengthMethod",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    3
   ],
   "quote": "The loop should only run while i < a.length / 2",
   "confidence": 0.75,
   "prune_score": 0.9,
   "score": 0.675,
   "logic": "The size of an array is found by calling a.length().",
   "twin_logic": "An array's size is the field a.length, written without parentheses.",
   "role": "primary"
  },
  {
   "depth": 4,
   "source": "for_loop",
   "edge": "err:for_loop->WrongIterationCount",
   "target": "WrongIterationCount",
   "kind": "error",
   "label": "correct",
   "clauses": [
    2,
    3
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "confidence": 0.85,
   "prune_score": 0.6,
   "score": 0.51,
   "logic": "Updates the loop counter so that the loop runs the wrong number of times.",
   "twin_logic": "The init, test and update together decide the number of passes; trace them to check the count.",
   "role": "primary"
  },
  {
   "depth": 4,
   "source": "for_loop",
   "edge": "mis:for_loop->ForIsConditional",
   "target": "ForIsConditional",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    1,
    2
   ],
   "quote": "1 2 3 4, unchanged; Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back",
   "confidence": 0.8,
   "prune_score": 0.15,
   "score": 0.12,
   "logic": "The body of a for statement executes at most once.",
   "twin_logic": "The body of a for statement runs once for every pass on which the condition is true, which can be many times.",
   "role": "primary"
  },
  {
   "depth": 4,
   "source": "for_loop",
   "edge": "lvl:for_loop@L4#5",
   "target": "for_loop@L4",
   "kind": "level",
   "label": "shown",
   "clauses": [
    2,
    3
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "confidence": 0.8,
   "prune_score": 0.5,
   "score": 0.4,
   "logic": "rule broken: The number of passes is fixed by the init, the test and the update together. Kind: silent logic error. Trigger class: Wrong start value, < vs <=, a wrong step, or an extra update of the counter in the body (or outside the loop): the loop runs too few or too many passes (off by one, or skips values).",
   "twin_logic": null,
   "level": "L4",
   "way": "diagnose_an_error"
  },
  {
   "depth": 4,
   "source": "for_loop",
   "edge": "lvl:for_loop@L2#0",
   "target": "for_loop@L2",
   "kind": "level",
   "label": "shown",
   "clauses": [
    2,
    3
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "confidence": 0.8,
   "prune_score": 0.3,
   "score": 0.24,
   "logic": "Run the initializer once; then repeatedly: test the condition (stop if false), execute the body, run the update.",
   "twin_logic": null,
   "level": "L2",
   "way": "line_by_line_trace"
  },
  {
   "depth": 4,
   "source": "for_loop",
   "edge": "lvl:for_loop@L3#2",
   "target": "for_loop@L3",
   "kind": "level",
   "label": "shown",
   "clauses": [
    2,
    3
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "confidence": 0.8,
   "prune_score": 0.2,
   "score": 0.16,
   "logic": "for (int i = 0; i < N; i++) gives i each valid index 0..N-1 exactly once in increasing order, the standard way to process every array element.",
   "twin_logic": null,
   "level": "L3",
   "way": "relation_to_neighbour"
  },
  {
   "depth": 4,
   "source": "array_exchange",
   "edge": "lvl:array_exchange@L4#0",
   "target": "array_exchange@L4",
   "kind": "level",
   "label": "shown",
   "clauses": [
    2
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back",
   "confidence": 0.8,
   "prune_score": 0.45,
   "score": 0.36,
   "logic": "Conservation: the set of values in the array is unchanged; doing the same exchange again restores the original order; i == j leaves the array unchanged. Changing the order of the three statements breaks it.",
   "twin_logic": null,
   "level": "L4",
   "way": "predict_a_change"
  },
  {
   "depth": 4,
   "source": "array_exchange",
   "edge": "lvl:array_exchange@L3#3",
   "target": "array_exchange@L3",
   "kind": "level",
   "label": "shown",
   "clauses": [
    2,
    3
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back; The loop should only run while i < a.length / 2",
   "confidence": 0.8,
   "prune_score": 0.4,
   "score": 0.32,
   "logic": "Reversal exchanges a[i] with a[N-1-i] for each i in the first half.",
   "twin_logic": null,
   "level": "L3",
   "way": "relation_to_neighbour"
  },
  {
   "depth": 4,
   "source": "array_exchange",
   "edge": "lvl:array_exchange@L2#1",
   "target": "array_exchange@L2",
   "kind": "level",
   "label": "shown",
   "clauses": [
    2
   ],
   "quote": "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back",
   "confidence": 0.7,
   "prune_score": 0.15,
   "score": 0.105,
   "logic": "Result: the values at i and j have traded places. With i = 1 and j = 4 in the deck, 3 of Clubs ends in deck[1] and 2 of Diamonds in deck[4].",
   "twin_logic": null,
   "level": "L2",
   "way": "output_prediction"
  }
 ],
 "clause_coverage": {
  "1 2 3 4, unchanged": "mis:array_reversal->ReverseFullLength",
  "Every pair gets swapped twice: i = 0 swaps a[0] and a[3], then i = 3 swaps them back": "mis:array_reversal->ReverseFullLength",
  "The loop should only run while i < a.length / 2": "mis:array_reversal->ReverseFullLength"
 },
 "unexplained_clauses": [],
 "stop_reason": "max depth",
 "depth_reached": 4,
 "llm_calls": 1,
 "llm_cache_hits": 63,
 "llm_calls_by_step": {
  "prune": 20,
  "label": 43
 },
 "level_v2": {
  "wrong_ways": [],
  "not_counted": []
 },
 "overall_level_stage7": "L3",
 "overall": {
  "rule": "LP_level_classified",
  "components": {
   "array_exchange": "L3",
   "array_reversal": "L3",
   "array_traversal": "L3",
   "for_loop": "L3",
   "loop_control": "L3",
   "loop_variable": "L2"
  },
  "shares": {
   "L2": 0.17,
   "L3": 0.83
  },
  "coherent": true,
  "largest_share": "L3",
  "base_level": "L3",
  "decided_by": "largest share",
  "l4_check": "no L4"
 }
}
```
