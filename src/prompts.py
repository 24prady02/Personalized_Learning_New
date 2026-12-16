"""The prompts of the ToG traversal: one edge prune prompt and three edge label prompts (misconception edge, concept
edge, level way). These are the only places the model is asked.

Every prompt is a plain string with {placeholders}; traverse.py fills them. The few-shot example is the
reference case S000 (code, question, answer) with a worked reply in the exact output format each prompt expects.
"""
from __future__ import annotations

FEW_SHOT = {
    "code": "int count;\nSystem.out.println(count);",
    "question": "What does the system print?",
    "answer": "It will print 0.",
}

# ---------------------------------------------------------------- 1. edge prune (ToG relation prune)

PRUNE = """You read a student's answer to a question about a short Java program and decide which rules the answer engages with.

Program:
{code}

Question: {question}

Student's answer: "{answer}"

Concept under consideration: {concept}

Candidate edges of this concept. A misconception/error edge shows the wrong rule (logic) and the right rule (twin_logic); a concept edge shows the rule that links the two concepts; a level way (lvl:) shows one way an answer can display a level of understanding of the concept.
{edges}

Task: pick the {n} edges whose rule the student's answer engages with, either by following the wrong rule, by following the right rule, by breaking / confirming the link, or by doing what a level way describes. Rate each with a score in (0, 1]; the scores of the picked edges must sum to 1. Ignore edges the answer says nothing about.

Reply with one line per picked edge, in this exact format and nothing else:
{{edge_id (Score: 0.6)}}
{{edge_id (Score: 0.4)}}

Example. Program:
{ex_code}
Question: {ex_question}
Student's answer: "{ex_answer}"
Concept under consideration: definite_assignment
Candidate edges:
- mis:definite_assignment->LocalVariablesAutoInitialized | wrong rule: A local variable that is declared but not assigned holds 0 (or false, or null). | right rule: Java refuses to compile a read of a local variable that may not have been assigned.
- err:declaration->DeclarationWithoutType | wrong rule: Declares a variable without a type. | right rule: Every declaration names a type.
Reply:
{{mis:definite_assignment->LocalVariablesAutoInitialized (Score: 1.0)}}
"""

# ---------------------------------------------------------------- 2. edge label

LABEL_MIS = """You compare a student's words with the wrong rules and right rules of one Java concept. The edges below are judged together: the same words can fit several wrong rules, and you choose, for each edge, whether the student's own reasoning follows it.

Program:
{code}

Question: {question}

Student's answer, split into numbered clauses:
{clauses}

Concept: {concept}
Edges (each with its wrong rule and the right rule):
{edges}

For each edge decide:
- held: the answer follows the wrong rule in what sets it apart from the right rule. Where the answer gives a reason, the reason must be this wrong rule's own; a result this rule would also predict, reached by a different reason, does not hold it. When several wrong rules could fit the same words, held goes to the one(s) whose claim the student actually makes; a student can hold more than one;
- correct: the answer follows the right rule where the two differ, by stating it or by doing it (code or a value in the answer that does what the right rule says and the wrong rule would get wrong counts);
- not applied: the answer neither follows nor contradicts this rule, or the rule is about something that appears neither in the program nor in the answer.

Reply with exactly one line per edge, in this format and nothing else:
edge_id | held or correct or not applied | clauses: the numbers of the clauses that show it, e.g. 2, 4 (write none if not applied) | confidence: a number from 0 to 1

Example. Student's answer, split into numbered clauses:
c1: {ex_answer}
Concept: definite_assignment
Edges:
- mis:definite_assignment->LocalVariablesAutoInitialized | wrong rule: A local variable that is declared but not assigned holds 0 (or false, or null). | right rule: Java refuses to compile a read of a local variable that may not have been assigned.
- mis:definite_assignment->DeclarationAssignsNull | wrong rule: A declared int holds null until assigned. | right rule: An int can never hold null; an unassigned local has no value the program may read.
Reply:
mis:definite_assignment->LocalVariablesAutoInitialized | held | clauses: 1 | confidence: 0.95
mis:definite_assignment->DeclarationAssignsNull | not applied | clauses: none | confidence: 0.9
"""

