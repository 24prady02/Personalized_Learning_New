# Think on the Graph: every output of the run MY30
## 0. Input
Program:
```java
char c = 'a';
c++;
int k = c + 1;
System.out.println(c);
System.out.println(k);
```
Question: What are the two lines of output? Explain each one.

Student's answer: b, because c++ moves to the next letter. Then k = c + 1 is the letter after b, so it prints c
Settings: width 3, depth 3, prune llm, backend claude-cli, model claude-opus-5-5
## 1. Stage 1: the subgraph G from the code (no model)
Masked code (string and char literals and comments blanked; this is what the patterns see):
```
char c = 'a';
c++;
int k = c + 1;
System.out.println(c);
System.out.println(k);
```
Which code text tagged which concept (a generic concept fires on almost any Java line; it starts the walk only if the answer repeats its tag):
| concept | generic | channel | matched text | line |
|---|---|---|---|---|
| arithmetic_operators | False | pattern | 'c + 1' | 3 |
| assignment | True | pattern | '=' | 1 |
| char | True | pattern | 'char' | 1 |
| char | True | pattern | "'a'" | 1 |
| char | True | type | 'char' | 1 |
| char_arithmetic | False | signal | "char c = 'a';\nc++" | 1 |
| char_arithmetic | False | signal | "char c = 'a';\nc++;\nint k = c + 1" | 1 |
| expression | True | pattern | 'c +' | 3 |
| expression | True | pattern | "= 'a';" | 1 |
| increment_operators | False | pattern | '++' | 2 |
| println | False | pattern | 'System.out.println(' | 4 |
| statement | True | pattern | ';' | 1 |

G: 8 concept nodes (4 generic), 4 concept edges, 44 misconception / error edges, 37 misconception / error nodes, 40 level nodes, 51 level-misconception links, 4 connected piece(s).
Note: concept nodes form 4 pieces (the KG has no edge between them): arithmetic_operators,expression | assignment,increment_operators | char,char_arithmetic | println,statement

Concept edges of G (the links the walk can read; `pre:` = prerequisite A -> B, `par:` = parallel):
| edge | type | rule (logic) |
|---|---|---|
| pre:arithmetic_operators->expression | prerequisite | An operator combines operand values a and b into a new value, so operators build larger expressions from smaller ones. |
| pre:assignment->increment_operators | prerequisite | i++ is shorthand for the assignment i = i + 1. |
| pre:char->char_arithmetic | prerequisite | Char arithmetic uses the numeric code stored for each char. |
| pre:statement->println | prerequisite | System.out.println(s); is itself a statement, so its line of output appears at its own place in the sequence. |

Misconception / error edges per concept (count), and level ways per concept (count):
| concept | misconception / error edges | level ways (L1-L4 + L0 non-misconception) |
|---|---|---|
| arithmetic_operators | 3 | 18 |
| assignment | 15 | 24 |
| char | 1 | 19 |
| char_arithmetic | 1 | 14 |
| expression | 8 | 19 |
| increment_operators | 5 | 16 |
| println | 6 | 17 |
| statement | 5 | 19 |

Figure 1: C:\Users\magnu\OneDrive\Desktop\ES_VIterbi_Personalized_Learning\results\viewer\MY30_figure01.png

Figure 2: C:\Users\magnu\OneDrive\Desktop\ES_VIterbi_Personalized_Learning\results\viewer\MY30_figure02.png

## 2. Clauses and start concepts (no model)
The answer split into clauses (at sentence ends, ';', and before 'because' / 'so'; quotes removed):
| clause | text |
|---|---|
| c1 | b |
| c2 | because c++ moves to the next letter |
| c3 | Then k = c + 1 is the letter after b |
| c4 | so it prints c |

start: generic concepts whose tagging text occurs in the answer: assignment, expression

start: BM25 of the answer against each tagged concept: assignment 10.66 (hits 1), expression 8.88 (hits 2), arithmetic_operators 8.73 (hits 1), char_arithmetic 6.95 (hits 2), println 6.45 (hits 1), increment_operators 5.66 (hits 1)

start: chosen assignment, expression, arithmetic_operators

start concepts (3): assignment, expression, arithmetic_operators

Start concepts: assignment, expression, arithmetic_operators

Figure 3: C:\Users\magnu\OneDrive\Desktop\ES_VIterbi_Personalized_Learning\results\viewer\MY30_figure03.png

## 3. The walk, depth by depth
At each depth, for each current concept: the edges offered (a concept entering as a start concept offers its misconception / error edges and its level ways, as two families; otherwise it offers its concept edges), the prune prompt and the model's reply, then the label prompt(s) and the model's reply, parsed into label / clauses / confidence. Score = prune score x confidence.

### Depth 1: current concepts 'assignment', 'expression', 'arithmetic_operators'

#### assignment, misconceptions: 15 edges offered
Edges offered:
| edge |
|---|
| err:assignment->AssignToFinal \| wrong rule: Assigns a new value to a variable declared final. \| right rule: A final variable cannot be reassigned after it is initialized; the compiler reports an error. |
| err:assignment->ExpressionOnLeftOfAssignment \| wrong rule: Writes a + b = c; or 7 = a; as if = were a math equation. \| right rule: The left side of an assignment must be a single variable; only the right side can be an expression. |
| err:assignment->RedeclareToReassign \| wrong rule: Writes int x = 5; ... int x = 10; to change x. \| right rule: A declaration gives a variable its name and type; a later change of value is an assignment statement such as x = 10;, not a second declaration. |
| mis:assignment->AssignCompares \| wrong rule: x = y checks whether x and y are equal. \| right rule: x = y copies the value of y into x; x == y is what compares them. |
| mis:assignment->AssignmentAddsToTarget \| wrong rule: a = b adds the value of b to the value already in a (the accumulator model). \| right rule: a = b replaces the old value of a with the value of b; the old value is lost. |
| mis:assignment->AssignmentCopiesObject \| wrong rule: b = a; for an array makes b a separate copy, so changing b[i] leaves a[i] unchanged. \| right rule: b = a; copies only the reference, so a and b refer to the same array and b[i] = v also changes a[i]. |
| mis:assignment->AssignmentEmptiesSource \| wrong rule: After b = a, a no longer holds a value, as if the value had been moved. \| right rule: Assignment copies; the variable on the right keeps its value. |
| mis:assignment->AssignmentExchangesValues \| wrong rule: b = a exchanges the values of a and b. \| right rule: b = a copies a into b and leaves a unchanged; an exchange needs a temporary variable and three assignments. |
| mis:assignment->AssignmentIsEquation \| wrong rule: An assignment states a lasting equality between its two sides, so y = x - y can be solved like the equation x = 2y and x = x + 5 relates two equal quantities. \| right rule: An assignment is a one-time action: evaluate the right side with current values, then store the result in the left variable. |
| mis:assignment->AssignmentNotExpression \| wrong rule: An assignment cannot be used inside a larger expression, so a condition like (x = read()) != v is not allowed. \| right rule: An assignment is an expression whose value is the value assigned, so (x = v) both stores v in x and gives v. |
| mis:assignment->AssignmentOppositeDirection \| wrong rule: a = b copies the value of a into b. \| right rule: Assignment stores the value of the right side into the variable on the left. |
| mis:assignment->PrintedTextIsExecuted \| wrong rule: System.out.println("x is 5"); sets x to 5 (text inside the quotes is run as code). \| right rule: Characters inside double quotes are printed literally; println only displays them and changes no variable. Only an assignment such as x = 5; sets x. |
| mis:assignment->SwapWithoutTemp \| wrong rule: a[i] = a[j]; a[j] = a[i]; exchanges the two values. \| right rule: A temporary variable must save a[i] before it is overwritten. |
| mis:assignment->VariableKeepsOldValue \| wrong rule: A variable keeps its first value after a new assignment (the static model). \| right rule: Each assignment or read replaces the variable's current value. |
| mis:assignment->VariablesHoldExpressions \| wrong rule: y = x + k; makes y always equal to x + k, so when x changes later, y changes too. \| right rule: y = x + k; stores the value that x + k has at that moment, so later changes to x do not change y. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
mis:assignment->VariableKeepsOldValue (0.45), mis:assignment->AssignmentIsEquation (0.30), mis:assignment->AssignmentOppositeDirection (0.25)
```
Kept by pruning: mis:assignment->VariableKeepsOldValue (0.45), mis:assignment->AssignmentIsEquation (0.30), mis:assignment->AssignmentOppositeDirection (0.25)

Label prompt for the misconception / error edges (judged together). The model saw the program, the question, the numbered clauses, and these edges with their wrong rule and right rule:
| edge |
|---|
| mis:assignment->VariableKeepsOldValue \| wrong rule: A variable keeps its first value after a new assignment (the static model). \| right rule: Each assignment or read replaces the variable's current value. |
| mis:assignment->AssignmentIsEquation \| wrong rule: An assignment states a lasting equality between its two sides, so y = x - y can be solved like the equation x = 2y and x = x + 5 relates two equal quantities. \| right rule: An assignment is a one-time action: evaluate the right side with current values, then store the result in the left variable. |
| mis:assignment->AssignmentOppositeDirection \| wrong rule: a = b copies the value of a into b. \| right rule: Assignment stores the value of the right side into the variable on the left. |
Model's reply:
```
mis:assignment->VariableKeepsOldValue | correct | clauses: 1, 2, 3 | confidence: 0.85
mis:assignment->AssignmentIsEquation | not applied | clauses: none | confidence: 0.85
mis:assignment->AssignmentOppositeDirection | correct | clauses: 3 | confidence: 0.6
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| mis:assignment->VariableKeepsOldValue | correct | 0.45 | 0.85 | 0.38 | c1, c2, c3 | b; because c++ moves to the next letter; Then k = c + 1 is the letter after b |
| mis:assignment->AssignmentIsEquation | not applied |  |  | 0.0 |  |  |
| mis:assignment->AssignmentOppositeDirection | correct | 0.25 | 0.6 | 0.15 | c3 | Then k = c + 1 is the letter after b |

#### assignment, level ways: 24 edges offered
Edges offered:
| edge |
|---|
| lvl:assignment@L0#0 \| level L0 way everyday_reading: In maths, = states a symmetric, lasting equality (a = b means b = a, and x = x + 5 is false). In Java, = is a one-time, directed action: evaluate the right side, then store the result in the variable on the left. |
| lvl:assignment@L0#9 \| level L0 way inconsistent_trace: Points to LT (evaluate the right side with current values, then overwrite the left variable). Applied unevenly, a student traces one segment correctly but reads the next as simultaneous equations or as a swap, giving 15 and 15 for one segment and 5 and 10 for the other. (here mixing in: "= stores the expression itself, not its computed value") |
| lvl:assignment@L1#0 \| level L1 way names_the_element: Assignment statement: the statement variable = expression; which stores a data-type value in a variable. |
| lvl:assignment@L1#1 \| level L1 way states_the_rule: The left-hand side must be a single variable. The right-hand side can be any expression whose type is compatible with the variable's type. = is not mathematical equality (a + b = b + a and 1 = a are illegal). |
| lvl:assignment@L2#0 \| level L2 way line_by_line_trace: First the right-hand side is fully evaluated using the variables' current values (left to right). Then that value is stored in the left-hand variable, replacing its old value, and execution moves to the next statement. |
| lvl:assignment@L2#1 \| level L2 way output_prediction: As a statement it prints nothing; its result is the new value of the left variable (after c = a + b; with a = 1234 and b = 99, c is 1333). Used as an expression, its value is the value assigned. |
| lvl:assignment@L2#2 \| level L2 way one_step_execution: Exactly one variable, the left one, changes, and its old value is lost. Variables on the right keep their values: x = x + 5; with x = 5 makes x 10. |
| lvl:assignment@L3#0 \| level L3 way relation_to_neighbour: The left side must be a declared variable whose type accepts the value. Assignment is how that variable's value changes. |
| lvl:assignment@L3#1 \| level L3 way relation_to_neighbour: A declaration can include the first assignment (int x = 5;). Assigning to a variable that was never declared does not compile. |
| lvl:assignment@L3#2 \| level L3 way relation_to_neighbour: Exchanging a[i] and a[j] takes three assignments in a fixed order through a temporary, because each assignment overwrites its target. |
| lvl:assignment@L3#3 \| level L3 way relation_to_neighbour: int t = a; a = b; b = t; works only in this order, because every assignment destroys its left variable's old value. |
| lvl:assignment@L3#4 \| level L3 way relation_to_neighbour: x op= e is shorthand for x = x op e. The left variable's current value is fetched first and then combined with e. |
| lvl:assignment@L3#5 \| level L3 way relation_to_neighbour: Because an assignment is an expression whose value is the value stored, and = groups right to left, a = b = 0 first stores 0 in b and then stores that 0 in a. |
| lvl:assignment@L3#6 \| level L3 way relation_to_neighbour: As a statement, i++ has the same effect as the assignment i = i + 1. |
| lvl:assignment@L3#7 \| level L3 way relation_to_neighbour: A trace records the value of each variable after each assignment runs, one row per statement. |
| lvl:assignment@L3#8 \| level L3 way relation_to_neighbour: x = y stores the value of y in x (a statement with a side effect); x == y only tests whether the two values are equal and gives a boolean. Writing = where == is meant is a compile error with int operands and a silent bug with boolean operands. |
| lvl:assignment@L3#9 \| level L3 way purpose_of_the_whole: Assignment gives a variable its value in each role: initialization, counter update (n = n + 1), gatherer update (sum = sum + x), most-wanted holder update (max = x), or temporary (t = a). |
| lvl:assignment@L4#0 \| level L4 way predict_a_change: Swapping the two sides (a = b versus b = a) changes which variable changes. Reordering assignments changes the final values. An assignment cannot be undone, because the old value is lost unless it was first saved in a temporary. |
| lvl:assignment@L4#1 \| level L4 way diagnose_an_error: rule broken: The left-hand side of = must be a single variable; only the right-hand side may be an arbitrary expression. Kind: compile-time. Trigger class: Any assignment whose left side is a literal or compound expression (7 = a; a + b = c;): 'unexpected type, required: variable'. |
| lvl:assignment@L4#2 \| level L4 way transfer_to_a_new_program: Use assignment whenever a variable's value must be set or updated. Use == to compare, final to forbid updates, and op= or ++ for x = x op e. |
| lvl:assignment@L4#3 \| level L4 way diagnose_an_error: rule broken: A local variable may be declared only once in its scope; later changes use an assignment without the type. Kind: compile-time. Trigger class: A second 'int x = ...' for a name already declared in the same or an enclosing block: 'variable x is already defined'. |
| lvl:assignment@L4#4 \| level L4 way diagnose_an_error: rule broken: A final variable is assigned exactly once; it cannot be reassigned after initialization. Kind: compile-time. Trigger class: Any assignment, ++ or op= to a final variable after its initialization: 'cannot assign a value to final variable'. |
| lvl:assignment@L4#5 \| level L4 way diagnose_an_error: rule broken: = assigns and == compares; a condition needs a boolean. Kind: compile-time. Trigger class: Writing if (a = b) with int a, b gives 'incompatible types: int cannot be converted to boolean'. With boolean variables it compiles and silently assigns. |
| lvl:assignment@L4#6 \| level L4 way diagnose_an_error: rule broken: The assigned value's type must fit the variable's type. Kind: compile-time. Trigger class: Assigning a double to an int, an int to a String, and so on: 'incompatible types'. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{lvl:assignment@L2#0 (Score: 0.4)}
{lvl:assignment@L3#6 (Score: 0.35)}
{lvl:assignment@L4#6 (Score: 0.25)}
```
Kept by pruning: lvl:assignment@L2#0 (0.40), lvl:assignment@L3#6 (0.35), lvl:assignment@L4#6 (0.25)

Label prompt for level way lvl:assignment@L2#0 (the model saw only the concept, the way's name 'line by line trace' and its text; no level):
> First the right-hand side is fully evaluated using the variables' current values (left to right). Then that value is stored in the left-hand variable, replacing its old value, and execution moves to the next statement.

Model's reply:
```
Label: shown
Clauses: 2, 3
Confidence: 0.6
```

Label prompt for level way lvl:assignment@L3#6 (the model saw the concept, the way's name 'relation to neighbour', its text, where the way stops and whether the words must be correct; no level):
> As a statement, i++ has the same effect as the assignment i = i + 1.
>
> Where this way stops: Two correct but separate rules are L1. Executing the two in sequence is L2. A relational answer may be correct or a relational error.

Model's reply:
```
Label: not shown
Clauses: none
Confidence: 0.7
```

Label prompt for level way lvl:assignment@L4#6 (the model saw the concept, the way's name 'diagnose an error', its text, where the way stops and whether the words must be correct; no level):
> rule broken: The assigned value's type must fit the variable's type. Kind: compile-time. Trigger class: Assigning a double to an int, an int to a String, and so on: 'incompatible types'.
>
> Where this way stops: Locating and fixing the mistake for one given failing case is L3. A compiler-flagged slip fixed from the message is weak evidence.

Model's reply:
```
Label: not shown
Clauses: none
Confidence: 0.9
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| lvl:assignment@L2#0 | shown | 0.4 | 0.6 | 0.24 | c2, c3 | because c++ moves to the next letter; Then k = c + 1 is the letter after b |
| lvl:assignment@L3#6 | not applied |  |  | 0.0 |  |  |
| lvl:assignment@L4#6 | not applied |  |  | 0.0 |  |  |

#### expression, misconceptions: 8 edges offered
Edges offered:
| edge |
|---|
| err:expression->ExpressionOnLeftOfAssignment \| wrong rule: Writes a + b = c; or 7 = a; as if = were a math equation. \| right rule: The left side of an assignment must be a single variable; only the right side can be an expression. |
| mis:expression->AssignmentIsEquation \| wrong rule: An assignment states a lasting equality between its two sides, so y = x - y can be solved like the equation x = 2y and x = x + 5 relates two equal quantities. \| right rule: An assignment is a one-time action: evaluate the right side with current values, then store the result in the left variable. |
| mis:expression->AssignmentNotExpression \| wrong rule: An assignment cannot be used inside a larger expression, so a condition like (x = read()) != v is not allowed. \| right rule: An assignment is an expression whose value is the value assigned, so (x = v) both stores v in x and gives v. |
| mis:expression->NoAtomicExpression \| wrong rule: A single variable x or a literal on its own is not an expression. \| right rule: A single variable or literal is an expression whose value is just that value. |
| mis:expression->OutsideInMethodNesting \| wrong rule: In f(g(x)), f runs first and then g runs. \| right rule: In f(g(x)), g(x) is evaluated first and its result is passed to f. |
| mis:expression->ParenthesesOnlyIfArgument \| wrong rule: () are optional on a no-argument call like println \| right rule: A method call always needs parentheses, so an empty line is printed with System.out.println();. |
| mis:expression->TargetTyping \| wrong rule: The type of a numerical expression depends on the type expected by the surrounding context, so double d = a / b; keeps the fraction. \| right rule: The type of a numerical expression is determined by the expression, so double d = a / b; with int a and b still divides as ints. |
| mis:expression->VariablesHoldExpressions \| wrong rule: = stores the expression itself, not its computed value \| right rule: y = x + k; stores the value that x + k has at that moment, so later changes to x do not change y. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
mis:expression->TargetTyping (0.50), mis:expression->VariablesHoldExpressions (0.25), mis:expression->AssignmentIsEquation (0.25)
```
Kept by pruning: mis:expression->TargetTyping (0.50), mis:expression->VariablesHoldExpressions (0.25), mis:expression->AssignmentIsEquation (0.25)

Label prompt for the misconception / error edges (judged together). The model saw the program, the question, the numbered clauses, and these edges with their wrong rule and right rule:
| edge |
|---|
| mis:expression->TargetTyping \| wrong rule: The type of a numerical expression depends on the type expected by the surrounding context, so double d = a / b; keeps the fraction. \| right rule: The type of a numerical expression is determined by the expression, so double d = a / b; with int a and b still divides as ints. |
| mis:expression->VariablesHoldExpressions \| wrong rule: = stores the expression itself, not its computed value \| right rule: y = x + k; stores the value that x + k has at that moment, so later changes to x do not change y. |
| mis:expression->AssignmentIsEquation \| wrong rule: An assignment states a lasting equality between its two sides, so y = x - y can be solved like the equation x = 2y and x = x + 5 relates two equal quantities. \| right rule: An assignment is a one-time action: evaluate the right side with current values, then store the result in the left variable. |
Model's reply:
```
mis:expression->TargetTyping | not applied | clauses: none | confidence: 0.75
mis:expression->VariablesHoldExpressions | not applied | clauses: none | confidence: 0.85
mis:expression->AssignmentIsEquation | not applied | clauses: none | confidence: 0.85
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| mis:expression->TargetTyping | not applied |  |  | 0.0 |  |  |
| mis:expression->VariablesHoldExpressions | not applied |  |  | 0.0 |  |  |
| mis:expression->AssignmentIsEquation | not applied |  |  | 0.0 |  |  |

#### expression, level ways: 19 edges offered
Edges offered:
| edge |
|---|
| lvl:expression@L0#0 \| level L0 way everyday_reading: In maths an expression such as 7/2 or x + y names an exact number, and 'expression' means a formula with operators. In Java, any code that evaluates to a typed value is an expression, including a lone literal or variable, and with ints 7/2 evaluates to 3. |
| lvl:expression@L0#2 \| level L0 way inconsistent_trace: Points to LT (replace each variable with its current value, then apply operators in precedence order). Applied unevenly, a student substitutes current values for some variables and old or future values for others, or respects precedence in one subexpression only. (here mixing in: "a single literal or variable "isn't an expression"") |
| lvl:expression@L1#0 \| level L1 way names_the_element: Expression: a literal, a variable, or a sequence of operations (operators, method calls) on them that produces one value. |
| lvl:expression@L1#1 \| level L1 way states_the_rule: Each operand of an operator can itself be any expression, and a parenthesized expression has the same value as the expression inside. Every expression has a type, determined by its operators and operands. |
| lvl:expression@L2#0 \| level L2 way line_by_line_trace: Operands are evaluated left to right, each fully before its operator is applied. Precedence and parentheses decide the grouping, and a method's arguments are all evaluated before the method is called. |
| lvl:expression@L2#1 \| level L2 way output_prediction: An expression produces one value of a type fixed by its operands: hour * 60 + minute with hour = 11 and minute = 59 is the int 719. |
| lvl:expression@L2#2 \| level L2 way one_step_execution: Evaluating an expression changes no variable unless it contains an assignment, ++/-- or a method with side effects. The value goes to the enclosing statement, and an expression statement discards it. |
| lvl:expression@L3#0 \| level L3 way relation_to_neighbour: A variable name inside an expression contributes the variable's value at the moment of evaluation. |
| lvl:expression@L3#1 \| level L3 way relation_to_neighbour: Operators combine operand values into a new value, and the operand types choose the operation (int / truncates, double / does not). |
| lvl:expression@L3#2 \| level L3 way relation_to_neighbour: With several operators, precedence and left associativity decide the grouping, and parentheses override both. |
| lvl:expression@L3#3 \| level L3 way relation_to_neighbour: A comparison takes numeric expressions and yields a boolean expression, and it has lower precedence than arithmetic, so a + b < c compares the sum. |
| lvl:expression@L3#4 \| level L3 way relation_to_neighbour: A method call is an expression usable wherever a value of its return type is, and its arguments are expressions evaluated before the call. |
| lvl:expression@L3#5 \| level L3 way purpose_of_the_whole: Expressions compute new values from existing ones. They form the right side of every assignment, every condition, every method argument and every printed value. |
| lvl:expression@L4#0 \| level L4 way predict_a_change: Adding parentheses that match the default grouping keeps the value, and rewriting with an equivalent formula (4 * (x - 3) as 4*x - 12) keeps it for ints. Changing one operand's type (3 to 3.0) can change both the result's type and its value. |
| lvl:expression@L4#1 \| level L4 way transfer_to_a_new_program: Use an expression wherever a value is needed. Split a long or unclear expression into named intermediate variables, and add parentheses wherever the grouping is not obvious. |
| lvl:expression@L4#2 \| level L4 way diagnose_an_error: rule broken: The left-hand side of = must be a single variable; only the right-hand side may be an arbitrary expression. Kind: compile-time. Trigger class: Any assignment whose left side is a literal or compound expression (7 = a; a + b = c;): 'unexpected type, required: variable'. |
| lvl:expression@L4#3 \| level L4 way diagnose_an_error: rule broken: Only assignments, increments, method calls and object creation can stand alone as statements. Kind: compile-time. Trigger class: A bare expression line such as x + 1; or a == b;: 'not a statement'. |
| lvl:expression@L4#4 \| level L4 way diagnose_an_error: rule broken: Operators accept only operands of suitable types. Kind: compile-time. Trigger class: Applying arithmetic to Strings ("Hello" - 1) or comparing booleans with <: 'bad operand types'. |
| lvl:expression@L4#5 \| level L4 way diagnose_an_error: rule broken: An int division or remainder by zero cannot be evaluated. Kind: run-time exception. Trigger class: Any int / or % whose right operand evaluates to 0: ArithmeticException. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{lvl:expression@L2#1 (Score: 0.45)}
{lvl:expression@L1#1 (Score: 0.3)}
{lvl:expression@L3#0 (Score: 0.25)}
```
Kept by pruning: lvl:expression@L2#1 (0.45), lvl:expression@L1#1 (0.30), lvl:expression@L3#0 (0.25)

Label prompt for level way lvl:expression@L2#1 (the model saw only the concept, the way's name 'output prediction' and its text; no level):
> An expression produces one value of a type fixed by its operands: hour * 60 + minute with hour = 11 and minute = 59 is the int 719.

Model's reply:
```
Label: not shown
Clauses: none
Confidence: 0.85
```

Label prompt for level way lvl:expression@L1#1 (the model saw only the concept, the way's name 'states the rule' and its text; no level):
> Each operand of an operator can itself be any expression, and a parenthesized expression has the same value as the expression inside. Every expression has a type, determined by its operators and operands.

Model's reply:
```
Label: not shown
Clauses: none
Confidence: 0.85
```

Label prompt for level way lvl:expression@L3#0 (the model saw the concept, the way's name 'relation to neighbour', its text, where the way stops and whether the words must be correct; no level):
> A variable name inside an expression contributes the variable's value at the moment of evaluation.
>
> Where this way stops: Two correct but separate rules are L1. Executing the two in sequence is L2. A relational answer may be correct or a relational error.

Model's reply:
```
Label: shown
Clauses: 3, 4
Confidence: 0.55
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| lvl:expression@L2#1 | not applied |  |  | 0.0 |  |  |
| lvl:expression@L1#1 | not applied |  |  | 0.0 |  |  |
| lvl:expression@L3#0 | shown | 0.25 | 0.55 | 0.14 | c3, c4 | Then k = c + 1 is the letter after b; so it prints c |

#### arithmetic_operators, misconceptions: 3 edges offered
Edges offered:
| edge |
|---|
| mis:arithmetic_operators->ArithmeticOnNumericStrings \| wrong rule: "10" - 1 or "6" * "2" works because the strings look like numbers. \| right rule: Arithmetic operators other than + are not defined for Strings; a String of digits must first be converted to a number, e.g. with Integer.parseInt. |
| mis:arithmetic_operators->CaretIsPower \| wrong rule: a^2 computes a squared. \| right rule: Java has no exponent operator; ^ is exclusive or, and a * a or Math.pow(a, 2) computes a squared. |
| mis:arithmetic_operators->RemainderIsSubtraction \| wrong rule: 9 % 5 means 9 minus 5 (a % b subtracts b from a). \| right rule: % gives the remainder after integer division: 9 % 5 is 4 because 9 = 1 * 5 + 4, and 17 % 5 is 2, not 12. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
mis:arithmetic_operators->ArithmeticOnNumericStrings (0.80), mis:arithmetic_operators->RemainderIsSubtraction (0.10), mis:arithmetic_operators->CaretIsPower (0.10)
```
Kept by pruning: mis:arithmetic_operators->ArithmeticOnNumericStrings (0.80), mis:arithmetic_operators->RemainderIsSubtraction (0.10), mis:arithmetic_operators->CaretIsPower (0.10)

Label prompt for the misconception / error edges (judged together). The model saw the program, the question, the numbered clauses, and these edges with their wrong rule and right rule:
| edge |
|---|
| mis:arithmetic_operators->ArithmeticOnNumericStrings \| wrong rule: "10" - 1 or "6" * "2" works because the strings look like numbers. \| right rule: Arithmetic operators other than + are not defined for Strings; a String of digits must first be converted to a number, e.g. with Integer.parseInt. |
| mis:arithmetic_operators->RemainderIsSubtraction \| wrong rule: 9 % 5 means 9 minus 5 (a % b subtracts b from a). \| right rule: % gives the remainder after integer division: 9 % 5 is 4 because 9 = 1 * 5 + 4, and 17 % 5 is 2, not 12. |
| mis:arithmetic_operators->CaretIsPower \| wrong rule: a^2 computes a squared. \| right rule: Java has no exponent operator; ^ is exclusive or, and a * a or Math.pow(a, 2) computes a squared. |
Model's reply:
```
mis:arithmetic_operators->ArithmeticOnNumericStrings | not applied | clauses: none | confidence: 0.9
mis:arithmetic_operators->RemainderIsSubtraction | not applied | clauses: none | confidence: 0.95
mis:arithmetic_operators->CaretIsPower | not applied | clauses: none | confidence: 0.95
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| mis:arithmetic_operators->ArithmeticOnNumericStrings | not applied |  |  | 0.0 |  |  |
| mis:arithmetic_operators->RemainderIsSubtraction | not applied |  |  | 0.0 |  |  |
| mis:arithmetic_operators->CaretIsPower | not applied |  |  | 0.0 |  |  |

#### arithmetic_operators, level ways: 18 edges offered
Edges offered:
| edge |
|---|
| lvl:arithmetic_operators@L0#0 \| level L0 way everyday_reading: In maths notation, multiplication can be implicit (2x), ^ or a superscript means a power, ÷ is exact division, and % means percent. In Java * must be written, / depends on the operand types, % is the remainder, and there is no power operator (^ is exclusive or). |
| lvl:arithmetic_operators@L0#2 \| level L0 way inconsistent_trace: Points to LT (evaluate operands, then apply the operator in the promoted type). Applied unevenly, a student uses integer division for one / and real division for another / in the same int expression. (here mixing in: "a^2 computes a squared") |
| lvl:arithmetic_operators@L1#0 \| level L1 way names_the_element: Arithmetic operators: the binary operators + - * / % that combine two numeric operands into a numeric result. |
| lvl:arithmetic_operators@L1#1 \| level L1 way states_the_rule: Both operands must be numeric, and the result has the promoted type (int, long or double). * / % bind tighter than + -, all group left to right, and int / or % by zero throws ArithmeticException. Unary minus negates its operand (-x) and unary plus leaves it unchanged; they bind more tightly than * and /, so -a * b is (-a) * b. |
| lvl:arithmetic_operators@L2#0 \| level L2 way line_by_line_trace: The left operand is evaluated fully, then the right operand, and then the operator is applied in the promoted type. |
| lvl:arithmetic_operators@L2#1 \| level L2 way output_prediction: With ints, 17 / 3 is 5 and 17 % 3 is 2. With doubles, 5.0 / 3.0 is 1.6666666666666667. With mixed operands, the int is promoted first (10 / 3.0 is 3.333...). |
| lvl:arithmetic_operators@L2#2 \| level L2 way one_step_execution: An arithmetic operator never changes its operands. Each variable is replaced by its value, and only an assignment (or ++ or op=) stores the result. |
| lvl:arithmetic_operators@L3#0 \| level L3 way relation_to_neighbour: Operators build larger expressions from smaller ones, and each operand can itself be any expression. |
| lvl:arithmetic_operators@L3#1 \| level L3 way relation_to_neighbour: For ints, / gives the truncated quotient and % the remainder, so (a / b) * b + a % b == a. |
| lvl:arithmetic_operators@L3#2 \| level L3 way relation_to_neighbour: int / or % by zero throws a run-time exception, while floating-point division by zero gives Infinity or NaN. |
| lvl:arithmetic_operators@L3#3 \| level L3 way relation_to_neighbour: + adds when both operands are numbers and concatenates when either operand is a String, converting the other operand to a String. It is left-associative, so 1 + 2 + "3" is "33" but "1" + 2 + 3 is "123". |
| lvl:arithmetic_operators@L3#4 \| level L3 way purpose_of_the_whole: Arithmetic operators turn formulas into code: totals, averages, unit conversions (inch * CM_PER_INCH), and digit extraction (n % 10, n / 10). |
| lvl:arithmetic_operators@L4#0 \| level L4 way predict_a_change: Changing an operand's type changes the operator's meaning (int / versus double /). Reordering * and / changes integer results (59 * 100 / 60 is 98, 59 / 60 * 100 is 0). Replacing ^ with Math.pow gives a real power. |
| lvl:arithmetic_operators@L4#1 \| level L4 way transfer_to_a_new_program: Use the operators for arithmetic on numeric types. Use the Math library for powers, roots and absolute values, and parse numeric Strings before computing with them. |
| lvl:arithmetic_operators@L4#2 \| level L4 way diagnose_an_error: rule broken: int / and % by zero are undefined. Kind: run-time exception. Trigger class: A divisor that evaluates to 0 (empty count, zero input): ArithmeticException: / by zero. |
| lvl:arithmetic_operators@L4#3 \| level L4 way diagnose_an_error: rule broken: Arithmetic operators other than + are not defined for Strings. Kind: compile-time. Trigger class: "10" - 1 or "6" * "2": 'bad operand types for binary operator'. |
| lvl:arithmetic_operators@L4#4 \| level L4 way diagnose_an_error: rule broken: ^ is not exponentiation. Kind: silent logic error. Trigger class: Writing x^2 or 10^6 for a power (10^6 is 12). |
| lvl:arithmetic_operators@L4#5 \| level L4 way diagnose_an_error: rule broken: int arithmetic wraps silently on overflow. Kind: silent logic error. Trigger class: Results outside the int range. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{lvl:arithmetic_operators@L1#1 (Score: 0.45)}
{lvl:arithmetic_operators@L2#0 (Score: 0.35)}
{lvl:arithmetic_operators@L0#0 (Score: 0.2)}
```
Kept by pruning: lvl:arithmetic_operators@L1#1 (0.45), lvl:arithmetic_operators@L2#0 (0.35), lvl:arithmetic_operators@L0#0 (0.20)

Label prompt for level way lvl:arithmetic_operators@L1#1 (the model saw only the concept, the way's name 'states the rule' and its text; no level):
> Both operands must be numeric, and the result has the promoted type (int, long or double). * / % bind tighter than + -, all group left to right, and int / or % by zero throws ArithmeticException. Unary minus negates its operand (-x) and unary plus leaves it unchanged; they bind more tightly than * and /, so -a * b is (-a) * b.

Model's reply:
```
Label: not shown
Clauses: none
Confidence: 0.9
```

Label prompt for level way lvl:arithmetic_operators@L2#0 (the model saw only the concept, the way's name 'line by line trace' and its text; no level):
> The left operand is evaluated fully, then the right operand, and then the operator is applied in the promoted type.

Model's reply:
```
Label: not shown
Clauses: none
Confidence: 0.75
```

Label prompt for level way lvl:arithmetic_operators@L0#0 (the model saw only the concept, the way's name 'everyday reading' and its text; no level):
> In maths notation, multiplication can be implicit (2x), ^ or a superscript means a power, ÷ is exact division, and % means percent. In Java * must be written, / depends on the operand types, % is the remainder, and there is no power operator (^ is exclusive or).

Model's reply:
```
Label: not shown
Clauses: none
Confidence: 0.9
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| lvl:arithmetic_operators@L1#1 | not applied |  |  | 0.0 |  |  |
| lvl:arithmetic_operators@L2#0 | not applied |  |  | 0.0 |  |  |
| lvl:arithmetic_operators@L0#0 | not applied |  |  | 0.0 |  |  |

**Kept on a path at this depth** (best N in tiers: held misconception / broken edge, then held error, then correct / confirmed / shown):

mis:assignment->VariableKeepsOldValue [correct, tier 2, 0.38], lvl:assignment@L2#0 [shown, tier 2, 0.24], mis:assignment->AssignmentOppositeDirection [correct, tier 2, 0.15]

**Clause coverage after this depth:**
| clause | text | covered by |
|---|---|---|
| c1 | b | mis:assignment->VariableKeepsOldValue |
| c2 | because c++ moves to the next letter | mis:assignment->VariableKeepsOldValue |
| c3 | Then k = c + 1 is the letter after b | mis:assignment->VariableKeepsOldValue |
| c4 | so it prints c | not covered yet |

**Uncovered clauses bring in (BM25 of the uncovered clauses against unvisited concepts):** println (2.22), char_arithmetic (1.62), increment_operators (0.18)

**Graph check, not yet read (the walk may not stop while these remain):** own edges of char_arithmetic, own edges of increment_operators, own edges of println, pre:arithmetic_operators->expression, pre:assignment->increment_operators

Figure 4 (the graph after depth 1): C:\Users\magnu\OneDrive\Desktop\ES_VIterbi_Personalized_Learning\results\viewer\MY30_figure04.png

### Depth 2: current concepts 'assignment', 'expression', 'arithmetic_operators', 'println', 'char_arithmetic', 'increment_operators'

#### assignment, concept edges: 1 edges offered
Edges offered:
| edge |
|---|
| pre:assignment->increment_operators \| rule: i++ is shorthand for the assignment i = i + 1. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{pre:assignment->increment_operators (Score: 1.0)}
```
Kept by pruning: pre:assignment->increment_operators (1.00)

Label prompt for concept edge pre:assignment->increment_operators (assignment -> increment_operators, prerequisite):
> i++ is shorthand for the assignment i = i + 1.

Model's reply:
```
Label: confirmed
Clauses: 1, 2
Confidence: 0.7
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| pre:assignment->increment_operators | confirmed | 1.0 | 0.7 | 0.7 | c1, c2 | b; because c++ moves to the next letter |

#### expression, concept edges: 1 edges offered
Edges offered:
| edge |
|---|
| pre:arithmetic_operators->expression \| rule: An operator combines operand values a and b into a new value, so operators build larger expressions from smaller ones. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{pre:arithmetic_operators->expression (Score: 1.0)}
```
Kept by pruning: pre:arithmetic_operators->expression (1.00)

Label prompt for concept edge pre:arithmetic_operators->expression (arithmetic_operators -> expression, prerequisite):
> An operator combines operand values a and b into a new value, so operators build larger expressions from smaller ones.

Model's reply:
```
Label: confirmed
Clauses: 3, 4
Confidence: 0.6
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| pre:arithmetic_operators->expression | confirmed | 1.0 | 0.6 | 0.6 | c3, c4 | Then k = c + 1 is the letter after b; so it prints c |

#### println, misconceptions: 6 edges offered
Edges offered:
| edge |
|---|
| err:println->PrintWithoutFinalNewline \| wrong rule: Ends the output with print and expects it to appear right away. \| right rule: Finish a line of print calls with println; some systems hold print output until a newline is printed. |
| mis:println->IdentifierCaseInsensitive \| wrong rule: System.out.Println and System.out.println name the same method. \| right rule: Java is case-sensitive: names of variables, methods and classes that differ only in capitalization are different names. |
| mis:println->ParenthesesOnlyIfArgument \| wrong rule: println with nothing to print can be written System.out.println; without the parentheses. \| right rule: A method call always needs parentheses, so an empty line is printed with System.out.println();. |
| mis:println->PrintEqualsPrintln \| wrong rule: print and println do the same thing, so print(s1); print(s2); puts s1 and s2 on separate lines. \| right rule: println ends the line after printing and print does not, so print(s1); print(s2); puts s1 and s2 on the same line. |
| mis:println->PrintNewLineFirst \| wrong rule: println(s) prints a newline and then s. \| right rule: println(s) prints s and then the newline. |
| mis:println->PrintedTextIsExecuted \| wrong rule: System.out.println("x is 5"); sets x to 5 (text inside the quotes is run as code). \| right rule: Characters inside double quotes are printed literally; println only displays them and changes no variable. Only an assignment such as x = 5; sets x. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
mis:println->PrintEqualsPrintln (0.50), mis:println->PrintNewLineFirst (0.30), mis:println->PrintedTextIsExecuted (0.20)
```
Kept by pruning: mis:println->PrintEqualsPrintln (0.50), mis:println->PrintNewLineFirst (0.30), mis:println->PrintedTextIsExecuted (0.20)

Label prompt for the misconception / error edges (judged together). The model saw the program, the question, the numbered clauses, and these edges with their wrong rule and right rule:
| edge |
|---|
| mis:println->PrintEqualsPrintln \| wrong rule: print and println do the same thing, so print(s1); print(s2); puts s1 and s2 on separate lines. \| right rule: println ends the line after printing and print does not, so print(s1); print(s2); puts s1 and s2 on the same line. |
| mis:println->PrintNewLineFirst \| wrong rule: println(s) prints a newline and then s. \| right rule: println(s) prints s and then the newline. |
| mis:println->PrintedTextIsExecuted \| wrong rule: System.out.println("x is 5"); sets x to 5 (text inside the quotes is run as code). \| right rule: Characters inside double quotes are printed literally; println only displays them and changes no variable. Only an assignment such as x = 5; sets x. |
Model's reply:
```
mis:println->PrintEqualsPrintln | not applied | clauses: none | confidence: 0.85
mis:println->PrintNewLineFirst | not applied | clauses: none | confidence: 0.9
mis:println->PrintedTextIsExecuted | not applied | clauses: none | confidence: 0.9
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| mis:println->PrintEqualsPrintln | not applied |  |  | 0.0 |  |  |
| mis:println->PrintNewLineFirst | not applied |  |  | 0.0 |  |  |
| mis:println->PrintedTextIsExecuted | not applied |  |  | 0.0 |  |  |

#### println, level ways: 17 edges offered
Edges offered:
| edge |
|---|
| lvl:println@L0#0 \| level L0 way everyday_reading: Everyday reading: 'println' is just 'print', and 'new line' is something you do before writing. Java rule: println(x) prints x and then ends the line; println() alone just ends the line. |
| lvl:println@L0#3 \| level L0 way inconsistent_trace: Applies the println rule (print, then end line) unevenly: puts the newline before the text on one call and after it on another, or forgets that the next output starts on a new line. (here mixing in: "print and println behave the same (no newline difference)") |
| lvl:println@L1#0 \| level L1 way names_the_element: System.out.println is a library method that prints its argument followed by a line terminator ('print line'). |
| lvl:println@L1#1 \| level L1 way states_the_rule: println(String x) behaves as though it calls print(x) and then println(); println() terminates the current line by writing the line separator string. |
| lvl:println@L2#0 \| level L2 way line_by_line_trace: Evaluate the argument, print its characters at the current position, then write the line separator so the cursor moves to the beginning of the next line. |
| lvl:println@L2#1 \| level L2 way output_prediction: Output is the value's characters followed by a line break: println("Hello, "); println("World!"); prints two lines. |
| lvl:println@L2#2 \| level L2 way one_step_execution: One call appends the text and a line separator to the output; the cursor ends at the start of the next line; no variable changes and nothing is returned. |
| lvl:println@L3#0 \| level L3 way relation_to_neighbour: System.out.println(s); is a statement, so its line of output appears at its own place in the sequence. |
| lvl:println@L3#1 \| level L3 way relation_to_neighbour: println("s") outputs exactly the characters between the quotes and then ends the line. |
| lvl:println@L3#2 \| level L3 way relation_to_neighbour: print leaves the cursor on the line; println ends it; several prints followed by one println make one line. |
| lvl:println@L3#3 \| level L3 way relation_to_neighbour: println prints numbers with all their digits and always ends the line; printf formats each value by its conversion code and ends the line only where the format has %n or \n. |
| lvl:println@L3#4 \| level L3 way purpose_of_the_whole: Purpose: produce one complete line of output, e.g. each result on its own line, or end a line built with print. |
| lvl:println@L4#0 \| level L4 way predict_a_change: Replacing println with print joins the next output onto the same line (a typical logic error); the characters printed stay the same. |
| lvl:println@L4#1 \| level L4 way transfer_to_a_new_program: Use println when each output item belongs on its own line or to end a line; use print to continue a line and printf to control number formatting. |
| lvl:println@L4#2 \| level L4 way diagnose_an_error: rule broken: Finish a line of print calls with println. Kind: silent logic error. Trigger class: output ends with print, so the last line may not be shown or runs into the shell prompt |
| lvl:println@L4#3 \| level L4 way diagnose_an_error: rule broken: Method names are case-sensitive. Kind: compile-time. Trigger class: System.out.Println or system.out.println: cannot find symbol |
| lvl:println@L4#4 \| level L4 way diagnose_an_error: rule broken: Calls need parentheses. Kind: compile-time. Trigger class: System.out.println; without () |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{lvl:println@L2#1 (Score: 0.45)}
{lvl:println@L3#0 (Score: 0.3)}
{lvl:println@L2#0 (Score: 0.25)}
```
Kept by pruning: lvl:println@L2#1 (0.45), lvl:println@L3#0 (0.30), lvl:println@L2#0 (0.25)

Label prompt for level way lvl:println@L2#1 (the model saw only the concept, the way's name 'output prediction' and its text; no level):
> Output is the value's characters followed by a line break: println("Hello, "); println("World!"); prints two lines.

Model's reply:
```
Label: shown
Clauses: 1, 4
Confidence: 0.7
```

Label prompt for level way lvl:println@L3#0 (the model saw the concept, the way's name 'relation to neighbour', its text, where the way stops and whether the words must be correct; no level):
> System.out.println(s); is a statement, so its line of output appears at its own place in the sequence.
>
> Where this way stops: Two correct but separate rules are L1. Executing the two in sequence is L2. A relational answer may be correct or a relational error.

Model's reply:
```
Label: not shown
Clauses: none
Confidence: 0.6
```

Label prompt for level way lvl:println@L2#0 (the model saw only the concept, the way's name 'line by line trace' and its text; no level):
> Evaluate the argument, print its characters at the current position, then write the line separator so the cursor moves to the beginning of the next line.

Model's reply:
```
Label: shown
Clauses: 1, 4
Confidence: 0.65
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| lvl:println@L2#1 | shown | 0.45 | 0.7 | 0.32 | c1, c4 | b; so it prints c |
| lvl:println@L3#0 | not applied |  |  | 0.0 |  |  |
| lvl:println@L2#0 | shown | 0.25 | 0.65 | 0.16 | c1, c4 | b; so it prints c |

#### char_arithmetic, misconceptions: 1 edges offered
Edges offered:
| edge |
|---|
| mis:char_arithmetic->CharNotNumeric \| wrong rule: char is not a numeric type \| right rule: A char is encoded as a 16-bit integer, so arithmetic such as 'b' + 'c' or 'a' + 4 works on the character codes. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{mis:char_arithmetic->CharNotNumeric (Score: 1.0)}
```
Kept by pruning: mis:char_arithmetic->CharNotNumeric (1.00)

Label prompt for the misconception / error edges (judged together). The model saw the program, the question, the numbered clauses, and these edges with their wrong rule and right rule:
| edge |
|---|
| mis:char_arithmetic->CharNotNumeric \| wrong rule: char is not a numeric type \| right rule: A char is encoded as a 16-bit integer, so arithmetic such as 'b' + 'c' or 'a' + 4 works on the character codes. |
Model's reply:
```
mis:char_arithmetic->CharNotNumeric | held | clauses: 3, 4 | confidence: 0.6
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| mis:char_arithmetic->CharNotNumeric | held | 1.0 | 0.6 | 0.6 | c3, c4 | Then k = c + 1 is the letter after b; so it prints c |

#### char_arithmetic, level ways: 14 edges offered
Edges offered:
| edge |
|---|
| lvl:char_arithmetic@L0#0 \| level L0 way everyday_reading: In everyday use letters are not numbers, so 'a' + 1 seems meaningless or should give "a1". Java promotes each char to its int code, so 'a' + 1 is 98. |
| lvl:char_arithmetic@L0#2 \| level L0 way inconsistent_trace: Points to LT (chars become int codes before the operator is applied). Applied unevenly, a student converts to codes in one step but keeps letters in another, e.g. printing 'b' + 'c' as "bc". (here mixing in: "char is not a numeric type") |
| lvl:char_arithmetic@L1#0 \| level L1 way names_the_element: Char arithmetic: applying arithmetic or comparison operators to char values, which act on their Unicode codes. |
| lvl:char_arithmetic@L1#1 \| level L1 way states_the_rule: char operands of arithmetic are promoted to int, so the result is an int. Casting an int to char gives the character with that code. ++, -- and comparisons work directly on chars. |
| lvl:char_arithmetic@L2#0 \| level L2 way line_by_line_trace: Each char operand is replaced by its code (promoted to int) and the operation runs in int. A cast written outside the parentheses, as in (char) ('a' + 4), is applied last. |
| lvl:char_arithmetic@L2#1 \| level L2 way output_prediction: 'b' + 'c' is the int 197. 'a' + 4 is 101. (char) ('a' + 4) is 'e'. 'A' < 'a' is true. |
| lvl:char_arithmetic@L2#2 \| level L2 way one_step_execution: For char c = 'A', c++ sets c to 'B'. c = c + 1; is rejected, because the right side is an int. |
| lvl:char_arithmetic@L3#0 \| level L3 way relation_to_neighbour: Char arithmetic uses each char's numeric code, so the result is an int, not a char, unless it is cast back. |
| lvl:char_arithmetic@L3#1 \| level L3 way purpose_of_the_whole: Plans: shifting letters (Caesar cipher), turning a digit char into its value (c - '0'), looping over 'A'..'Z', and testing whether a char is in a range. |
| lvl:char_arithmetic@L4#0 \| level L4 way predict_a_change: Adding or removing the (char) cast changes the output from a number to a letter. Changing 'a' + 4 to "a" + 4 makes it concatenation ("a4"). |
| lvl:char_arithmetic@L4#1 \| level L4 way transfer_to_a_new_program: Use char arithmetic when the computation depends on character order or codes (alphabet loops, ciphers, digit values). To join characters into text, use String + or a String instead. |
| lvl:char_arithmetic@L4#2 \| level L4 way diagnose_an_error: rule broken: Arithmetic on chars yields an int, which needs a cast to go back into a char. Kind: compile-time. Trigger class: char next = c + 1; or char d = 'a' + k;: 'possible lossy conversion from int to char'. |
| lvl:char_arithmetic@L4#3 \| level L4 way diagnose_an_error: rule broken: Without a cast the int code is printed, not the letter. Kind: silent logic error. Trigger class: Printing c + 1 or 'a' + i when a letter was expected. |
| lvl:char_arithmetic@L4#4 \| level L4 way diagnose_an_error: rule broken: A char compares by its code, not by the digit it shows. Kind: silent logic error. Trigger class: Comparing a char with an int as if it were a digit (seat <= 3 for seat = 'A'). |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{lvl:char_arithmetic@L0#2 (Score: 0.5)}
{lvl:char_arithmetic@L2#2 (Score: 0.3)}
{lvl:char_arithmetic@L3#0 (Score: 0.2)}
```
Kept by pruning: lvl:char_arithmetic@L0#2 (0.50), lvl:char_arithmetic@L2#2 (0.30), lvl:char_arithmetic@L3#0 (0.20)

Label prompt for level way lvl:char_arithmetic@L0#2 (the model saw only the concept, the way's name 'inconsistent trace' and its text; no level):
> Points to LT (chars become int codes before the operator is applied). Applied unevenly, a student converts to codes in one step but keeps letters in another, e.g. printing 'b' + 'c' as "bc". (here mixing in: "char is not a numeric type")

Model's reply:
```
Label: not shown
Clauses: none
Confidence: 0.6
```

Label prompt for level way lvl:char_arithmetic@L2#2 (the model saw only the concept, the way's name 'one step execution' and its text; no level):
> For char c = 'A', c++ sets c to 'B'. c = c + 1; is rejected, because the right side is an int.

Model's reply:
```
Label: shown
Clauses: 1, 2
Confidence: 0.8
```

Label prompt for level way lvl:char_arithmetic@L3#0 (the model saw the concept, the way's name 'relation to neighbour', its text, where the way stops and whether the words must be correct; no level):
> Char arithmetic uses each char's numeric code, so the result is an int, not a char, unless it is cast back.
>
> Where this way stops: Two correct but separate rules are L1. Executing the two in sequence is L2. A relational answer may be correct or a relational error.

Model's reply:
```
Label: wrong
Clauses: 3, 4
Confidence: 0.8
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| lvl:char_arithmetic@L0#2 | not applied |  |  | 0.0 |  |  |
| lvl:char_arithmetic@L2#2 | shown | 0.3 | 0.8 | 0.24 | c1, c2 | b; because c++ moves to the next letter |

#### increment_operators, misconceptions: 5 edges offered
Edges offered:
| edge |
|---|
| mis:increment_operators->IdiomOverridesCode \| wrong rule: An array loop processes the whole array from index 0 to length-1 and increments its index at the end of the body, whatever the code says. \| right rule: The loop visits exactly the indices that its initialisation, guard and update produce, in the order in which its statements are written. |
| mis:increment_operators->IncrementByTwo \| wrong rule: i++ increases i by 2. \| right rule: i++ (and ++i) increases i by exactly 1. |
| mis:increment_operators->PostIncrementAssignsLater \| wrong rule: i = i++ increases i by 1. \| right rule: i++ evaluates to the old value, so i = i++ stores the old value back. |
| mis:increment_operators->PreIncrementBeforeLoop \| wrong rule: ++i in the for-update runs before the body each pass \| right rule: The update runs after each pass of the body, so with either ++i or i++ the first pass uses i = s. |
| mis:increment_operators->PrePostIncrementSameValue \| wrong rule: x = i++ and x = ++i store the same value in x. \| right rule: Both increment i, but ++i has the value after the increment and i++ the value before. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
mis:increment_operators->IncrementByTwo (0.80), mis:increment_operators->PrePostIncrementSameValue (0.12), mis:increment_operators->PostIncrementAssignsLater (0.08)
```
Kept by pruning: mis:increment_operators->IncrementByTwo (0.80), mis:increment_operators->PrePostIncrementSameValue (0.12), mis:increment_operators->PostIncrementAssignsLater (0.08)

Label prompt for the misconception / error edges (judged together). The model saw the program, the question, the numbered clauses, and these edges with their wrong rule and right rule:
| edge |
|---|
| mis:increment_operators->IncrementByTwo \| wrong rule: i++ increases i by 2. \| right rule: i++ (and ++i) increases i by exactly 1. |
| mis:increment_operators->PrePostIncrementSameValue \| wrong rule: x = i++ and x = ++i store the same value in x. \| right rule: Both increment i, but ++i has the value after the increment and i++ the value before. |
| mis:increment_operators->PostIncrementAssignsLater \| wrong rule: i = i++ increases i by 1. \| right rule: i++ evaluates to the old value, so i = i++ stores the old value back. |
Model's reply:
```
mis:increment_operators->IncrementByTwo | correct | clauses: 1, 2 | confidence: 0.9
mis:increment_operators->PrePostIncrementSameValue | not applied | clauses: none | confidence: 0.9
mis:increment_operators->PostIncrementAssignsLater | not applied | clauses: none | confidence: 0.9
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| mis:increment_operators->IncrementByTwo | correct | 0.8 | 0.9 | 0.72 | c1, c2 | b; because c++ moves to the next letter |
| mis:increment_operators->PrePostIncrementSameValue | not applied |  |  | 0.0 |  |  |
| mis:increment_operators->PostIncrementAssignsLater | not applied |  |  | 0.0 |  |  |

#### increment_operators, level ways: 16 edges offered
Edges offered:
| edge |
|---|
| lvl:increment_operators@L0#0 \| level L0 way everyday_reading: Folk meaning: '++' reads as 'plus plus' (add twice) or as a maths symbol with no effect, and i++ inside an expression is read as 'add 1 at some later time'. In Java i++ and ++i each add exactly 1 to i immediately when evaluated; they differ only in the value the expression yields. |
| lvl:increment_operators@L0#3 \| level L0 way inconsistent_trace: Applies the increment rule (LT) unevenly: uses the old value in one expression and the new value in another for the same i++, or performs the increment at the end of the loop body instead of where it is written. (here mixing in: "x = i++ and x = ++i store the same value in x") |
| lvl:increment_operators@L1#0 \| level L1 way names_the_element: ++ and -- are the increment and decrement operators: shorthand that adds 1 to (or subtracts 1 from) a numeric variable. |
| lvl:increment_operators@L1#1 \| level L1 way states_the_rule: ++ has the same effect as i = i + 1 and -- the same as i = i - 1; as statements i++ and ++i are the same, but in expressions ++i has the value after the increment and i++ the value before. |
| lvl:increment_operators@L2#0 \| level L2 way line_by_line_trace: i++: fetch the value of i (that is the expression's value), then store i + 1 into i. ++i: store i + 1 into i, and the new value is the expression's value. Both happen before the rest of the enclosing expression continues. |
| lvl:increment_operators@L2#1 \| level L2 way output_prediction: With i = 5: x = i++ gives x = 5, i = 6; x = ++i gives x = 6, i = 6; i = i++ leaves i = 5. |
| lvl:increment_operators@L2#2 \| level L2 way one_step_execution: One execution changes exactly one variable (i) by exactly 1 and returns its old (i++) or new (++i) value. |
| lvl:increment_operators@L3#0 \| level L3 way relation_to_neighbour: The usual for-loop update is i++ (shorthand for i = i + 1); as a stand-alone update statement ++i and i++ give the same loop. |
| lvl:increment_operators@L3#1 \| level L3 way relation_to_neighbour: Inside a larger expression the result depends on which value (old or new) the increment yields and on left-to-right evaluation, e.g. j += j++ in Exercise 1.3.6. |
| lvl:increment_operators@L3#2 \| level L3 way relation_to_neighbour: i++ is shorthand for the assignment i = i + 1 (and i += k for i = i + k), so it changes the variable's stored value. |
| lvl:increment_operators@L3#3 \| level L3 way relation_to_neighbour: i++, ++i and i += 1 all add 1 to i; ++ and -- change a variable only by one and are normally used for integers, while i += k works for any amount and with any arithmetic operator (-=, *=, /=, %=). |
| lvl:increment_operators@L3#4 \| level L3 way purpose_of_the_whole: Plan/role: the update of a stepper or counter (count++ in a counter, i++ in a counted loop). |
| lvl:increment_operators@L4#0 \| level L4 way predict_a_change: As a stand-alone statement, replacing i++ by ++i, i += 1 or i = i + 1 preserves behaviour; inside an expression (x = i++ vs x = ++i) the swap changes the value used by 1. |
| lvl:increment_operators@L4#1 \| level L4 way transfer_to_a_new_program: Use i++ / i-- as stand-alone statements and in for-loop updates; avoid them inside larger expressions (x = ++i), as the book does, and use += for steps other than 1. |
| lvl:increment_operators@L4#2 \| level L4 way diagnose_an_error: rule broken: i = i++ stores the old value back. Kind: silent logic error. Trigger class: Writing i = i++ to increment: i never changes, so a loop driven by it is infinite. |
| lvl:increment_operators@L4#3 \| level L4 way diagnose_an_error: rule broken: ++ and -- apply only to a variable. Kind: compile-time. Trigger class: Applying ++ to a value that is not a variable, e.g. 5++ or (i + 1)++: compile-time error. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{lvl:increment_operators@L2#2 (Score: 0.5)}
{lvl:increment_operators@L2#1 (Score: 0.3)}
{lvl:increment_operators@L3#2 (Score: 0.2)}
```
Kept by pruning: lvl:increment_operators@L2#2 (0.50), lvl:increment_operators@L2#1 (0.30), lvl:increment_operators@L3#2 (0.20)

Label prompt for level way lvl:increment_operators@L2#2 (the model saw only the concept, the way's name 'one step execution' and its text; no level):
> One execution changes exactly one variable (i) by exactly 1 and returns its old (i++) or new (++i) value.

Model's reply:
```
Label: shown
Clauses: 1, 2
Confidence: 0.7
```

Label prompt for level way lvl:increment_operators@L2#1 (the model saw only the concept, the way's name 'output prediction' and its text; no level):
> With i = 5: x = i++ gives x = 5, i = 6; x = ++i gives x = 6, i = 6; i = i++ leaves i = 5.

Model's reply:
```
Label: shown
Clauses: 1, 2
Confidence: 0.7
```

Label prompt for level way lvl:increment_operators@L3#2 (the model saw the concept, the way's name 'relation to neighbour', its text, where the way stops and whether the words must be correct; no level):
> i++ is shorthand for the assignment i = i + 1 (and i += k for i = i + k), so it changes the variable's stored value.
>
> Where this way stops: Two correct but separate rules are L1. Executing the two in sequence is L2. A relational answer may be correct or a relational error.

Model's reply:
```
Label: shown
Clauses: 2, 3
Confidence: 0.55
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| lvl:increment_operators@L2#2 | shown | 0.5 | 0.7 | 0.35 | c1, c2 | b; because c++ moves to the next letter |
| lvl:increment_operators@L2#1 | shown | 0.3 | 0.7 | 0.21 | c1, c2 | b; because c++ moves to the next letter |
| lvl:increment_operators@L3#2 | shown | 0.2 | 0.55 | 0.11 | c2, c3 | because c++ moves to the next letter; Then k = c + 1 is the letter after b |

**Kept on a path at this depth** (best N in tiers: held misconception / broken edge, then held error, then correct / confirmed / shown):

mis:char_arithmetic->CharNotNumeric [held, tier 0, 0.60], mis:increment_operators->IncrementByTwo [correct, tier 2, 0.72], pre:assignment->increment_operators [confirmed, tier 2, 0.70]

**Clause coverage after this depth:**
| clause | text | covered by |
|---|---|---|
| c1 | b | mis:assignment->VariableKeepsOldValue |
| c2 | because c++ moves to the next letter | mis:assignment->VariableKeepsOldValue |
| c3 | Then k = c + 1 is the letter after b | mis:assignment->VariableKeepsOldValue |
| c4 | so it prints c | pre:arithmetic_operators->expression |

**Graph check, not yet read (the walk may not stop while these remain):** pre:char->char_arithmetic, pre:statement->println

Figure 5 (the graph after depth 2): C:\Users\magnu\OneDrive\Desktop\ES_VIterbi_Personalized_Learning\results\viewer\MY30_figure05.png

### Depth 3: current concepts 'char_arithmetic', 'increment_operators', 'assignment', 'println'

#### char_arithmetic, concept edges: 1 edges offered
Edges offered:
| edge |
|---|
| pre:char->char_arithmetic \| rule: Char arithmetic uses the numeric code stored for each char. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{pre:char->char_arithmetic (Score: 1.0)}
```
Kept by pruning: pre:char->char_arithmetic (1.00)

Label prompt for concept edge pre:char->char_arithmetic (char -> char_arithmetic, prerequisite):
> Char arithmetic uses the numeric code stored for each char.

Model's reply:
```
Label: broken
Clauses: 3, 4
Confidence: 0.9
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| pre:char->char_arithmetic | broken | 1.0 | 0.9 | 0.9 | c3, c4 | Then k = c + 1 is the letter after b; so it prints c |

#### println, concept edges: 1 edges offered
Edges offered:
| edge |
|---|
| pre:statement->println \| rule: System.out.println(s); is itself a statement, so its line of output appears at its own place in the sequence. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{pre:statement->println (Score: 1.0)}
```
Kept by pruning: pre:statement->println (1.00)

Label prompt for concept edge pre:statement->println (statement -> println, prerequisite):
> System.out.println(s); is itself a statement, so its line of output appears at its own place in the sequence.

Model's reply:
```
Label: confirmed
Clauses: 1, 4
Confidence: 0.7
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| pre:statement->println | confirmed | 1.0 | 0.7 | 0.7 | c1, c4 | b; so it prints c |

**Kept on a path at this depth** (best N in tiers: held misconception / broken edge, then held error, then correct / confirmed / shown):

pre:char->char_arithmetic [broken, tier 0, 0.90], pre:statement->println [confirmed, tier 2, 0.70]

reached across pre:char->char_arithmetic, entered next: char

reached across pre:statement->println, entered next: statement

**Clause coverage after this depth:**
| clause | text | covered by |
|---|---|---|
| c1 | b | mis:assignment->VariableKeepsOldValue |
| c2 | because c++ moves to the next letter | mis:assignment->VariableKeepsOldValue |
| c3 | Then k = c + 1 is the letter after b | mis:assignment->VariableKeepsOldValue |
| c4 | so it prints c | pre:arithmetic_operators->expression |

**Graph check, not yet read (the walk may not stop while these remain):** own edges of char, own edges of statement

Figure 6 (the graph after depth 3): C:\Users\magnu\OneDrive\Desktop\ES_VIterbi_Personalized_Learning\results\viewer\MY30_figure06.png

### Depth 4: current concepts 'char', 'statement'

#### char, misconceptions: 1 edges offered
Edges offered:
| edge |
|---|
| mis:char->CharNotNumeric \| wrong rule: A char is only a letter, so c + k is an error. \| right rule: A char is encoded as a 16-bit integer, so arithmetic such as 'b' + 'c' or 'a' + 4 works on the character codes. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{mis:char->CharNotNumeric (Score: 1.0)}
```
Kept by pruning: mis:char->CharNotNumeric (1.00)

Label prompt for the misconception / error edges (judged together). The model saw the program, the question, the numbered clauses, and these edges with their wrong rule and right rule:
| edge |
|---|
| mis:char->CharNotNumeric \| wrong rule: A char is only a letter, so c + k is an error. \| right rule: A char is encoded as a 16-bit integer, so arithmetic such as 'b' + 'c' or 'a' + 4 works on the character codes. |
Model's reply:
```
mis:char->CharNotNumeric | not applied | clauses: none | confidence: 0.6
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| mis:char->CharNotNumeric | not applied |  |  | 0.0 |  |  |

#### char, level ways: 19 edges offered
Edges offered:
| edge |
|---|
| lvl:char@L0#0 \| level L0 way everyday_reading: In everyday life '7' and 7 are the same thing, and a character is a letter, not a number. A Java char is a 16-bit numeric code: '7' has code 55, and 'a' + 1 is the int 98. |
| lvl:char@L0#2 \| level L0 way inconsistent_trace: Points to LT (a char in arithmetic becomes its int code). Applied unevenly, a student treats 'b' + 'c' as 197 in one exercise but prints it as "bc" in another. (here mixing in: "char is not a numeric type") |
| lvl:char@L1#0 \| level L1 way names_the_element: char: the primitive type for a single 16-bit Unicode character, such as 'a', '%' or '\n'. |
| lvl:char@L1#1 \| level L1 way states_the_rule: A char literal is exactly one character (or one escape sequence) in single quotes. Values range from '\u0000' to '\uffff' (0 to 65535), and char is an integral type. A char literal is one character in single quotes ('a'); a String literal is any sequence in double quotes ("a"), so 'a' and "a" have different types and 'ab' does not compile. |
| lvl:char@L2#0 \| level L2 way line_by_line_trace: When a char meets an arithmetic operator, it is first promoted to int (its code) and the operation runs in int. Storing the result back in a char needs an explicit cast. |
| lvl:char@L2#1 \| level L2 way output_prediction: System.out.println('b') prints b. 'b' + 'c' is the int 197. (char) ('a' + 4) is 'e'. |
| lvl:char@L2#2 \| level L2 way one_step_execution: c++ on char c = 'A' makes c 'B', because increment works on chars directly. c = c + 1; does not compile, because the right side is an int. |
| lvl:char@L3#0 \| level L3 way relation_to_neighbour: A char is stored as an unsigned 16-bit code, so in arithmetic it acts as an int ('a' + 1 is 98). Going from int to char needs a cast. |
| lvl:char@L3#1 \| level L3 way relation_to_neighbour: A char widens automatically to double (its code), but a double needs a cast to become a char. A char never holds a fractional part. |
| lvl:char@L3#2 \| level L3 way relation_to_neighbour: char and boolean are unrelated: there is no conversion or cast between them, and 'c' is never true or false. |
| lvl:char@L3#3 \| level L3 way relation_to_neighbour: Char arithmetic works on each char's numeric code and yields an int. A cast turns the result back into a character. |
| lvl:char@L3#4 \| level L3 way relation_to_neighbour: char is one of the eight primitive types: the unsigned 16-bit integral one, used for single characters. |
| lvl:char@L3#5 \| level L3 way relation_to_neighbour: 'a' is a char (one 16-bit character code, a primitive); "a" is a String (a sequence of characters, an object). 'a' + 'b' is the int 195, while "a" + "b" is "ab". |
| lvl:char@L3#6 \| level L3 way purpose_of_the_whole: A char holds one character: processing text one character at a time (charAt), looping over 'A'..'Z', or shifting letters in a cipher. |
| lvl:char@L4#0 \| level L4 way predict_a_change: Changing 'A' to "A" changes the type to String, so + concatenates instead of adding. Changing a char variable to int keeps the arithmetic, but println then prints numbers instead of letters. |
| lvl:char@L4#1 \| level L4 way transfer_to_a_new_program: Use char for one character from a literal or from charAt, especially when the character's code matters (alphabet loops, ciphers). Use String for text of any length. |
| lvl:char@L4#2 \| level L4 way diagnose_an_error: rule broken: A char literal holds exactly one character. Kind: compile-time. Trigger class: Several characters in single quotes ('ab') or a word in single quotes: 'unclosed character literal'. |
| lvl:char@L4#3 \| level L4 way diagnose_an_error: rule broken: int arithmetic on chars yields an int, which cannot go into a char without a cast. Kind: compile-time. Trigger class: char c = 'a' + i; or c = c + 1; with variable i: 'possible lossy conversion from int to char'. |
| lvl:char@L4#4 \| level L4 way diagnose_an_error: rule broken: A char compares by its code, not by the digit or letter it shows. Kind: silent logic error. Trigger class: Comparing a char with an int as if it were a digit (seat <= 3 for seat = 'A'), or printing c + 1 expecting a letter. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{lvl:char@L0#0 (Score: 0.5)}
{lvl:char@L2#2 (Score: 0.3)}
{lvl:char@L3#3 (Score: 0.2)}
```
Kept by pruning: lvl:char@L0#0 (0.50), lvl:char@L2#2 (0.30), lvl:char@L3#3 (0.20)

Label prompt for level way lvl:char@L0#0 (the model saw only the concept, the way's name 'everyday reading' and its text; no level):
> In everyday life '7' and 7 are the same thing, and a character is a letter, not a number. A Java char is a 16-bit numeric code: '7' has code 55, and 'a' + 1 is the int 98.

Model's reply:
```
Label: shown
Clauses: 3, 4
Confidence: 0.85
```

Label prompt for level way lvl:char@L2#2 (the model saw only the concept, the way's name 'one step execution' and its text; no level):
> c++ on char c = 'A' makes c 'B', because increment works on chars directly. c = c + 1; does not compile, because the right side is an int.

Model's reply:
```
Label: shown
Clauses: 1, 2
Confidence: 0.75
```

Label prompt for level way lvl:char@L3#3 (the model saw the concept, the way's name 'relation to neighbour', its text, where the way stops and whether the words must be correct; no level):
> Char arithmetic works on each char's numeric code and yields an int. A cast turns the result back into a character.
>
> Where this way stops: Two correct but separate rules are L1. Executing the two in sequence is L2. A relational answer may be correct or a relational error.

Model's reply:
```
Label: wrong
Clauses: 3, 4
Confidence: 0.8
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| lvl:char@L0#0 | shown | 0.5 | 0.85 | 0.42 | c3, c4 | Then k = c + 1 is the letter after b; so it prints c |
| lvl:char@L2#2 | shown | 0.3 | 0.75 | 0.22 | c1, c2 | b; because c++ moves to the next letter |

#### statement, misconceptions: 5 edges offered
Edges offered:
| edge |
|---|
| err:statement->StatementNeedsNoTerminator \| wrong rule: A statement still compiles and runs if the semicolon at its end is left out, or if a stray ; is put right after if (c) or for (...). \| right rule: Each statement must end with ;, otherwise javac reports ';' expected. |
| mis:statement->ComputerFillsInIntent \| wrong rule: The computer fills in omitted steps or values that the programmer meant, e.g. REPEAT 4 [FORWARD 30] draws a square without a turn command. \| right rule: The computer executes only what the code states; every needed step and value must be written. |
| mis:statement->ProgramLooksAhead \| wrong rule: The program knows or sees what later lines will do and acts on those goals at the current line, e.g. it stops 'at ten' because it wants to draw a box. \| right rule: Each statement executes using only the current state; later lines have no effect until control reaches them. |
| mis:statement->StatementsRunInAnyOrder \| wrong rule: Statements in a program can run in any order. \| right rule: Without control statements, statements run once each, top to bottom. |
| mis:statement->WhitespaceIsSignificant \| wrong rule: Line breaks and indentation change what the program does, so each statement must be on its own line. \| right rule: Java compilers consider all whitespace in program text (outside quotation marks) to be equivalent; layout is for human readers. |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{mis:statement->StatementsRunInAnyOrder (Score: 0.45)}
{mis:statement->ProgramLooksAhead (Score: 0.35)}
{mis:statement->ComputerFillsInIntent (Score: 0.2)}
```
Kept by pruning: mis:statement->StatementsRunInAnyOrder (0.45), mis:statement->ProgramLooksAhead (0.35), mis:statement->ComputerFillsInIntent (0.20)

Label prompt for the misconception / error edges (judged together). The model saw the program, the question, the numbered clauses, and these edges with their wrong rule and right rule:
| edge |
|---|
| mis:statement->StatementsRunInAnyOrder \| wrong rule: Statements in a program can run in any order. \| right rule: Without control statements, statements run once each, top to bottom. |
| mis:statement->ProgramLooksAhead \| wrong rule: The program knows or sees what later lines will do and acts on those goals at the current line, e.g. it stops 'at ten' because it wants to draw a box. \| right rule: Each statement executes using only the current state; later lines have no effect until control reaches them. |
| mis:statement->ComputerFillsInIntent \| wrong rule: The computer fills in omitted steps or values that the programmer meant, e.g. REPEAT 4 [FORWARD 30] draws a square without a turn command. \| right rule: The computer executes only what the code states; every needed step and value must be written. |
Model's reply:
```
mis:statement->StatementsRunInAnyOrder | correct | clauses: 2, 3 | confidence: 0.7
mis:statement->ProgramLooksAhead | not applied | clauses: none | confidence: 0.8
mis:statement->ComputerFillsInIntent | not applied | clauses: none | confidence: 0.75
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| mis:statement->StatementsRunInAnyOrder | correct | 0.45 | 0.7 | 0.32 | c2, c3 | because c++ moves to the next letter; Then k = c + 1 is the letter after b |
| mis:statement->ProgramLooksAhead | not applied |  |  | 0.0 |  |  |
| mis:statement->ComputerFillsInIntent | not applied |  |  | 0.0 |  |  |

#### statement, level ways: 19 edges offered
Edges offered:
| edge |
|---|
| lvl:statement@L0#0 \| level L0 way everyday_reading: Everyday reading: a program is read like a text or a list of wishes that the computer takes in all at once, so line order, goals of later lines or what the writer meant can matter. Java rule: each statement is one step, ended by ;, executed once, in written order, using only the current state. |
| lvl:statement@L0#2 \| level L0 way inconsistent_trace: Applies the sequencing rule (LT) unevenly: executes the statements in order on some lines but lets a later statement's effect leak into an earlier one, or skips or repeats a statement on one pass. (here mixing in: "The computer fills in omitted steps or values that the programmer meant, e.g. REPEAT 4 [FORWARD 30] draws a square without a turn command") |
| lvl:statement@L1#0 \| level L1 way names_the_element: A statement is one step of a program (a declaration, assignment, method call such as System.out.println(...), or control statement), ended by a semicolon when it is a simple statement. |
| lvl:statement@L1#1 \| level L1 way states_the_rule: A method body is a sequence of statements enclosed in braces and each followed by a semicolon; statements are executed for their effect and have no value; an expression statement evaluates its expression and discards any value. |
| lvl:statement@L2#0 \| level L2 way line_by_line_trace: Statements run one at a time, from first to last; each completes (normally or abruptly) before the next starts. |
| lvl:statement@L2#1 \| level L2 way output_prediction: A statement has no value; its result is its effect: a changed variable, printed output, or a change of control flow. |
| lvl:statement@L2#2 \| level L2 way one_step_execution: Executing one statement applies its single effect to the current state (e.g. prints one string, or stores one value) and then control moves to the next statement. |
| lvl:statement@L3#0 \| level L3 way relation_to_neighbour: Statements live in main's body; running the program executes main's statements in order. |
| lvl:statement@L3#1 \| level L3 way relation_to_neighbour: A block groups a sequence of statements in braces; the body of main() is such a block. |
| lvl:statement@L3#2 \| level L3 way relation_to_neighbour: System.out.print(s); is a statement, so its output appears exactly at its place in the sequence, with no newline. |
| lvl:statement@L3#3 \| level L3 way relation_to_neighbour: System.out.println(s); is a statement, so its line of output appears at its place in the sequence; swapping two println statements swaps the output lines. |
| lvl:statement@L3#4 \| level L3 way relation_to_neighbour: Control flow is the order in which statements run; without control statements it is straight-line, each once in order. |
| lvl:statement@L3#5 \| level L3 way relation_to_neighbour: A lone ; is the empty statement, which does nothing; it can fill a for-loop part or, by accident, end an if or loop header. |
| lvl:statement@L3#6 \| level L3 way relation_to_neighbour: An algorithm becomes a program as a sequence of statements, executed once each in the order given. |
| lvl:statement@L3#7 \| level L3 way purpose_of_the_whole: Purpose: a statement is the unit of action; a program is characterized by its sequence of statements, each doing one step of the algorithm. |
| lvl:statement@L4#0 \| level L4 way predict_a_change: Swapping two statements that touch the same variable or the output generally changes the result; swapping independent statements, or changing only whitespace between them, keeps it. |
| lvl:statement@L4#1 \| level L4 way diagnose_an_error: rule broken: Each simple statement must end with ;. Kind: compile-time. Trigger class: omitting the ; at the end of a statement: javac reports ';' expected (often at the end of that line or the next) |
| lvl:statement@L4#2 \| level L4 way transfer_to_a_new_program: Write one statement per step and order them as the algorithm requires; straight-line sequence suffices when every step runs once, otherwise use conditionals or loops. |
| lvl:statement@L4#3 \| level L4 way diagnose_an_error: rule broken: A ; directly after an if/while/for header is an empty statement. Kind: silent logic error. Trigger class: if (x > 0); or while (cond); followed by the intended body |

Prune: the model's reply (edge id and score; the kept edges sum to 1):
```
{lvl:statement@L2#0 (Score: 0.45)}
{lvl:statement@L2#2 (Score: 0.35)}
{lvl:statement@L2#1 (Score: 0.2)}
```
Kept by pruning: lvl:statement@L2#0 (0.45), lvl:statement@L2#2 (0.35), lvl:statement@L2#1 (0.20)

Label prompt for level way lvl:statement@L2#0 (the model saw only the concept, the way's name 'line by line trace' and its text; no level):
> Statements run one at a time, from first to last; each completes (normally or abruptly) before the next starts.

Model's reply:
```
Label: shown
Clauses: 2, 3
Confidence: 0.8
```

Label prompt for level way lvl:statement@L2#2 (the model saw only the concept, the way's name 'one step execution' and its text; no level):
> Executing one statement applies its single effect to the current state (e.g. prints one string, or stores one value) and then control moves to the next statement.

Model's reply:
```
Label: shown
Clauses: 1, 2, 3
Confidence: 0.7
```

Label prompt for level way lvl:statement@L2#1 (the model saw only the concept, the way's name 'output prediction' and its text; no level):
> A statement has no value; its result is its effect: a changed variable, printed output, or a change of control flow.

Model's reply:
```
Label: shown
Clauses: 1, 2
Confidence: 0.7
```

Parsed labels:
| edge | label | prune score | confidence | score | clauses | words |
|---|---|---|---|---|---|---|
| lvl:statement@L2#0 | shown | 0.45 | 0.8 | 0.36 | c2, c3 | because c++ moves to the next letter; Then k = c + 1 is the letter after b |
| lvl:statement@L2#2 | shown | 0.35 | 0.7 | 0.24 | c1, c2, c3 | b; because c++ moves to the next letter; Then k = c + 1 is the letter after b |
| lvl:statement@L2#1 | shown | 0.2 | 0.7 | 0.14 | c1, c2 | b; because c++ moves to the next letter |

**Kept on a path at this depth** (best N in tiers: held misconception / broken edge, then held error, then correct / confirmed / shown):

lvl:char@L0#0 [shown, tier 2, 0.42], lvl:statement@L2#0 [shown, tier 2, 0.36], mis:statement->StatementsRunInAnyOrder [correct, tier 2, 0.32]

**Clause coverage after this depth:**
| clause | text | covered by |
|---|---|---|
| c1 | b | mis:assignment->VariableKeepsOldValue |
| c2 | because c++ moves to the next letter | mis:assignment->VariableKeepsOldValue |
| c3 | Then k = c + 1 is the letter after b | mis:assignment->VariableKeepsOldValue |
| c4 | so it prints c | pre:arithmetic_operators->expression |

Figure 7 (the graph after depth 4): C:\Users\magnu\OneDrive\Desktop\ES_VIterbi_Personalized_Learning\results\viewer\MY30_figure07.png

## 4. Diagnosis (rules over the labelled graph, no model)
Root-cause walk: held on ['char_arithmetic'], broken at [] (consequences: pre:char->char_arithmetic), prerequisites {'expression': ['arithmetic_operators'], 'increment_operators': ['assignment'], 'char_arithmetic': ['char'], 'println': ['statement']}
- way lvl:expression@L3#0 not counted: confidence 0.55 is not above 0.60
- way lvl:increment_operators@L3#2 not counted: confidence 0.55 is not above 0.60
- assignment: L2 via line_by_line_trace "because c++ moves to the next letter; Then k = c + 1 is the letter after b"
- char: L2 via one_step_execution "b; because c++ moves to the next letter"
- char_arithmetic: L0 via misconception "Then k = c + 1 is the letter after b; so it prints c"
- increment_operators: L2 via one_step_execution "b; because c++ moves to the next letter"
- println: L2 via output_prediction "b; so it prints c"
- statement: L2 via line_by_line_trace "because c++ moves to the next letter; Then k = c + 1 is the letter after b"

**Stop:** sufficient at depth 4; prompts {'prune': 20, 'label': 36}, fresh model calls 0, cache hits 56

### Held misconceptions
| concept | misconception | kind | quote | score | shares_evidence_with |
|---|---|---|---|---|---|
| char_arithmetic | CharNotNumeric | misconception | Then k = c + 1 is the letter after b; so it prints c | 0.6 |  |

### Broken concept edges
| edge | quote | score | consequence_of |
|---|---|---|---|
| pre:char->char_arithmetic | Then k = c + 1 is the letter after b; so it prints c | 0.9 | mis:char_arithmetic->CharNotNumeric |

### Root cause: char_arithmetic / CharNotNumeric

### Level per concept
| concept | level | way | misconception | source | quote | rule | also | note |
|---|---|---|---|---|---|---|---|---|
| assignment | L2 | line_by_line_trace |  | level_way | because c++ moves to the next letter; Then k = c + 1 is the letter after b |  |  |  |
| char | L2 | one_step_execution |  | level_way | b; because c++ moves to the next letter |  | L0 everyday_reading |  |
| char_arithmetic | L0 | misconception | CharNotNumeric | level_mis_links | Then k = c + 1 is the letter after b; so it prints c | wrong rule: char is not a numeric type. Right rule: A char is encoded as a 16-bit integer, so arithmetic such as 'b' + 'c' or 'a' + 4 works on the character codes. |  |  |
| increment_operators | L2 | one_step_execution |  | level_way | b; because c++ moves to the next letter |  | L2 output_prediction |  |
| println | L2 | output_prediction |  | level_way | b; so it prints c |  | L2 line_by_line_trace |  |
| statement | L2 | line_by_line_trace |  | level_way | because c++ moves to the next letter; Then k = c + 1 is the letter after b |  | L2 one_step_execution, L2 output_prediction |  |

Shown ways above L2 that do not count for the level:
| concept | edge | level | way | confidence | reason | quote |
|---|---|---|---|---|---|---|
| expression | lvl:expression@L3#0 | L3 | relation_to_neighbour | 0.55 | confidence 0.55 is not above 0.60 | Then k = c + 1 is the letter after b; so it prints c |
| increment_operators | lvl:increment_operators@L3#2 | L3 | relation_to_neighbour | 0.55 | confidence 0.55 is not above 0.60 | because c++ moves to the next letter; Then k = c + 1 is the letter after b |

Ways above L2 the model answered "wrong" (the kind of thing is done, but what is said contradicts Java; not shown):
| concept | edge | level | way | confidence | clauses | quote |
|---|---|---|---|---|---|---|
| char_arithmetic | lvl:char_arithmetic@L3#0 | L3 | relation_to_neighbour | 0.8 | [3, 4] | Then k = c + 1 is the letter after b; so it prints c |
| char | lvl:char@L3#3 | L3 | relation_to_neighbour | 0.8 | [3, 4] | Then k = c + 1 is the letter after b; so it prints c |

### Overall level: L0

### The L4 check (after the overall level; this project's own step)

Base level (the rule of overall_level.py: a held mistake -> L0, otherwise the largest share): **L0**

The L4 check was not run: the overall level is not L3. No model question was asked.

**Final overall level: L0** (decided by: held mistake)

Clause coverage (final):
| clause | covered by |
|---|---|
| b | mis:assignment->VariableKeepsOldValue |
| because c++ moves to the next letter | mis:assignment->VariableKeepsOldValue |
| Then k = c + 1 is the letter after b | mis:assignment->VariableKeepsOldValue |
| so it prints c | lvl:expression@L3#0 |

Figure 8 (final picture): C:\Users\magnu\OneDrive\Desktop\ES_VIterbi_Personalized_Learning\results\viewer\MY30_figure08.png

## 5. Every labelled edge (the evidence list, kept or not)
| depth | source | edge | kind | label | prune_score | confidence | score | clauses | quote |
|---|---|---|---|---|---|---|---|---|---|
| 1 | assignment | mis:assignment->VariableKeepsOldValue | misconception | correct | 0.45 | 0.85 | 0.3825 | [1, 2, 3] | b; because c++ moves to the next letter; Then k = c + 1 is the letter after b |
| 1 | assignment | mis:assignment->AssignmentOppositeDirection | misconception | correct | 0.25 | 0.6 | 0.15 | [3] | Then k = c + 1 is the letter after b |
| 1 | assignment | lvl:assignment@L2#0 | level | shown | 0.4 | 0.6 | 0.24 | [2, 3] | because c++ moves to the next letter; Then k = c + 1 is the letter after b |
| 1 | expression | lvl:expression@L3#0 | level | shown | 0.25 | 0.55 | 0.1375 | [3, 4] | Then k = c + 1 is the letter after b; so it prints c |
| 2 | assignment | pre:assignment->increment_operators | prerequisite | confirmed | 1.0 | 0.7 | 0.7 | [1, 2] | b; because c++ moves to the next letter |
| 2 | expression | pre:arithmetic_operators->expression | prerequisite | confirmed | 1.0 | 0.6 | 0.6 | [3, 4] | Then k = c + 1 is the letter after b; so it prints c |
| 2 | println | lvl:println@L2#1 | level | shown | 0.45 | 0.7 | 0.315 | [1, 4] | b; so it prints c |
| 2 | println | lvl:println@L2#0 | level | shown | 0.25 | 0.65 | 0.1625 | [1, 4] | b; so it prints c |
| 2 | char_arithmetic | mis:char_arithmetic->CharNotNumeric | misconception | held | 1.0 | 0.6 | 0.6 | [3, 4] | Then k = c + 1 is the letter after b; so it prints c |
| 2 | char_arithmetic | lvl:char_arithmetic@L2#2 | level | shown | 0.3 | 0.8 | 0.24 | [1, 2] | b; because c++ moves to the next letter |
| 2 | increment_operators | mis:increment_operators->IncrementByTwo | misconception | correct | 0.8 | 0.9 | 0.72 | [1, 2] | b; because c++ moves to the next letter |
| 2 | increment_operators | lvl:increment_operators@L2#2 | level | shown | 0.5 | 0.7 | 0.35 | [1, 2] | b; because c++ moves to the next letter |
| 2 | increment_operators | lvl:increment_operators@L2#1 | level | shown | 0.3 | 0.7 | 0.21 | [1, 2] | b; because c++ moves to the next letter |
| 2 | increment_operators | lvl:increment_operators@L3#2 | level | shown | 0.2 | 0.55 | 0.11 | [2, 3] | because c++ moves to the next letter; Then k = c + 1 is the letter after b |
| 3 | char_arithmetic | pre:char->char_arithmetic | prerequisite | broken | 1.0 | 0.9 | 0.9 | [3, 4] | Then k = c + 1 is the letter after b; so it prints c |
| 3 | println | pre:statement->println | prerequisite | confirmed | 1.0 | 0.7 | 0.7 | [1, 4] | b; so it prints c |
| 4 | char | lvl:char@L0#0 | level | shown | 0.5 | 0.85 | 0.425 | [3, 4] | Then k = c + 1 is the letter after b; so it prints c |
| 4 | char | lvl:char@L2#2 | level | shown | 0.3 | 0.75 | 0.225 | [1, 2] | b; because c++ moves to the next letter |
| 4 | statement | mis:statement->StatementsRunInAnyOrder | misconception | correct | 0.45 | 0.7 | 0.315 | [2, 3] | because c++ moves to the next letter; Then k = c + 1 is the letter after b |
| 4 | statement | lvl:statement@L2#0 | level | shown | 0.45 | 0.8 | 0.36 | [2, 3] | because c++ moves to the next letter; Then k = c + 1 is the letter after b |
| 4 | statement | lvl:statement@L2#2 | level | shown | 0.35 | 0.7 | 0.245 | [1, 2, 3] | b; because c++ moves to the next letter; Then k = c + 1 is the letter after b |
| 4 | statement | lvl:statement@L2#1 | level | shown | 0.2 | 0.7 | 0.14 | [1, 2] | b; because c++ moves to the next letter |

## 6. The paths (what the keep step kept, depth by depth)
| depth | source | edge | kind | label | score | clauses |
|---|---|---|---|---|---|---|
| 1 | assignment | mis:assignment->VariableKeepsOldValue | misconception | correct | 0.3825 | [1, 2, 3] |
| 1 | assignment | lvl:assignment@L2#0 | level | shown | 0.24 | [2, 3] |
| 1 | assignment | mis:assignment->AssignmentOppositeDirection | misconception | correct | 0.15 | [3] |
| 2 | char_arithmetic | mis:char_arithmetic->CharNotNumeric | misconception | held | 0.6 | [3, 4] |
| 2 | increment_operators | mis:increment_operators->IncrementByTwo | misconception | correct | 0.72 | [1, 2] |
| 2 | assignment | pre:assignment->increment_operators | prerequisite | confirmed | 0.7 | [1, 2] |
| 3 | char_arithmetic | pre:char->char_arithmetic | prerequisite | broken | 0.9 | [3, 4] |
| 3 | println | pre:statement->println | prerequisite | confirmed | 0.7 | [1, 4] |
| 4 | char | lvl:char@L0#0 | level | shown | 0.425 | [3, 4] |
| 4 | statement | lvl:statement@L2#0 | level | shown | 0.36 | [2, 3] |
| 4 | statement | mis:statement->StatementsRunInAnyOrder | misconception | correct | 0.315 | [2, 3] |

## 7. Raw traversal log
```
clauses: b | because c++ moves to the next letter | Then k = c + 1 is the letter after b | so it prints c
start: generic concepts whose tagging text occurs in the answer: assignment, expression
start: BM25 of the answer against each tagged concept: assignment 10.66 (hits 1), expression 8.88 (hits 2), arithmetic_operators 8.73 (hits 1), char_arithmetic 6.95 (hits 2), println 6.45 (hits 1), increment_operators 5.66 (hits 1)
start: chosen assignment, expression, arithmetic_operators
start concepts (3): assignment, expression, arithmetic_operators
--- depth 1: current concepts ['assignment', 'expression', 'arithmetic_operators']
  assignment (misconceptions): 15 candidates -> kept mis:assignment->VariableKeepsOldValue (0.45), mis:assignment->AssignmentIsEquation (0.30), mis:assignment->AssignmentOppositeDirection (0.25)
    mis:assignment->VariableKeepsOldValue -> correct (0.38) "b; because c++ moves to the next letter; Then k = c + 1 is the letter after b"
    mis:assignment->AssignmentIsEquation -> not applied (0.00) ""
    mis:assignment->AssignmentOppositeDirection -> correct (0.15) "Then k = c + 1 is the letter after b"
  assignment (level ways): 24 candidates -> kept lvl:assignment@L2#0 (0.40), lvl:assignment@L3#6 (0.35), lvl:assignment@L4#6 (0.25)
    lvl:assignment@L2#0 -> shown (0.24) "because c++ moves to the next letter; Then k = c + 1 is the letter after b"
    lvl:assignment@L3#6 -> not applied (0.00) ""
    lvl:assignment@L4#6 -> not applied (0.00) ""
  expression (misconceptions): 8 candidates -> kept mis:expression->TargetTyping (0.50), mis:expression->VariablesHoldExpressions (0.25), mis:expression->AssignmentIsEquation (0.25)
    mis:expression->TargetTyping -> not applied (0.00) ""
    mis:expression->VariablesHoldExpressions -> not applied (0.00) ""
    mis:expression->AssignmentIsEquation -> not applied (0.00) ""
  expression (level ways): 19 candidates -> kept lvl:expression@L2#1 (0.45), lvl:expression@L1#1 (0.30), lvl:expression@L3#0 (0.25)
    lvl:expression@L2#1 -> not applied (0.00) ""
    lvl:expression@L1#1 -> not applied (0.00) ""
    lvl:expression@L3#0 -> shown (0.14) "Then k = c + 1 is the letter after b; so it prints c"
  arithmetic_operators (misconceptions): 3 candidates -> kept mis:arithmetic_operators->ArithmeticOnNumericStrings (0.80), mis:arithmetic_operators->RemainderIsSubtraction (0.10), mis:arithmetic_operators->CaretIsPower (0.10)
    mis:arithmetic_operators->ArithmeticOnNumericStrings -> not applied (0.00) ""
    mis:arithmetic_operators->RemainderIsSubtraction -> not applied (0.00) ""
    mis:arithmetic_operators->CaretIsPower -> not applied (0.00) ""
  arithmetic_operators (level ways): 18 candidates -> kept lvl:arithmetic_operators@L1#1 (0.45), lvl:arithmetic_operators@L2#0 (0.35), lvl:arithmetic_operators@L0#0 (0.20)
    lvl:arithmetic_operators@L1#1 -> not applied (0.00) ""
    lvl:arithmetic_operators@L2#0 -> not applied (0.00) ""
    lvl:arithmetic_operators@L0#0 -> not applied (0.00) ""
  kept: mis:assignment->VariableKeepsOldValue [correct, tier 2, 0.38], lvl:assignment@L2#0 [shown, tier 2, 0.24], mis:assignment->AssignmentOppositeDirection [correct, tier 2, 0.15]
  clause coverage: c1 <- mis:assignment->VariableKeepsOldValue; c2 <- mis:assignment->VariableKeepsOldValue; c3 <- mis:assignment->VariableKeepsOldValue; c4 uncovered
  uncovered clauses bring in: println (2.22), char_arithmetic (1.62), increment_operators (0.18)
  not yet read: own edges of char_arithmetic, own edges of increment_operators, own edges of println, pre:arithmetic_operators->expression, pre:assignment->increment_operators
--- depth 2: current concepts ['assignment', 'expression', 'arithmetic_operators', 'println', 'char_arithmetic', 'increment_operators']
  assignment (concept edges): 1 candidates -> kept pre:assignment->increment_operators (1.00)
    pre:assignment->increment_operators -> confirmed (0.70) "b; because c++ moves to the next letter"
  expression (concept edges): 1 candidates -> kept pre:arithmetic_operators->expression (1.00)
    pre:arithmetic_operators->expression -> confirmed (0.60) "Then k = c + 1 is the letter after b; so it prints c"
  println (misconceptions): 6 candidates -> kept mis:println->PrintEqualsPrintln (0.50), mis:println->PrintNewLineFirst (0.30), mis:println->PrintedTextIsExecuted (0.20)
    mis:println->PrintEqualsPrintln -> not applied (0.00) ""
    mis:println->PrintNewLineFirst -> not applied (0.00) ""
    mis:println->PrintedTextIsExecuted -> not applied (0.00) ""
  println (level ways): 17 candidates -> kept lvl:println@L2#1 (0.45), lvl:println@L3#0 (0.30), lvl:println@L2#0 (0.25)
    lvl:println@L2#1 -> shown (0.32) "b; so it prints c"
    lvl:println@L3#0 -> not applied (0.00) ""
    lvl:println@L2#0 -> shown (0.16) "b; so it prints c"
  char_arithmetic (misconceptions): 1 candidates -> kept mis:char_arithmetic->CharNotNumeric (1.00)
    mis:char_arithmetic->CharNotNumeric -> held (0.60) "Then k = c + 1 is the letter after b; so it prints c"
  char_arithmetic (level ways): 14 candidates -> kept lvl:char_arithmetic@L0#2 (0.50), lvl:char_arithmetic@L2#2 (0.30), lvl:char_arithmetic@L3#0 (0.20)
    lvl:char_arithmetic@L0#2 -> not applied (0.00) ""
    lvl:char_arithmetic@L2#2 -> shown (0.24) "b; because c++ moves to the next letter"
    lvl:char_arithmetic@L3#0: wrong (0.80) -> not applied
    lvl:char_arithmetic@L3#0 -> not applied (0.00) ""
  increment_operators (misconceptions): 5 candidates -> kept mis:increment_operators->IncrementByTwo (0.80), mis:increment_operators->PrePostIncrementSameValue (0.12), mis:increment_operators->PostIncrementAssignsLater (0.08)
    mis:increment_operators->IncrementByTwo -> correct (0.72) "b; because c++ moves to the next letter"
    mis:increment_operators->PrePostIncrementSameValue -> not applied (0.00) ""
    mis:increment_operators->PostIncrementAssignsLater -> not applied (0.00) ""
  increment_operators (level ways): 16 candidates -> kept lvl:increment_operators@L2#2 (0.50), lvl:increment_operators@L2#1 (0.30), lvl:increment_operators@L3#2 (0.20)
    lvl:increment_operators@L2#2 -> shown (0.35) "b; because c++ moves to the next letter"
    lvl:increment_operators@L2#1 -> shown (0.21) "b; because c++ moves to the next letter"
    lvl:increment_operators@L3#2 -> shown (0.11) "because c++ moves to the next letter; Then k = c + 1 is the letter after b"
  kept: mis:char_arithmetic->CharNotNumeric [held, tier 0, 0.60], mis:increment_operators->IncrementByTwo [correct, tier 2, 0.72], pre:assignment->increment_operators [confirmed, tier 2, 0.70]
  clause coverage: c1 <- mis:assignment->VariableKeepsOldValue; c2 <- mis:assignment->VariableKeepsOldValue; c3 <- mis:assignment->VariableKeepsOldValue; c4 <- pre:arithmetic_operators->expression
  not yet read: pre:char->char_arithmetic, pre:statement->println
--- depth 3: current concepts ['char_arithmetic', 'increment_operators', 'assignment', 'println']
  char_arithmetic (concept edges): 1 candidates -> kept pre:char->char_arithmetic (1.00)
    pre:char->char_arithmetic -> broken (0.90) "Then k = c + 1 is the letter after b; so it prints c"
  println (concept edges): 1 candidates -> kept pre:statement->println (1.00)
    pre:statement->println -> confirmed (0.70) "b; so it prints c"
  kept: pre:char->char_arithmetic [broken, tier 0, 0.90], pre:statement->println [confirmed, tier 2, 0.70]
  reached across pre:char->char_arithmetic, entered next: char
  reached across pre:statement->println, entered next: statement
  clause coverage: c1 <- mis:assignment->VariableKeepsOldValue; c2 <- mis:assignment->VariableKeepsOldValue; c3 <- mis:assignment->VariableKeepsOldValue; c4 <- pre:arithmetic_operators->expression
  not yet read: own edges of char, own edges of statement
--- depth 4: current concepts ['char', 'statement'] (closing round: own edges only)
  char (misconceptions): 1 candidates -> kept mis:char->CharNotNumeric (1.00)
    mis:char->CharNotNumeric -> not applied (0.00) ""
  char (level ways): 19 candidates -> kept lvl:char@L0#0 (0.50), lvl:char@L2#2 (0.30), lvl:char@L3#3 (0.20)
    lvl:char@L0#0 -> shown (0.42) "Then k = c + 1 is the letter after b; so it prints c"
    lvl:char@L2#2 -> shown (0.22) "b; because c++ moves to the next letter"
    lvl:char@L3#3: wrong (0.80) -> not applied
    lvl:char@L3#3 -> not applied (0.00) ""
  statement (misconceptions): 5 candidates -> kept mis:statement->StatementsRunInAnyOrder (0.45), mis:statement->ProgramLooksAhead (0.35), mis:statement->ComputerFillsInIntent (0.20)
    mis:statement->StatementsRunInAnyOrder -> correct (0.32) "because c++ moves to the next letter; Then k = c + 1 is the letter after b"
    mis:statement->ProgramLooksAhead -> not applied (0.00) ""
    mis:statement->ComputerFillsInIntent -> not applied (0.00) ""
  statement (level ways): 19 candidates -> kept lvl:statement@L2#0 (0.45), lvl:statement@L2#2 (0.35), lvl:statement@L2#1 (0.20)
    lvl:statement@L2#0 -> shown (0.36) "because c++ moves to the next letter; Then k = c + 1 is the letter after b"
    lvl:statement@L2#2 -> shown (0.24) "b; because c++ moves to the next letter; Then k = c + 1 is the letter after b"
    lvl:statement@L2#1 -> shown (0.14) "b; because c++ moves to the next letter"
  kept: lvl:char@L0#0 [shown, tier 2, 0.42], lvl:statement@L2#0 [shown, tier 2, 0.36], mis:statement->StatementsRunInAnyOrder [correct, tier 2, 0.32]
  clause coverage: c1 <- mis:assignment->VariableKeepsOldValue; c2 <- mis:assignment->VariableKeepsOldValue; c3 <- mis:assignment->VariableKeepsOldValue; c4 <- pre:arithmetic_operators->expression
  root-cause walk: held on ['char_arithmetic'], broken at [] (consequences: pre:char->char_arithmetic), prerequisites {'expression': ['arithmetic_operators'], 'increment_operators': ['assignment'], 'char_arithmetic': ['char'], 'println': ['statement']}
  level way lvl:expression@L3#0 not counted: confidence 0.55 is not above 0.60
  level way lvl:increment_operators@L3#2 not counted: confidence 0.55 is not above 0.60
  level assignment: L2 via line_by_line_trace "because c++ moves to the next letter; Then k = c + 1 is the letter after b"
  level char: L2 via one_step_execution "b; because c++ moves to the next letter"
  level char_arithmetic: L0 via misconception "Then k = c + 1 is the letter after b; so it prints c"
  level increment_operators: L2 via one_step_execution "b; because c++ moves to the next letter"
  level println: L2 via output_prediction "b; so it prints c"
  level statement: L2 via line_by_line_trace "because c++ moves to the next letter; Then k = c + 1 is the letter after b"
```

## 8. Full diagnosis JSON
```json
{
 "scenario": "MY30",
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
  "b",
  "because c++ moves to the next letter",
  "Then k = c + 1 is the letter after b",
  "so it prints c"
 ],
 "start_concepts": [
  "assignment",
  "expression",
  "arithmetic_operators"
 ],
 "held_misconceptions": [
  {
   "concept": "char_arithmetic",
   "misconception": "CharNotNumeric",
   "kind": "misconception",
   "quote": "Then k = c + 1 is the letter after b; so it prints c",
   "score": 0.6
  }
 ],
 "error_evidence": [],
 "shadowed": [],
 "broken_edges": [
  {
   "edge": "pre:char->char_arithmetic",
   "quote": "Then k = c + 1 is the letter after b; so it prints c",
   "score": 0.9,
   "consequence_of": "mis:char_arithmetic->CharNotNumeric"
  }
 ],
 "root_cause": {
  "concept": "char_arithmetic",
  "misconception": "CharNotNumeric"
 },
 "levels": {
  "assignment": {
   "level": "L2",
   "way": "line_by_line_trace",
   "quote": "because c++ moves to the next letter; Then k = c + 1 is the letter after b",
   "edge": "lvl:assignment@L2#0",
   "source": "level_way",
   "also_shown": []
  },
  "char": {
   "level": "L2",
   "way": "one_step_execution",
   "quote": "b; because c++ moves to the next letter",
   "edge": "lvl:char@L2#2",
   "source": "level_way",
   "also_shown": [
    "L0 everyday_reading"
   ]
  },
  "char_arithmetic": {
   "level": "L0",
   "way": "misconception",
   "misconception": "CharNotNumeric",
   "quote": "Then k = c + 1 is the letter after b; so it prints c",
   "edge": "mis:char_arithmetic->CharNotNumeric",
   "rule": "wrong rule: char is not a numeric type. Right rule: A char is encoded as a 16-bit integer, so arithmetic such as 'b' + 'c' or 'a' + 4 works on the character codes.",
   "source": "level_mis_links"
  },
  "increment_operators": {
   "level": "L2",
   "way": "one_step_execution",
   "quote": "b; because c++ moves to the next letter",
   "edge": "lvl:increment_operators@L2#2",
   "source": "level_way",
   "also_shown": [
    "L2 output_prediction"
   ]
  },
  "println": {
   "level": "L2",
   "way": "output_prediction",
   "quote": "b; so it prints c",
   "edge": "lvl:println@L2#1",
   "source": "level_way",
   "also_shown": [
    "L2 line_by_line_trace"
   ]
  },
  "statement": {
   "level": "L2",
   "way": "line_by_line_trace",
   "quote": "because c++ moves to the next letter; Then k = c + 1 is the letter after b",
   "edge": "lvl:statement@L2#0",
   "source": "level_way",
   "also_shown": [
    "L2 one_step_execution",
    "L2 output_prediction"
   ]
  }
 },
 "overall_level": "L0",
 "paths": [
  {
   "depth": 1,
   "source": "assignment",
   "edge": "mis:assignment->VariableKeepsOldValue",
   "target": "VariableKeepsOldValue",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    1,
    2,
    3
   ],
   "quote": "b; because c++ moves to the next letter; Then k = c + 1 is the letter after b",
   "confidence": 0.85,
   "prune_score": 0.45,
   "score": 0.3825,
   "logic": "A variable keeps its first value after a new assignment (the static model).",
   "twin_logic": "Each assignment or read replaces the variable's current value.",
   "role": "context"
  },
  {
   "depth": 1,
   "source": "assignment",
   "edge": "lvl:assignment@L2#0",
   "target": "assignment@L2",
   "kind": "level",
   "label": "shown",
   "clauses": [
    2,
    3
   ],
   "quote": "because c++ moves to the next letter; Then k = c + 1 is the letter after b",
   "confidence": 0.6,
   "prune_score": 0.4,
   "score": 0.24,
   "logic": "First the right-hand side is fully evaluated using the variables' current values (left to right). Then that value is stored in the left-hand variable, replacing its old value, and execution moves to the next statement.",
   "twin_logic": null,
   "level": "L2",
   "way": "line_by_line_trace"
  },
  {
   "depth": 1,
   "source": "assignment",
   "edge": "mis:assignment->AssignmentOppositeDirection",
   "target": "AssignmentOppositeDirection",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    3
   ],
   "quote": "Then k = c + 1 is the letter after b",
   "confidence": 0.6,
   "prune_score": 0.25,
   "score": 0.15,
   "logic": "a = b copies the value of a into b.",
   "twin_logic": "Assignment stores the value of the right side into the variable on the left.",
   "role": "primary"
  },
  {
   "depth": 2,
   "source": "char_arithmetic",
   "edge": "mis:char_arithmetic->CharNotNumeric",
   "target": "CharNotNumeric",
   "kind": "misconception",
   "label": "held",
   "clauses": [
    3,
    4
   ],
   "quote": "Then k = c + 1 is the letter after b; so it prints c",
   "confidence": 0.6,
   "prune_score": 1.0,
   "score": 0.6,
   "logic": "char is not a numeric type",
   "twin_logic": "A char is encoded as a 16-bit integer, so arithmetic such as 'b' + 'c' or 'a' + 4 works on the character codes.",
   "role": "context"
  },
  {
   "depth": 2,
   "source": "increment_operators",
   "edge": "mis:increment_operators->IncrementByTwo",
   "target": "IncrementByTwo",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    1,
    2
   ],
   "quote": "b; because c++ moves to the next letter",
   "confidence": 0.9,
   "prune_score": 0.8,
   "score": 0.72,
   "logic": "i++ increases i by 2.",
   "twin_logic": "i++ (and ++i) increases i by exactly 1.",
   "role": "primary"
  },
  {
   "depth": 2,
   "source": "assignment",
   "edge": "pre:assignment->increment_operators",
   "target": "increment_operators",
   "kind": "prerequisite",
   "label": "confirmed",
   "clauses": [
    1,
    2
   ],
   "quote": "b; because c++ moves to the next letter",
   "confidence": 0.7,
   "prune_score": 1.0,
   "score": 0.7,
   "logic": "i++ is shorthand for the assignment i = i + 1.",
   "twin_logic": null
  },
  {
   "depth": 3,
   "source": "char_arithmetic",
   "edge": "pre:char->char_arithmetic",
   "target": "char",
   "kind": "prerequisite",
   "label": "broken",
   "clauses": [
    3,
    4
   ],
   "quote": "Then k = c + 1 is the letter after b; so it prints c",
   "confidence": 0.9,
   "prune_score": 1.0,
   "score": 0.9,
   "logic": "Char arithmetic uses the numeric code stored for each char.",
   "twin_logic": null,
   "consequence_of": "mis:char_arithmetic->CharNotNumeric"
  },
  {
   "depth": 3,
   "source": "println",
   "edge": "pre:statement->println",
   "target": "statement",
   "kind": "prerequisite",
   "label": "confirmed",
   "clauses": [
    1,
    4
   ],
   "quote": "b; so it prints c",
   "confidence": 0.7,
   "prune_score": 1.0,
   "score": 0.7,
   "logic": "System.out.println(s); is itself a statement, so its line of output appears at its own place in the sequence.",
   "twin_logic": null
  },
  {
   "depth": 4,
   "source": "char",
   "edge": "lvl:char@L0#0",
   "target": "char@L0",
   "kind": "level",
   "label": "shown",
   "clauses": [
    3,
    4
   ],
   "quote": "Then k = c + 1 is the letter after b; so it prints c",
   "confidence": 0.85,
   "prune_score": 0.5,
   "score": 0.425,
   "logic": "In everyday life '7' and 7 are the same thing, and a character is a letter, not a number. A Java char is a 16-bit numeric code: '7' has code 55, and 'a' + 1 is the int 98.",
   "twin_logic": null,
   "level": "L0",
   "way": "everyday_reading"
  },
  {
   "depth": 4,
   "source": "statement",
   "edge": "lvl:statement@L2#0",
   "target": "statement@L2",
   "kind": "level",
   "label": "shown",
   "clauses": [
    2,
    3
   ],
   "quote": "because c++ moves to the next letter; Then k = c + 1 is the letter after b",
   "confidence": 0.8,
   "prune_score": 0.45,
   "score": 0.36,
   "logic": "Statements run one at a time, from first to last; each completes (normally or abruptly) before the next starts.",
   "twin_logic": null,
   "level": "L2",
   "way": "line_by_line_trace"
  },
  {
   "depth": 4,
   "source": "statement",
   "edge": "mis:statement->StatementsRunInAnyOrder",
   "target": "StatementsRunInAnyOrder",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    2,
    3
   ],
   "quote": "because c++ moves to the next letter; Then k = c + 1 is the letter after b",
   "confidence": 0.7,
   "prune_score": 0.45,
   "score": 0.315,
   "logic": "Statements in a program can run in any order.",
   "twin_logic": "Without control statements, statements run once each, top to bottom.",
   "role": "context"
  }
 ],
 "evidence": [
  {
   "depth": 1,
   "source": "assignment",
   "edge": "mis:assignment->VariableKeepsOldValue",
   "target": "VariableKeepsOldValue",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    1,
    2,
    3
   ],
   "quote": "b; because c++ moves to the next letter; Then k = c + 1 is the letter after b",
   "confidence": 0.85,
   "prune_score": 0.45,
   "score": 0.3825,
   "logic": "A variable keeps its first value after a new assignment (the static model).",
   "twin_logic": "Each assignment or read replaces the variable's current value.",
   "role": "context"
  },
  {
   "depth": 1,
   "source": "assignment",
   "edge": "mis:assignment->AssignmentOppositeDirection",
   "target": "AssignmentOppositeDirection",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    3
   ],
   "quote": "Then k = c + 1 is the letter after b",
   "confidence": 0.6,
   "prune_score": 0.25,
   "score": 0.15,
   "logic": "a = b copies the value of a into b.",
   "twin_logic": "Assignment stores the value of the right side into the variable on the left.",
   "role": "primary"
  },
  {
   "depth": 1,
   "source": "assignment",
   "edge": "lvl:assignment@L2#0",
   "target": "assignment@L2",
   "kind": "level",
   "label": "shown",
   "clauses": [
    2,
    3
   ],
   "quote": "because c++ moves to the next letter; Then k = c + 1 is the letter after b",
   "confidence": 0.6,
   "prune_score": 0.4,
   "score": 0.24,
   "logic": "First the right-hand side is fully evaluated using the variables' current values (left to right). Then that value is stored in the left-hand variable, replacing its old value, and execution moves to the next statement.",
   "twin_logic": null,
   "level": "L2",
   "way": "line_by_line_trace"
  },
  {
   "depth": 1,
   "source": "expression",
   "edge": "lvl:expression@L3#0",
   "target": "expression@L3",
   "kind": "level",
   "label": "shown",
   "clauses": [
    3,
    4
   ],
   "quote": "Then k = c + 1 is the letter after b; so it prints c",
   "confidence": 0.55,
   "prune_score": 0.25,
   "score": 0.1375,
   "logic": "A variable name inside an expression contributes the variable's value at the moment of evaluation.",
   "twin_logic": null,
   "level": "L3",
   "way": "relation_to_neighbour"
  },
  {
   "depth": 2,
   "source": "assignment",
   "edge": "pre:assignment->increment_operators",
   "target": "increment_operators",
   "kind": "prerequisite",
   "label": "confirmed",
   "clauses": [
    1,
    2
   ],
   "quote": "b; because c++ moves to the next letter",
   "confidence": 0.7,
   "prune_score": 1.0,
   "score": 0.7,
   "logic": "i++ is shorthand for the assignment i = i + 1.",
   "twin_logic": null
  },
  {
   "depth": 2,
   "source": "expression",
   "edge": "pre:arithmetic_operators->expression",
   "target": "arithmetic_operators",
   "kind": "prerequisite",
   "label": "confirmed",
   "clauses": [
    3,
    4
   ],
   "quote": "Then k = c + 1 is the letter after b; so it prints c",
   "confidence": 0.6,
   "prune_score": 1.0,
   "score": 0.6,
   "logic": "An operator combines operand values a and b into a new value, so operators build larger expressions from smaller ones.",
   "twin_logic": null
  },
  {
   "depth": 2,
   "source": "println",
   "edge": "lvl:println@L2#1",
   "target": "println@L2",
   "kind": "level",
   "label": "shown",
   "clauses": [
    1,
    4
   ],
   "quote": "b; so it prints c",
   "confidence": 0.7,
   "prune_score": 0.45,
   "score": 0.315,
   "logic": "Output is the value's characters followed by a line break: println(\"Hello, \"); println(\"World!\"); prints two lines.",
   "twin_logic": null,
   "level": "L2",
   "way": "output_prediction"
  },
  {
   "depth": 2,
   "source": "println",
   "edge": "lvl:println@L2#0",
   "target": "println@L2",
   "kind": "level",
   "label": "shown",
   "clauses": [
    1,
    4
   ],
   "quote": "b; so it prints c",
   "confidence": 0.65,
   "prune_score": 0.25,
   "score": 0.1625,
   "logic": "Evaluate the argument, print its characters at the current position, then write the line separator so the cursor moves to the beginning of the next line.",
   "twin_logic": null,
   "level": "L2",
   "way": "line_by_line_trace"
  },
  {
   "depth": 2,
   "source": "char_arithmetic",
   "edge": "mis:char_arithmetic->CharNotNumeric",
   "target": "CharNotNumeric",
   "kind": "misconception",
   "label": "held",
   "clauses": [
    3,
    4
   ],
   "quote": "Then k = c + 1 is the letter after b; so it prints c",
   "confidence": 0.6,
   "prune_score": 1.0,
   "score": 0.6,
   "logic": "char is not a numeric type",
   "twin_logic": "A char is encoded as a 16-bit integer, so arithmetic such as 'b' + 'c' or 'a' + 4 works on the character codes.",
   "role": "context"
  },
  {
   "depth": 2,
   "source": "char_arithmetic",
   "edge": "lvl:char_arithmetic@L2#2",
   "target": "char_arithmetic@L2",
   "kind": "level",
   "label": "shown",
   "clauses": [
    1,
    2
   ],
   "quote": "b; because c++ moves to the next letter",
   "confidence": 0.8,
   "prune_score": 0.3,
   "score": 0.24,
   "logic": "For char c = 'A', c++ sets c to 'B'. c = c + 1; is rejected, because the right side is an int.",
   "twin_logic": null,
   "level": "L2",
   "way": "one_step_execution"
  },
  {
   "depth": 2,
   "source": "increment_operators",
   "edge": "mis:increment_operators->IncrementByTwo",
   "target": "IncrementByTwo",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    1,
    2
   ],
   "quote": "b; because c++ moves to the next letter",
   "confidence": 0.9,
   "prune_score": 0.8,
   "score": 0.72,
   "logic": "i++ increases i by 2.",
   "twin_logic": "i++ (and ++i) increases i by exactly 1.",
   "role": "primary"
  },
  {
   "depth": 2,
   "source": "increment_operators",
   "edge": "lvl:increment_operators@L2#2",
   "target": "increment_operators@L2",
   "kind": "level",
   "label": "shown",
   "clauses": [
    1,
    2
   ],
   "quote": "b; because c++ moves to the next letter",
   "confidence": 0.7,
   "prune_score": 0.5,
   "score": 0.35,
   "logic": "One execution changes exactly one variable (i) by exactly 1 and returns its old (i++) or new (++i) value.",
   "twin_logic": null,
   "level": "L2",
   "way": "one_step_execution"
  },
  {
   "depth": 2,
   "source": "increment_operators",
   "edge": "lvl:increment_operators@L2#1",
   "target": "increment_operators@L2",
   "kind": "level",
   "label": "shown",
   "clauses": [
    1,
    2
   ],
   "quote": "b; because c++ moves to the next letter",
   "confidence": 0.7,
   "prune_score": 0.3,
   "score": 0.21,
   "logic": "With i = 5: x = i++ gives x = 5, i = 6; x = ++i gives x = 6, i = 6; i = i++ leaves i = 5.",
   "twin_logic": null,
   "level": "L2",
   "way": "output_prediction"
  },
  {
   "depth": 2,
   "source": "increment_operators",
   "edge": "lvl:increment_operators@L3#2",
   "target": "increment_operators@L3",
   "kind": "level",
   "label": "shown",
   "clauses": [
    2,
    3
   ],
   "quote": "because c++ moves to the next letter; Then k = c + 1 is the letter after b",
   "confidence": 0.55,
   "prune_score": 0.2,
   "score": 0.11,
   "logic": "i++ is shorthand for the assignment i = i + 1 (and i += k for i = i + k), so it changes the variable's stored value.",
   "twin_logic": null,
   "level": "L3",
   "way": "relation_to_neighbour"
  },
  {
   "depth": 3,
   "source": "char_arithmetic",
   "edge": "pre:char->char_arithmetic",
   "target": "char",
   "kind": "prerequisite",
   "label": "broken",
   "clauses": [
    3,
    4
   ],
   "quote": "Then k = c + 1 is the letter after b; so it prints c",
   "confidence": 0.9,
   "prune_score": 1.0,
   "score": 0.9,
   "logic": "Char arithmetic uses the numeric code stored for each char.",
   "twin_logic": null,
   "consequence_of": "mis:char_arithmetic->CharNotNumeric"
  },
  {
   "depth": 3,
   "source": "println",
   "edge": "pre:statement->println",
   "target": "statement",
   "kind": "prerequisite",
   "label": "confirmed",
   "clauses": [
    1,
    4
   ],
   "quote": "b; so it prints c",
   "confidence": 0.7,
   "prune_score": 1.0,
   "score": 0.7,
   "logic": "System.out.println(s); is itself a statement, so its line of output appears at its own place in the sequence.",
   "twin_logic": null
  },
  {
   "depth": 4,
   "source": "char",
   "edge": "lvl:char@L0#0",
   "target": "char@L0",
   "kind": "level",
   "label": "shown",
   "clauses": [
    3,
    4
   ],
   "quote": "Then k = c + 1 is the letter after b; so it prints c",
   "confidence": 0.85,
   "prune_score": 0.5,
   "score": 0.425,
   "logic": "In everyday life '7' and 7 are the same thing, and a character is a letter, not a number. A Java char is a 16-bit numeric code: '7' has code 55, and 'a' + 1 is the int 98.",
   "twin_logic": null,
   "level": "L0",
   "way": "everyday_reading"
  },
  {
   "depth": 4,
   "source": "char",
   "edge": "lvl:char@L2#2",
   "target": "char@L2",
   "kind": "level",
   "label": "shown",
   "clauses": [
    1,
    2
   ],
   "quote": "b; because c++ moves to the next letter",
   "confidence": 0.75,
   "prune_score": 0.3,
   "score": 0.225,
   "logic": "c++ on char c = 'A' makes c 'B', because increment works on chars directly. c = c + 1; does not compile, because the right side is an int.",
   "twin_logic": null,
   "level": "L2",
   "way": "one_step_execution"
  },
  {
   "depth": 4,
   "source": "statement",
   "edge": "mis:statement->StatementsRunInAnyOrder",
   "target": "StatementsRunInAnyOrder",
   "kind": "misconception",
   "label": "correct",
   "clauses": [
    2,
    3
   ],
   "quote": "because c++ moves to the next letter; Then k = c + 1 is the letter after b",
   "confidence": 0.7,
   "prune_score": 0.45,
   "score": 0.315,
   "logic": "Statements in a program can run in any order.",
   "twin_logic": "Without control statements, statements run once each, top to bottom.",
   "role": "context"
  },
  {
   "depth": 4,
   "source": "statement",
   "edge": "lvl:statement@L2#0",
   "target": "statement@L2",
   "kind": "level",
   "label": "shown",
   "clauses": [
    2,
    3
   ],
   "quote": "because c++ moves to the next letter; Then k = c + 1 is the letter after b",
   "confidence": 0.8,
   "prune_score": 0.45,
   "score": 0.36,
   "logic": "Statements run one at a time, from first to last; each completes (normally or abruptly) before the next starts.",
   "twin_logic": null,
   "level": "L2",
   "way": "line_by_line_trace"
  },
  {
   "depth": 4,
   "source": "statement",
   "edge": "lvl:statement@L2#2",
   "target": "statement@L2",
   "kind": "level",
   "label": "shown",
   "clauses": [
    1,
    2,
    3
   ],
   "quote": "b; because c++ moves to the next letter; Then k = c + 1 is the letter after b",
   "confidence": 0.7,
   "prune_score": 0.35,
   "score": 0.245,
   "logic": "Executing one statement applies its single effect to the current state (e.g. prints one string, or stores one value) and then control moves to the next statement.",
   "twin_logic": null,
   "level": "L2",
   "way": "one_step_execution"
  },
  {
   "depth": 4,
   "source": "statement",
   "edge": "lvl:statement@L2#1",
   "target": "statement@L2",
   "kind": "level",
   "label": "shown",
   "clauses": [
    1,
    2
   ],
   "quote": "b; because c++ moves to the next letter",
   "confidence": 0.7,
   "prune_score": 0.2,
   "score": 0.14,
   "logic": "A statement has no value; its result is its effect: a changed variable, printed output, or a change of control flow.",
   "twin_logic": null,
   "level": "L2",
   "way": "output_prediction"
  }
 ],
 "clause_coverage": {
  "b": "mis:assignment->VariableKeepsOldValue",
  "because c++ moves to the next letter": "mis:assignment->VariableKeepsOldValue",
  "Then k = c + 1 is the letter after b": "mis:assignment->VariableKeepsOldValue",
  "so it prints c": "lvl:expression@L3#0"
 },
 "unexplained_clauses": [],
 "stop_reason": "sufficient",
 "depth_reached": 4,
 "llm_calls": 0,
 "llm_cache_hits": 56,
 "llm_calls_by_step": {
  "prune": 20,
  "label": 36
 },
 "level_v2": {
  "wrong_ways": [
   {
    "concept": "char_arithmetic",
    "edge": "lvl:char_arithmetic@L3#0",
    "level": "L3",
    "way": "relation_to_neighbour",
    "clauses": [
     3,
     4
    ],
    "quote": "Then k = c + 1 is the letter after b; so it prints c",
    "confidence": 0.8
   },
   {
    "concept": "char",
    "edge": "lvl:char@L3#3",
    "level": "L3",
    "way": "relation_to_neighbour",
    "clauses": [
     3,
     4
    ],
    "quote": "Then k = c + 1 is the letter after b; so it prints c",
    "confidence": 0.8
   }
  ],
  "not_counted": [
   {
    "concept": "expression",
    "edge": "lvl:expression@L3#0",
    "level": "L3",
    "way": "relation_to_neighbour",
    "quote": "Then k = c + 1 is the letter after b; so it prints c",
    "confidence": 0.55,
    "reason": "confidence 0.55 is not above 0.60"
   },
   {
    "concept": "increment_operators",
    "edge": "lvl:increment_operators@L3#2",
    "level": "L3",
    "way": "relation_to_neighbour",
    "quote": "because c++ moves to the next letter; Then k = c + 1 is the letter after b",
    "confidence": 0.55,
    "reason": "confidence 0.55 is not above 0.60"
   }
  ]
 },
 "overall_level_stage7": "L0",
 "overall": {
  "rule": "LP_level_classified",
  "components": {
   "char_arithmetic": "L0",
   "increment_operators": "L2",
   "println": "L2"
  },
  "shares": {
   "L0": 0.33,
   "L2": 0.67
  },
  "coherent": false,
  "largest_share": "L2",
  "base_level": "L0",
  "decided_by": "held mistake",
  "l4_check": "not run"
 }
}
```