LABEL_CONCEPT = """You check whether a student's answer confirms or breaks the rule that links two Java concepts.

Program:
{code}

Question: {question}

Student's answer, split into clauses:
{clauses}

Edge: {edge_id}  ({source} -> {target}, {etype})
Rule (logic): {logic}

Decide:
- confirmed: the answer applies this rule correctly;
- broken: the answer contradicts this rule or fails to carry it over;
- not applied: the answer does not touch this rule.

Reply in exactly three lines and nothing else:
Label: confirmed | broken | not applied
Clauses: the numbers of the clauses that show it, e.g. 2, 4 (write none if not applied)
Confidence: a number from 0 to 1
"""

LABEL_WAY = """You check whether a student's answer shows one way of understanding a Java concept.

Program:
{code}

Question: {question}

Student's answer, split into clauses:
{clauses}

Concept: {concept}
Way: {way}
What an answer that shows this way does: {rule}

Decide:
- shown: the answer does what this way describes, in its own words or in code (states that rule, traces it, predicts it, relates it, applies it);
- not shown: the answer does not do this.

Reply in exactly three lines and nothing else:
Label: shown | not shown
Clauses: the numbers of the clauses that show it, e.g. 2, 4 (write none if not shown)
Confidence: a number from 0 to 1
"""

# ---------------------------------------------------------------- 3. trial prompts (setting stage3_v2; unused by default)

LABEL_MIS_ALL = """You compare a student's words with the wrong rules and right rules of several Java concepts. All the edges below, of all these concepts, are judged together: the same words can fit wrong rules at several concepts, and for each clause held goes only to the edge whose wrong rule best matches what the clause claims.

Program:
{code}

Question: {question}

Student's answer, split into numbered clauses:
{clauses}

Concepts: {concepts}
Edges (each with its wrong rule and the right rule):
{edges}

For each edge decide:
- held: the answer follows the wrong rule in what sets it apart from the right rule. Where the answer gives a reason, the reason must be this wrong rule's own; a result this rule would also predict, reached by a different reason, does not hold it. When several wrong rules, at one concept or at different concepts, could fit the same clause, held goes only to the one that best matches the claim the student actually makes in that clause; a student can hold more than one when different clauses show them;
- correct: the answer follows the right rule where the two differ, by stating it or by doing it (code or a value in the answer that does what the right rule says and the wrong rule would get wrong counts);
- not applied: the answer neither follows nor contradicts this rule, or the rule is about something that appears neither in the program nor in the answer.

Reply with exactly one line per edge, in this format and nothing else:
edge_id | held or correct or not applied | clauses: the numbers of the clauses that show it, e.g. 2, 4 (write none if not applied) | confidence: a number from 0 to 1

Example. Student's answer, split into numbered clauses:
c1: {ex_answer}
Concepts: definite_assignment
Edges:
- mis:definite_assignment->LocalVariablesAutoInitialized | wrong rule: A local variable that is declared but not assigned holds 0 (or false, or null). | right rule: Java refuses to compile a read of a local variable that may not have been assigned.
- mis:definite_assignment->DeclarationAssignsNull | wrong rule: A declared int holds null until assigned. | right rule: An int can never hold null; an unassigned local has no value the program may read.
Reply:
mis:definite_assignment->LocalVariablesAutoInitialized | held | clauses: 1 | confidence: 0.95
mis:definite_assignment->DeclarationAssignsNull | not applied | clauses: none | confidence: 0.9
"""

LABEL_CONCEPT_V2 = """You check whether a student's answer confirms the rule that links two Java concepts.

Program:
{code}

Question: {question}

Student's answer, split into clauses:
{clauses}

Edge: {edge_id}  ({source} -> {target}, {etype})
Rule (logic): {logic}

Decide:
- confirmed: the answer applies this rule correctly;
- not applied: the answer does not apply this rule (it does not touch it, or it does not follow it).

Reply in exactly three lines and nothing else:
Label: confirmed | not applied
Clauses: the numbers of the clauses that show it, e.g. 2, 4 (write none if not applied)
Confidence: a number from 0 to 1
"""

# ---------------------------------------------------------------- 3. trial prompt (setting level_v2; unused by default)

LABEL_WAY_V2 = """You check whether a student's answer shows one way of understanding a Java concept.

Program:
{code}

Question: {question}

Student's answer, split into clauses:
{clauses}

Concept: {concept}
Way: {way}
Rule of this way: {rule}
Where this way stops: {boundary}
Must what the student says be correct: {correctness}

Decide:
- shown: the answer does what this way describes, about this program, and what it says agrees with Java. The kind of thing the answer does must be this way's own kind: a step-by-step trace or a bare predicted output shows a way only when the way itself is a trace or a prediction, and it does not show a way about relating parts, purpose, a change, an error or a new program. Read "Where this way stops" and do not answer shown when the answer falls on the other side of it;
- wrong: the answer does this kind of thing, but what it says contradicts Java (a false statement, a result Java would not give, an error that does not exist);
- not shown: the answer does not do this.

Reply in exactly three lines and nothing else:
Label: shown | wrong | not shown
Clauses: the numbers of the clauses that show it, e.g. 2, 4 (write none if not shown)
Confidence: a number from 0 to 1
"""


# ---------------------------------------------------------------- 3. trial prompts (setting label_v3; unused by default)

LABEL_MIS_V3 = """You compare a student's words with the wrong rules and right rules of one Java concept. The edges below are judged together: the same words can fit several wrong rules, and you choose, for each edge, whether the student's own reasoning follows it.

Program:
{code}

Question: {question}

Student's answer, split into numbered clauses:
{clauses}

Concept: {concept}
Edges (each with its wrong rule and the right rule):
{edges}

For each edge decide:
- held: a clause of the answer STATES this wrong rule or gives it as the reason (in the student's own words), in what sets it apart from the right rule. Name that clause. When several wrong rules could fit the same words, held goes to the one(s) whose claim the student actually makes; a student can hold more than one;
- consistent: the answer only gives a result, an output or a count that this wrong rule would also predict, and no clause states the rule or its reason. An output alone never makes a rule held, because several wrong rules predict the same output;
- correct: the answer follows the right rule where the two differ, by stating it or by doing it (code or a value in the answer that does what the right rule says and the wrong rule would get wrong counts);
- not applied: the answer neither follows nor contradicts this rule, or the rule is about something that appears neither in the program nor in the answer.

Reply with exactly one line per edge, in this format and nothing else:
edge_id | held or consistent or correct or not applied | clauses: the numbers of the clauses that show it, e.g. 2, 4 (write none if not applied) | confidence: a number from 0 to 1

Example. Student's answer, split into numbered clauses:
c1: {ex_answer}
Concept: definite_assignment
Edges:
- mis:definite_assignment->LocalVariablesAutoInitialized | wrong rule: A local variable that is declared but not assigned holds 0 (or false, or null). | right rule: Java refuses to compile a read of a local variable that may not have been assigned.
- mis:definite_assignment->DeclarationAssignsNull | wrong rule: A declared int holds null until assigned. | right rule: An int can never hold null; an unassigned local has no value the program may read.
Reply:
mis:definite_assignment->LocalVariablesAutoInitialized | held | clauses: 1 | confidence: 0.95
mis:definite_assignment->DeclarationAssignsNull | not applied | clauses: none | confidence: 0.9
"""

LABEL_WAY_V3 = """You check whether a student's answer shows one way of understanding a Java concept.

Program:
{code}

Question: {question}

Student's answer, split into clauses:
{clauses}

Concept: {concept}
Way: {way}
Rule of this way: {rule}
Where this way stops: {boundary}
Must what the student says be correct: {correctness}

Decide:
- shown: the answer does what this way describes, about this program, and what it says agrees with Java. The kind of thing the answer does must be this way's own kind: a step-by-step trace or a bare predicted output shows a way only when the way itself is a trace or a prediction, and it does not show a way about relating parts, purpose, a change, an error or a new program. Read "Where this way stops" and do not answer shown when the answer falls on the other side of it. Stating a rule in general, without applying it to the values or the passes of this program, shows only a way whose own kind is naming or stating; it does not show a way about relating parts, purpose, a change, an error or a new program. A way about diagnosing an error is shown only when the answer names the rule that is broken, the kind of error and the case or input that triggers it;
- wrong: the answer does this kind of thing, but what it says contradicts Java (a false statement, a result Java would not give, an error that does not exist);
- not shown: the answer does not do this.

Reply in exactly three lines and nothing else:
Label: shown | wrong | not shown
Clauses: the numbers of the clauses that show it, e.g. 2, 4 (write none if not shown)
Confidence: a number from 0 to 1
"""


def few_shot_fields() -> dict[str, str]:
    return {"ex_code": FEW_SHOT["code"], "ex_question": FEW_SHOT["question"], "ex_answer": FEW_SHOT["answer"]}


# ---------------------------------------------------------------- 4. trial prompt (setting l4_after_l3; unused by default)

LABEL_L4 = """You check whether a student's answer to a question about a short Java program goes beyond that question and that program. The ways below are judged together.

Program:
{code}

Question: {question}

Student's answer, split into numbered clauses:
{clauses}

Ways (each with its number, its concept, its name and its exact rule):
{ways}

For each way decide one of:
- beyond: the answer does what this way describes AND adds something that the question and the program do not contain. Give the clause numbers and name the new thing in a few words;
- within: the answer does what this way describes, but only with what the question or the program gives (for example the change or the error the question itself names, or the new problem the question asks to solve);
- not shown: the answer does not do what this way describes.

A number or an output that comes from tracing the program is never something new. What the answer says must agree with Java.

Reply with one line per way and nothing else:
way number | beyond, within or not shown | clauses: the numbers of the clauses that show it, e.g. 2, 4 (none if not shown) | confidence: a number from 0 to 1 | new: the new thing, in a few words (none unless beyond)

Example. Program:
{ex_code}
Question: {ex_question}
Student's answer, split into numbered clauses:
c1: It does not compile
c2: because count is read before it is assigned
c3: this happens whenever a local variable is read on a path where it was not assigned, also inside an if without an else
Ways:
- w1 | concept variable | way diagnose an error | rule: Reading a local variable before it has a value is a compile-time error, not a default value.
- w2 | concept variable | way predict a change | rule: Giving the variable a value in its declaration removes the error.
Reply:
w1 | beyond | clauses: 3 | confidence: 0.9 | new: a general rule for every local variable, and the case of an if without an else
w2 | not shown | clauses: none | confidence: 0.9 | new: none
"""

# the same check asked clause by clause (overall_level.py --l4-check clause)

TASK_OR_BEYOND = """You check whether one clause of a student's answer stays inside what the question asks, or goes beyond the question and the program.

Program:
{code}

Question: {question}

Student's answer, split into numbered clauses:
{clauses}

Clause to judge: c{k}: "{clause}"

Decide:
- task: the clause gives what the question asks for. A result, a trace, a reason, or a rule of the language used to explain this program is the task. A change, an error or a new problem that the question itself gives is the task. Code the student writes to do what the question asks is the task, even when that code uses constructs the program does not contain;
- beyond: the clause adds something that neither the question nor the program contains: a change nobody asked about, a condition or a class of inputs the question does not mention, a general rule for all such code and not only for this program, or a use of a construct that is in neither.

Reply in exactly two lines and nothing else:
Answer: task | beyond
New: what the clause adds that the question and the program do not contain, in a few words (write none if task)

Example. Program:
{ex_code}
Question: {ex_question}
Student's answer, split into numbered clauses:
c1: It does not compile
c2: because count is read before it is assigned
c3: this happens whenever a local variable is read on a path where it was not assigned, also inside an if without an else
Clause to judge: c3: "this happens whenever a local variable is read on a path where it was not assigned, also inside an if without an else"
Reply:
Answer: beyond
New: a general rule for every local variable, and the case of an if without an else
"""
