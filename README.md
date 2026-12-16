# Think on the Graph

Diagnosing a student's answer about a short Java program by walking a knowledge graph. A subgraph is cut out of
the graph from the code alone; it is then walked against the student's answer, and the result is the wrong rules
held, the root cause and a level per concept.

The method has eight stages. This README and the README of every scenario use the same numbers and the same terms:

| Stage | What it does | Model | Code |
|---|---|---|---|
| 1 | from the code to a subgraph G: mask the code, tag concepts, handle generic concepts, cut out G | no | `src/preprocessing.py`, `src/model.py` |
| 2 | split the answer into clauses; choose the start concepts by BM25 | no | `src/traverse.py` |
| 3 | the traversal, a beam search over G: edge search, prune, label, score and keep, move, stop test | prune and label only | `src/traverse.py`, `src/prompts.py` |
| 4 | from labels to faults: error beside a misconception, one fault one place, shadows, broken edges | no | `src/traverse.py` |
| 5 | root cause | no | `src/traverse.py` |
| 6 | level of each concept (L0 to L3) | no | `src/traverse.py` |
| 7 | overall level of the answer: a held mistake gives L0, otherwise the level most components have | no | `src/overall_level.py` |
| 8 | the L4 check, only when the overall level is L3: the L4 ways of the graph are put to the model; does the answer go beyond the question and the code? | one question per answer; rules confirm | `src/l4_check.py`, `src/prompts.py` |

The design of the knowledge graph is described under "How the knowledge graph was constructed" and "How a
learning-progression level attaches to a concept". Stage 1 is described under "Stage 1: what is being done" and Stages 2 to 8 under "Stages 2 to 7: the walk and the
diagnosis". After the Stage 8 explanation, "The stages through the code files" explains every stage through the
code: the files, the functions, the variables and the output file.

## The 40 scenarios (MY01 to MY40)

The main scenario set is `data/raw/scenarios_40.json`: 40 short Java programs, each with a question and a student's
answer. They were entered and run one at a time in `scenario_explanations/think_on_the_graph.ipynb`. They have no gold labels.
All 40 were run again on 2026-12-16 with the code of this repository (all eight stages, `python src/run_all.py`).

Every scenario has its own folder, `scenario_explanations/runs/MYnn/`:

| File | What it is |
|---|---|
| `README.md` | how the algorithm reached the result, stage by stage: each stage explained, with one output of that stage from the run |
| `MYnn.ipynb`, `report.html` | every output of every stage (all edges offered, every score and label, the figures) |
| `MYnn_G.html` | the interactive graph of the run |
| `input.json`, `subgraph.json`, `diagnosis.json`, `l4check.json`, `traverse_log.txt` | the input, the Stage 1 subgraph, the result of Stages 2 to 7, the record of Stage 8 (base level, the L4 ways checked, final level) and the trace |
| `figureNN.png` | the pictures of the walk, depth by depth |

**One overall level per answer.** The rule that turns the per-concept levels into one overall level, how it was arrived at, and its test on 20 loop scenarios (LP01 to LP20, each with its own run folder and notebook) are in [`LP_level_classified/`](LP_level_classified/). That work also marked the graph record MissingBraces as a style note (`style_only`), which Stage 1 no longer offers to the walk.

Results. In 29 of the 40 the walk holds at least one wrong rule or broken rule; in 11 it holds none. The overall level is the final one: Stage 7 (a held mistake gives L0, otherwise the level most components have), then the L4 check of Stage 8.

| Scenario | Wrong rules held | Root cause | Overall level |
|---|---|---|---|
| [MY01](scenario_explanations/runs/MY01/) | CastAfterIntDivision | `explicit_cast` | L0 |
| [MY02](scenario_explanations/runs/MY02/) | NegativeRemainderSign | `remainder_operator` | L0 |
| [MY03](scenario_explanations/runs/MY03/) | AssignmentCopiesObject | `array_aliasing` | L0 |
| [MY04](scenario_explanations/runs/MY04/) | SwitchNoFallThrough | `switch_statement` | L0 |
| [MY05](scenario_explanations/runs/MY05/) | CharNotNumeric | `char` | L0 |
| [MY06](scenario_explanations/runs/MY06/) | LoopBodyStatementOutsideLoop, LoopBodyScopeImpliesLoopLifetime | `loop_body` | L0 |
| [MY07](scenario_explanations/runs/MY07/) | IntOverflowWidensAutomatically | `overflow` | L0 |
| [MY08](scenario_explanations/runs/MY08/) | none | none | L3 |
| [MY09](scenario_explanations/runs/MY09/) | TargetTyping | `integer_division` | L0 |
| [MY10](scenario_explanations/runs/MY10/) | ArrayIndexStartsAtOne, OutOfBoundsElementsAreNull | `indexing` | L0 |
| [MY11](scenario_explanations/runs/MY11/) | NestedLoopsSequential, LoopBodyStatementOutsideLoop, ForVariableScopeBeyondLoop | `nested_loops` | L0 |
| [MY12](scenario_explanations/runs/MY12/) | CharNotNumeric | `char` | L0 |
| [MY13](scenario_explanations/runs/MY13/) | CastAfterIntDivision | `explicit_cast` | L0 |
| [MY14](scenario_explanations/runs/MY14/) | LoopStepAlwaysOne | `for_loop` | L0 |
| [MY15](scenario_explanations/runs/MY15/) | IncrementByTwo, ForInitRepeats, ForUpdateBeforeBody, PreIncrementBeforeLoop | `for_loop` | L0 |
| [MY16](scenario_explanations/runs/MY16/) | CastAppliesToWholeExpression | `explicit_cast` | L0 |
| [MY17](scenario_explanations/runs/MY17/) | none | none | L3 |
| [MY18](scenario_explanations/runs/MY18/) | ArrayRangeInclusive, OffByOneBound, IdiomOverridesCode | `loop_control` | L0 |
| [MY19](scenario_explanations/runs/MY19/) | TargetTyping | `integer_division` | L0 |
| [MY20](scenario_explanations/runs/MY20/) | none | none | L2 |
| [MY21](scenario_explanations/runs/MY21/) | none | none | L2 |
| [MY22](scenario_explanations/runs/MY22/) | none | none | L2 |
| [MY23](scenario_explanations/runs/MY23/) | CastAfterIntDivision | `explicit_cast` | L0 |
| [MY24](scenario_explanations/runs/MY24/) | none | none | L3 |
| [MY25](scenario_explanations/runs/MY25/) | ThenAlwaysExecutes | `if_statement` | L0 |
| [MY26](scenario_explanations/runs/MY26/) | DivisionByZeroIsCompileError | `division_by_zero` | L0 |
| [MY27](scenario_explanations/runs/MY27/) | StringPlusLeftToRight, ArithmeticPlusPrecedes | `string_concatenation` | L0 |
| [MY28](scenario_explanations/runs/MY28/) | CastAfterIntDivision | `explicit_cast` | L0 |
| [MY29](scenario_explanations/runs/MY29/) | none | none | L2 |
| [MY30](scenario_explanations/runs/MY30/) | CharNotNumeric | `char_arithmetic` | L0 |
| [MY31](scenario_explanations/runs/MY31/) | none | none | L2 |
| [MY32](scenario_explanations/runs/MY32/) | DoWhileTestsFirst | `do_while_loop` | L0 |
| [MY33](scenario_explanations/runs/MY33/) | none | none | L1 |
| [MY34](scenario_explanations/runs/MY34/) | ElseMatchesIndentation, BracelessMultiStatementBody | `if_statement` | L0 |
| [MY35](scenario_explanations/runs/MY35/) | AverageWithoutZeroGuard | `division_by_zero` | L0 |
| [MY36](scenario_explanations/runs/MY36/) | AssignmentCopiesObject | `array_aliasing` | L0 |
| [MY37](scenario_explanations/runs/MY37/) | none | none | L3 |
| [MY38](scenario_explanations/runs/MY38/) | none | none | L3 |
| [MY39](scenario_explanations/runs/MY39/) | RaggedRowsSameLength, NoJaggedArrays | `ragged_array` | L0 |
| [MY40](scenario_explanations/runs/MY40/) | FewTrialsAreExact, ProbabilityIsPrediction | `frequency_counting` | L0 |

**What the re-run of 2026-12-16 changed.** Two things were changed in the method: a concept is levelled from L0 to L3
only (Stage 6.3), and L4 is decided once for the whole answer by the L4 check (Stage 8). Each of the 40 runs was
compared with its earlier stored result, and each difference was traced to its cause by replaying the walk from the
cached model replies:

- **The L4 change.** In MY17 and MY37 the concepts that stood at L4 now stand at L3 (nine concepts in all). In both, the
  overall level goes from L4 to L3. MY17's question itself gives the change ("what would change if a fourth element,
  8, were added"), and MY37's question itself asks what is wrong; the model labels their
  L4 ways as within (in MY37 one as beyond, at a confidence of 0.60, which is not above the floor), so the L4 check
  finds nothing beyond the question. No other run had a concept at L4, and in
  the other 38 runs this change alters nothing.
- **The overall-level rule (Stage 7).** The earlier runs reported the walk's own rule (the level of the root concept,
  otherwise the middle one of the sorted levels). The table now reports the rule of `LP_level_classified`. This
  changes one run: MY31 has two components at L2 and two at L3, a tie, and the tie goes to the lower level (L3
  before, L2 now).
- **The setting `rule_fixes`** (on for every run of the notebook, as in the 20 LP runs; the earlier 40 runs were made
  without it). It changes two runs. MY35: the root cause carries the error AverageWithoutZeroGuard and no
  misconception, so `division_by_zero` is now L0 and the overall level is L0 (it was empty before). MY34: `if_statement`
  is L0 (the error counted there).
- **The graph record MissingBraces** (now a style note that Stage 1 leaves out). 19 of the 40 subgraphs lose that one
  record. The walk then asks the model about a slightly different list of edges. In 18 of the 19 the result is the
  same. In MY34 it is not: ElseMatchesIndentation is now held at `nested_conditionals` instead of `dangling_else`,
  BracelessMultiStatementBody is held at `if_statement`, and the root cause moves from `dangling_else` to
  `if_statement`. The overall level stays L0.

In the other 35 runs the wrong rules held, the root cause, the level of every concept and the overall level are the
same as before.

In MY26 and MY40 a line beginning "Actual:" had been pasted into the answer box, so it was read as part of the
student's answer. Both were run again on 2026-11-14 with only the student's own words. MY26 gives the same held rule
and root cause. MY40 now also holds FewTrialsAreExact at `frequency_counting`, which becomes the root cause;
ProbabilityIsPrediction is still held.

Notes on the set:

- **Numbering.** An exact repeat of MY18 was removed and the scenarios after it were renumbered, so MY26 to MY40 were
  MY27 to MY41 before. Commit messages before 2026-11-13 use the old numbers.
- **Code.** The notebook has no copy of the method. `think_on_the_graph.ipynb` imports `src/` and calls
  `model.subgraph_from_code` and `traverse.traverse` with the settings of `experiments/config.json`, as
  `src/demo.py` does; its own cells only draw and print. Running all 40 again from the cached model answers on the
  code and graph of this repository reproduces every stored result exactly (subgraph, held rules, root cause,
  levels).
- **Graph version.** All 40 stored runs are on graph 3.9.8, the graph in this repository. MY01 to MY25 were first run
  on 3.9.7, which differs for them only in the `primary` / `context` role of some misconception edges, and were run
  again on 2026-11-14 (MY26 and MY27 as well; they did not change). The re-run changed four results and left 23 as
  they were: MY05 and MY12 (CharNotNumeric is now filed at `char`, its primary concept, instead of
  `char_arithmetic`), MY18 (the root cause OffByOneBound is now at `loop_control` instead of `off_by_one_error`, and
  ArrayRangeInclusive and IdiomOverridesCode are held as well) and MY02 (`integer_division` is now L0).

## How the knowledge graph was constructed

The graph covers Chapter 1 of Sedgewick & Wayne, *Introduction to Programming in Java*, 1st ed. (sections 1.1 to 1.6), and was checked against the book and *Think Java*, 2nd ed. Every book quote in the graph is checked against these editions.

**What it holds** (`data/raw/chapter1_kg_updated.json`, v3.9.8):
- **Nodes:** 6 sections, 36 topics, 173 concepts, 255 misconceptions, 41 errors and 865 levels.
- **Edges:**
  - **contains** (209): section → topic → concept, where the book teaches it.
  - **prerequisite** (253): which concept must be learned before another, with the book passage.
  - **precedes** (5) and **section_prerequisite** (7): the order of the six sections, and which later section reuses an earlier one.
  - **parallel** (35): two concepts easily mixed up, and how they differ.
  - **misconception** (476) and **error** (93): the edge logic states the mistake, and the twin logic the correct rule.
  - **has_level** (865): concept → level L0 to L4. The edge logic lists the ways of reaching the level and the exact rule each way tests (3,079 ways).

### The rules of construction, and how the design satisfies them

Each rule starts from the exact words of a paper, turns them into a rule for the graph, and is applied to all the items it covers. The last column says which of four questions the rule helps answer, and how:

- **Q1.** "How do we validate ontologies."
- **Q2.** "To build java computer science concept inventories when it comes to learning progression analysis."
- **Q3.** "It is not traceable in the knowledge graph"
- **Q4.** "How do you handle ambiguity for that I have to look into the research."

| No. | Rule from the paper (exact words) | Rule for the graph | Applied to | Which question it answers, and how |
|---|---|---|---|---|
| 1 | “for target dimensions, accuracy, consistency, completeness, timeliness and redundancy are adopted for classfication” — Xue & Zou [89], p. 2 | Every concept has exactly one name. | 173 concepts | Q1: each book term maps to one named concept. Q4: one name, so two concepts are never confused. |
| 2 | “for target dimensions, accuracy, consistency, completeness, timeliness and redundancy are adopted for classfication” — Xue & Zou [89], p. 2 | Every concept has exactly one definition. | 173 concepts | Q2: the inventory states what each concept is. Q4: one definition, so its meaning is fixed. |
| 3 | “This is a response where the student manifests a correct grasp of some but not all aspects of the problem.” — Lister et al. [84], p. 2 | Every concept has exactly five levels (L0-L4). | 173 concepts | Q2: every concept has the full L0–L4 progression. |
| 4 | “(1) Establish topics. Determine the topics that are important to faculty members.” — Taylor et al. [90], p. 9 | Every concept is taught in exactly one topic. | 173 concepts | Q1: each concept sits where the book teaches it. Q2: the inventory follows the book’s topics. |
| 5 | “This is a response where the student manifests a correct grasp of some but not all aspects of the problem.” — Lister et al. [84], p. 2 | Every level code is one of L0, L1, L2, L3, L4. | 865 levels | Q2: all concepts use the same five levels. |
| 6 | “At the development stage, the researchers define the assessment construct” — Jin et al. [91], p. 6 | Every level has exactly one criterion. | 865 levels | Q2: each level is described before any student data. Q4: one criterion, so a level is read one way. |
| 7 | “At the development stage, the researchers define the assessment construct” — Jin et al. [91], p. 6 | Every level has one deciding question. | 865 levels | Q4: the deciding question settles an answer that sits between two levels. |
| 8 | “identity and unity are the most important philosophical notions we use in our methodology” — Guarino & Welty [92], p. 4 | Every level is attached to exactly one concept by a has_level edge. | 865 levels | Q2: each level belongs to one concept’s progression. Q3: every level traces to its concept through its has_level edge. |
| 9 | “At the development stage, the researchers define the assessment construct” — Jin et al. [91], p. 6 | Every way has one of the 13 rule categories. | 3,079 ways | Q2: every way is one of the 13 kinds of evidence for a level. |
| 10 | “At the development stage, the researchers define the assessment construct” — Jin et al. [91], p. 6 | Every way states one exact rule. | 3,079 ways | Q3: the way names the exact rule it tests. Q4: one rule, so the test has one reading. |
| 11 | “At the development stage, the researchers define the assessment construct” — Jin et al. [91], p. 6 | Every way states its edge logic, which is its exact rule. | 3,079 ways | Q2: says, by its exact rule, how an answer reaches the level. Q4: the evidence is stated, not guessed. |
| 12 | “This is a response where the student manifests a correct grasp of some but not all aspects of the problem.” — Lister et al. [84], p. 2 | The rule category of a way belongs to the level its edge points to (e.g. a tracing rule only at L2). | 3,079 ways | Q1: catches a way placed at the wrong level. Q2: keeps the order of the progression (tracing at L2, relating at L3). |
| 13 | “identity and unity are the most important philosophical notions we use in our methodology” — Guarino & Welty [92], p. 4 | Every way belongs to exactly one has_level edge. | 3,079 ways | Q3: each way traces to one concept and one level. Q4: a way cannot count for two levels. |
| 14 | “A programming language misconception is a statement that can be disproved by reasoning entirely based on the syntax and/or semantics of a programming language.” — Chiodini et al. [29], p. 2 | A misconception, inconsistent-trace or relation-to-neighbour way names the misconception or neighbouring concept it is about. | 1,070 ways of these three kinds | Q3: a way about a misconception or a neighbouring concept points to that node. |
| 15 | “A programming language misconception is a statement that can be disproved by reasoning entirely based on the syntax and/or semantics of a programming language.” — Chiodini et al. [29], p. 2 | Every misconception / error states one wrong belief. | 296 misconceptions and errors | Q2: each misconception in the inventory states its wrong belief. |
| 16 | “A programming language misconception is a statement that can be disproved by reasoning entirely based on the syntax and/or semantics of a programming language.” — Chiodini et al. [29], p. 2 | Every misconception / error states one correct rule. | 296 misconceptions and errors | Q2: each misconception states the correct rule. Q4: the right answer is fixed. |
| 17 | “A comprehensive list of validated misconceptions in some subject can be used to build formal evaluation methods like the Concept Inventory (CI)” — Caceffo et al. [28], p. 1 | Every misconception / error is linked to at least one concept. | 296 misconceptions and errors | Q2: misconceptions sit on the concepts they affect. Q3: each traces to a concept. |
| 18 | “A nanopublication is defined as a small data container consisting of three parts: an assertion part” — Kuhn et al. [93], p. 3 | Every meaningful edge carries edge logic. | 1,943 edges | Q3: every edge carries edge logic that says why it is there. |
| 19 | “A programming language misconception is a statement that can be disproved by reasoning entirely based on the syntax and/or semantics of a programming language.” — Chiodini et al. [29], p. 2 | Every misconception / error edge carries the correct rule (twin logic). | 569 misconception and error edges | Q2: each misconception edge states the correct rule (twin logic). Q3: the correction stays on the edge. |
| 20 | “For the evaluation of an ontology (however built) a major part of the evaluation should be to identify the 'fit' of the ontology with a domain specific corpus.” — Brewster et al. [94], p. 2 | Every prerequisite / parallel edge has a book quote or a stated grounding. | 288 prerequisite and parallel edges | Q2: prerequisite edges come with evidence. Q3: each prerequisite and parallel edge keeps its book quote or stated grounding. |
| 21 | “At the development stage, the researchers define the assessment construct” — Jin et al. [91], p. 6 | Every has_level edge states at least one way of reaching the level. | 865 has_level edges | Q2: every level has a has_level edge with at least one stated way. |
| 22 | “we attempted to articulate relationships and dependencies among the consensus goals that define potential pathways through the goals.” — Rich et al. [87], p. 4 | No prerequisite cycle. | 173 concepts | Q1: a cycle would make the prerequisite order impossible. Q2: the progression has a clear start. |
| 23 | “we attempted to articulate relationships and dependencies among the consensus goals that define potential pathways through the goals.” — Rich et al. [87], p. 4 | No parallel (contrast) edge on a prerequisite path. | 173 concepts | Q1: two concepts cannot be both parallel and on a prerequisite path. Q4: an edge has one meaning. |
| 24 | “we attempted to articulate relationships and dependencies among the consensus goals that define potential pathways through the goals.” — Rich et al. [87], p. 4 | No concept is its own prerequisite or contrast. | 173 concepts | Q1: no concept depends on itself. |
| 25 | “it pays too much attention to correctness and completeness and overlooks other issues such as timeliness and redundancy” — Xue & Zou [89], p. 2 | No redundant prerequisite (one already implied by a longer path). | 173 concepts | Q1: no redundant prerequisite edges, so the order stays minimal. |
| 26 | “unambiguity is based on whether an answer may have multiple interpretations” — Fowler et al. [88], p. 16 | Every way states its 'correct' check. | 3,079 ways | Q4: every way is checked to be correct. |
| 27 | “unambiguity is based on whether an answer may have multiple interpretations” — Fowler et al. [88], p. 16 | Every way states its 'unambiguous' check. | 3,079 ways | Q4: every way is checked to have only one reading. |
| 28 | “unambiguity is based on whether an answer may have multiple interpretations” — Fowler et al. [88], p. 16 | Every way states its 'high-level / scope' check. | 3,079 ways | Q4: every way is checked to be of the right scope for its level. |
| 29 | “for target dimensions, accuracy, consistency, completeness, timeliness and redundancy are adopted for classfication” — Xue & Zou [89], p. 2 | Every section has exactly one name. | 6 sections | Q1: each section matches a book section. Q4: one name each. |
| 30 | “(1) Establish topics. Determine the topics that are important to faculty members.” — Taylor et al. [90], p. 9 | Every section holds at least one topic. | 6 sections | Q1: no empty section, so every book section has content. |
| 31 | “for target dimensions, accuracy, consistency, completeness, timeliness and redundancy are adopted for classfication” — Xue & Zou [89], p. 2 | Every topic has exactly one name. | 36 topics | Q4: one name each, so topics are not confused. |
| 32 | “identity and unity are the most important philosophical notions we use in our methodology” — Guarino & Welty [92], p. 4 | Every topic sits in exactly one section. | 36 topics | Q1: matches the book’s structure. Q3: each topic traces to one section. |
| 33 | “(1) Establish topics. Determine the topics that are important to faculty members.” — Taylor et al. [90], p. 9 | Every topic holds at least one concept. | 36 topics | Q1: no empty topic. |

**How it is checked that the design satisfies every rule:**
- The graph is exported to RDF, and each rule runs as a SHACL shape over every item of its part (pyshacl).
- A negative test plants one break of each rule in a small graph and checks that SHACL reports it.
- All 33 rules hold (workbook sheet *Design rules*).
- The RDF export, the SHACL shapes and the workbook are not included in this repository. The counts in the table above are those of `data/raw/chapter1_kg_updated.json` (v3.9.8).

### How each concept is made

- It is named with the term the book uses where it teaches the construct, and given one definition quoted from the book with its page (rules 1–2).
- It is placed in the one topic where it is taught (rule 4).
- It gets its five levels L0–L4 (rule 3).
- Its prerequisite and parallel edges carry the book passage that states them (rule 20).
- Its misconceptions and errors carry the wrong rule and the correct rule (rules 15, 16, 19).
- It also holds regex patterns that recognise it in code, used by Stage 1 and tested on 398 snippets (`python src/train.py`).
- Each concept's view is drawn in `concept_wise_graph/<concept>/`. The chapter and section maps, with numbered edges and map keys, are in `Chapter1_KG_maps_and_keys.zip` (not included in this repository).

**References for the construction** (numbers as in the notes):
- [14] Sedgewick & Wayne (2008), *Introduction to Programming in Java*, 1st ed.
- [81] Downey & Mayfield (2020), *Think Java*, 2nd ed.
- [84] Lister et al. (2006), ITiCSE '06.
- [88] Fowler et al. (2025), ACM TiiS 15(4).
- [89] Xue & Zou (2023), IEEE TKDE 35(5).
- [90] Taylor et al. (2014), *Computer Science Education* 24(4).
- [91] Jin et al. (2019), *IJSE* 41(10).
- [92] Guarino & Welty (2002), CACM 45(2).
- [93] Kuhn et al. (2016), PeerJ CS 2:e78.
- [94] Brewster et al. (2004), LREC.
- [28] Caceffo et al. (2019), ITiCSE '19.
- [29] Chiodini et al. (2021), ITiCSE '21.
- [87] Rich et al. (2017), ICER '17.

## How a learning-progression level attaches to a concept (from the workbook `Chapter1_KG_v3_9_7.xlsx`; the counts are those of the graph file, v3.9.8)

```
concept ──has_level──► concept@L0 … concept@L4      (5 level nodes per concept, 865 in all)
            └─ ways: each way = rule category + exact rule + boundary + source
                 L0 misconception way ──► misconception node it is about
                 L3 relation way      ──► neighbouring concept
```

### Many ways of reaching each level

A student can show the same level in different ways. One explains the rule, another traces the values, a third relates the construct to its neighbour. So a level is not one test but a set of **ways**, each a different kind of evidence. The workbook (sheets *Ways and rule categories*, *Rule category to level*) defines 13 ways, each tied to one rule category. Each concept has its own wording of every way that applies to it (sheet *Level edge Logic*, 3,079 rows).

| Level | Way | What the answer does | Boundary with the next level |
|---|---|---|---|
| **L0** | everyday reading (E) | reads the code with the everyday or maths meaning of its words | any correct, programming-specific statement makes it L1 or higher |
| | misconception (M) | applies a documented wrong rule that the language disproves | a single slip in an otherwise rule-correct trace is L2 with an error |
| | inconsistent trace (T) | applies the right rule at one place and a wrong rule at another in the same trace | a slip under one consistent, correct rule is L2 with an error |
| **L1** | names the element (N) | names or describes the construct correctly | covering every part of the code in order is L2 |
| | states the rule (S) | states the rule, without applying it to the values | applying it to this code's values is L2 |
| **L2** | line-by-line trace (LT) | executes each statement in order with its values | stating the purpose of the whole is L3 |
| | output prediction (OP) | gives the output and justifies it value by value | a bare correct output is not levelled |
| | one-step execution (OS) | gives the change one execution makes | one step of a longer fragment is L1 |
| **L3** | relation to a neighbour (R) | explains how the concept works with another construct in the same code | two separate correct rules are L1; running them in sequence is L2 |
| | purpose of the whole (P) | says what the code does for all inputs, deduced from the code | a purpose guessed from traced cases is L2 |
| **L4** | predict a change (C) | predicts what a change keeps or breaks, without re-tracing | re-tracing the changed code is L2 |
| | diagnose an error (D) | names the rule broken, the kind of error and the class of inputs that triggers it | fixing one given failing case is L3 |
| | transfer to a new program (X) | uses the construct in an unseen problem, knowing when it is the right tool | reproducing a familiar program is L1–L3 |

**How many ways each concept has:**
- **Once per concept:** everyday reading, names the element, states the rule, the three L2 ways, purpose of the whole, predict a change and transfer.
- **Once per related node:**
  - misconception: one per misconception attached to the concept;
  - relation to a neighbour: one per neighbouring concept;
  - diagnose an error: one per error or wrong rule it diagnoses.
- **Inconsistent trace:** at most one per concept (148 of the 173 have it).

So L1 always has 2 ways and L2 always 3, while L0 (1–20), L3 (2–11) and L4 (3–10) vary by concept.

**How the L4 ways are used.** The graph files "predict a change", "diagnose an error" and "transfer to a new program" at L4, and this section describes the graph as it is. In the diagnosis a concept is never given L4: a shown L4 way counts as L3 for its concept (Stage 6.3), and the same L4 ways are then put to the model once more for the whole answer, only when its overall level is L3, to decide whether the answer goes beyond the question and the code (Stage 8). Doing what the question asks, even a change, an error or a new program that the question itself gives, is L3.

**Example, `for_loop` (37 ways):**

| Level | Ways | One of them (exact rule) |
|---|---|---|
| L0 | 15: 1 everyday reading, 13 misconceptions, 1 inconsistent trace | misconception: "The initialization of a for loop runs again after a pass of the body." (right rule: it runs exactly once) |
| L1 | 2: names the element, states the rule | "for (<initialize>; <boolean expression>; <increment>) { <statements> }" |
| L2 | 3: trace, output prediction, one step | trace: "Run the initializer once; then repeatedly: test the condition (stop if false), execute the body, run the update." |
| L3 | 9: 8 relations, 1 purpose | relation to array indexing: "for (int i = 0; i < N; i++) gives i each valid index 0..N-1 exactly once" |
| L4 | 8: 1 predict a change, 6 diagnose an error, 1 transfer | diagnose: "A ; right after for (...) is an empty statement that is the whole loop body … silent logic error" |

**Reaching a level:**
- **One shown way is enough.** The student does not need every way of a level.
- **The answer's level is the highest level at which some way is shown,** because the levels are cumulative: an answer that relates the parts has also applied the rules.
- **L0 is the exception:** if a misconception way is shown (the wrong rule is held), the concept is L0 whatever else is shown.

### Source of every level, L0 to L4

The five levels are the SOLO levels for code (Lister et al., 2006) matched to the neo-Piagetian stages (Lister, 2011; Teague & Lister, 2014). Each level and each of its ways is mapped from the source below. The quotes are verbatim, with the PDF page.

**L0 Prestructural / sensorimotor.** No working model of the concept.
- Lister et al. 2006, p. 2: *"a student who gives a prestructural response is manifesting either a significant misconception of programming, or is using a preconception that is irrelevant to programming."*
- Teague & Lister 2014, p. 1: *"Novices who cannot trace code are working at the first stage, the sensorimotor stage."* and *"It is at this stage that misconceptions about basic programming concepts most influence the novice's behaviour"*

| Way | Source |
|---|---|
| everyday reading | Pea 1986, p. 2: *"programming is a formal system that interprets each part of a program … in terms of rules"*; Lister et al. 2006, p. 2 ("preconception that is irrelevant to programming") |
| misconception | ProgMiscon 2021, p. 2: *"A programming language misconception is a statement that can be disproved by reasoning entirely based on the syntax and/or semantics of a programming language."*; Teague & Lister 2014, p. 1 |
| inconsistent trace | Teague & Lister 2014, p. 1 (sensorimotor: "cannot trace code") |

**L1 Unistructural.** One correct aspect.
- Lister et al. 2006, p. 2: *"a response where the student manifests a correct grasp of some but not all aspects of the problem."*

| Way | Source |
|---|---|
| names the element | Lister et al. 2006, p. 2 |
| states the rule | Lister et al. 2006, p. 2 |

**L2 Multistructural / preoperational.** All parts, not related.
- Lister et al. 2006, p. 2: *"an understanding of all parts of the problem, but does not manifest an awareness of the relationships between these parts"*
- Teague & Lister 2014, p. 1: *"Novices who are working at the preoperational stage … can trace code but do not yet have a well-developed ability to reason about the code's purpose, other than by induction from input/output pairs."*
- Smith et al. 2025, p. 1: *"whether the student describes each line individually (many segments) or the code as a whole (fewer segments)."*

| Way | Source |
|---|---|
| line-by-line trace | Lister et al. 2006, p. 2; Teague & Lister 2014, p. 1; Sorva 2013, p. 2: *"the purpose of a notional machine is to explain program execution."* |
| output prediction | Lister et al. 2006, p. 2; Teague & Lister 2014, p. 1 |
| one-step execution | Sorva 2013, p. 2: *"A notional machine is a characterization of the computer in its role as executor of programs"*; Lister et al. 2006, p. 2 |

**L3 Relational / concrete operational begins.** The parts integrated.
- Lister et al. 2006, p. 2: *"the student integrates the parts of the problem into a coherent structure, and uses that structure to solve the task"*
- Smith et al. 2025, p. 1 (the code described as a whole, in fewer segments).

| Way | Source |
|---|---|
| relation to a neighbour | Lister et al. 2006, p. 2 |
| purpose of the whole | Lister et al. 2006, p. 2; Teague & Lister 2014, p. 1; Smith et al. 2025, p. 1 |

**L4 Extended abstract / concrete operational (conservation, reversibility).** Beyond the given code.
- Lister et al. 2006, p. 3: *"the student response goes beyond the immediate problem to be solved, and links the problem to a broader context."* For example, *"a comment that the code will only work for arrays that are sorted."*
- Lister 2011, p. 6: *"The archetypal manifestation of concrete thinking is the ability to reason about quantities that are conserved, and processes that are reversible."*

| Way | Source |
|---|---|
| predict a change | Lister 2011, p. 6; Lister et al. 2006, p. 3 |
| diagnose an error | Lister et al. 2006, p. 3 ("only work for arrays that are sorted"); Logic-errors survey (ASEE), p. 2: *"A logic error causes incorrect program execution, in contrast to a syntax error, which prevents execution."* |
| transfer to a new program | Lister et al. 2006, p. 3 |

**Where the sources disagree:**
- Jimoyiannis (2011) codes some misconception-driven answers at L1–L2, not L0.
- Jimoyiannis (2011) and Vrachnos & Jimoyiannis (2017) code modifying given code as L3, not L4.

**References**
- Lister, R., Simon, B., Thompson, E., Whalley, J., Prasad, C. (2006). Not seeing the forest for the trees: novice programmers and the SOLO taxonomy. *ITiCSE 2006*, 118–122.
- Lister, R. (2011). Concrete and other neo-Piagetian forms of reasoning in the novice programmer. *ACE 2011*, CRPIT 114, 9–18.
- Teague, D., Lister, R. (2014). Manifestations of preoperational reasoning on similar programming tasks. *ACE 2014*, CRPIT 148, 65–74.
- Pea, R. D. (1986). Language-independent conceptual "bugs" in novice programming. *J. Educational Computing Research* 2(1).
- Chiodini, L. et al. (2021). A curated inventory of programming language misconceptions (ProgMiscon). *ITiCSE 2021*. doi:10.1145/3430665.3456343
- Sorva, J. (2013). Notional machines and introductory programming education. *ACM TOCE* 13(2), Article 8.
- Smith, D. H. IV, Fowler, M., Denny, P., Zilles, C. (2025). LLM segmentation of Explain-in-Plain-English answers. *ITiCSE 2025*, arXiv:2503.12216.
- Common logic errors for programming learners: a three-decade literature survey. ASEE.
- Jimoyiannis, A. (2011). Using SOLO taxonomy to explore students' mental models of the programming variable and the assignment statement. *Themes in Science & Technology Education* 4(2), 53–74.
- Vrachnos, E., Jimoyiannis, A. (2017). *Themes in Science & Technology Education* 10(1).

### How the mapping works

**Stored in the graph, fixed before any answer is read:**
- Each level node has a criterion and a deciding question.
- Each `has_level` edge lists that level's ways, each with the concept's own exact rule (3,079 ways).
- An L0 misconception way names its misconception node, which joins a wrong belief to a level.

**Worked out from each answer, never stored in the graph:**
1. Each way is offered as an edge. The model says only whether the answer **shows** it, citing the student's clauses.
2. **L0** if a misconception is held on the concept, or only L0 ways are shown.
3. Otherwise the **highest level with a shown way**, since the levels are cumulative.
4. No evidence, no level.

A level always means one student, one concept, one answer.

**Example (MY01):** "The (double) cast turns the division into a decimal division" holds CastAfterIntDivision, so `explicit_cast` is at **L0**.

## The knowledge graph, concept by concept

`concept_wise_graph/<concept>/` has one folder for each of the 173 concepts of the graph, named by the concept id,
with three files: `<concept>.ipynb` (the short notebook that was run for it), `<concept>.png` (the picture of the
graph around the concept) and `<concept>.md` (the concepts associated with it, and every edge in the view with its
full label: the exact edge logic, the wrong and right rules, every way of each level with its exact rule). They are
written by `python src/concept_notebooks.py`. `scenario_explanations/kg_visualizer.ipynb` draws the same view
interactively for any concept; every edge it draws is an edge of the graph.

## Stage 1: what is being done

A scenario is a short Java program (plus a question and a student's answer, which this stage never opens).
The knowledge graph (KG) stores, on every concept node, the regular expressions that recognise that concept in
Java code. Stage 1 runs those patterns over the scenario's code and takes the matching part of the KG out:

1. **Concept nodes** – the concepts whose own code patterns matched the code. Nothing is added from the
   question, the answer, or from neighbouring KG nodes.
2. **Concept edges** – every `prerequisite` and `parallel` edge of the KG whose two ends are both concept nodes.
3. **Misconception and error nodes and edges** – every `misconception` / `error` edge that leaves a concept
   node, together with the record it points to (wrong belief, correct rule).
4. **Level nodes and edges** – the five `has_level` edges L0–L4 of each concept node, with their level nodes
   and the `ways` stored on each edge.
5. **Level ↔ misconception links** – the `linked_misconception` entries inside those ways.

The result is written as one JSON file per scenario, one figure per scenario, a summary table and a listing.

Not in this stage: the question, the student's answer, concept `aliases`, PageRank, NLI, Viterbi, embeddings,
LLMs, edge selection, level decisions. The gold concept labels in the scenario file are used only by the report
and the tests to check coverage; they never enter the subgraphs, the figures, the summary or the listing.

## Setup

```bash
pip install -r requirements.txt     # pytest; matplotlib and networkx only for the figures
```

## Layout

```
README.md                                    this file
requirements.txt                             pytest; matplotlib, networkx (figures); jupyter only for the notebook
pytest.ini                                   testpaths = tests, pythonpath = src
data/
  raw/chapter1_kg_updated.json                   knowledge graph v3.9.8 (173 concepts, 1943 edges, 296 misconception/error records, 865 level nodes)
  raw/scenarios_40.json                      the main set: the 40 scenarios MY01-MY40 (code, question, answer; no gold labels yet)
  raw/scenarios_not_from_code.json           the other 10 scenarios (prose code, or a gold concept only the answer brings in)
  processed/<sid>_subgraph.json              one extracted subgraph per scenario (output of src/evaluate.py)
  processed/<sid>_l4check.json               output of Stage 8: base level, scope of the question, the L4 ways with the model's replies, final level
  processed/<sid>_diagnosis.json             output of Stages 2 to 7: held misconceptions, root cause, levels, paths, evidence, clause coverage, stop reason, prompts per step
src/
  preprocessing.py                           mask_java, split_statements, command_segments, Prepared
  model.py                                   tag_code (pattern channels of every concept) + extract_subgraph / subgraph_from_code
  train.py                                   builds and checks the pattern bank (no learned parameters; see below)
  evaluate.py                                runs the scenarios: processed JSON, coverage report, figures, summary.csv, results.md, metrics.json
  utils.py                                   paths, load_kg, load_scenarios, reader_blocks, gold_concepts (check only), regex cache
  traverse.py                                Stages 2 to 7: ToG traversal over a Stage 1 subgraph (reads question + answer), writes <sid>_diagnosis.json
  prompts.py                                 the Stage 3 prompts: one edge prune, the edge labels (misconception edge, concept edge, level way, and the way question for ways above L2); the only places the model is asked
  compare.py                                 the diagnoses vs gold (checking only): results/tables/stage2_vs_gold.csv, results/stage2_results.md
  overall_level.py                           Stage 7: one overall level per answer (components, held mistake, largest share, coherence); the results table of a scenario file
  l4_check.py                                Stage 8: the L4 ways of the components, the scope of the question, what is new in a clause, the L4 check
  demo.py                                    all eight stages on one scenario, with the step report and the page of the run
  run_all.py                                 demo.py on every scenario of a file, and each run's folder (no commit)
  level_page.py, level_page_text.py          the page of an LP run: how its overall level was arrived at, step by step
  steps_report.py, viz.py                    the step report of a run (results/viewer/<sid>_steps.md) and its figures
  upload.py                                  builds scenario_explanations/runs/<sid>/ for a run and commits it
  concept_notebooks.py                       runs one notebook per concept and writes concept_wise_graph/<concept>/
scenario_explanations/
  think_on_the_graph.ipynb                   enter a program, a question and an answer; runs all eight stages and shows every step
  start_notebook.bat                         starts the notebook server and opens think_on_the_graph.ipynb
  runs/MYnn/                                 one folder per scenario (see "The 40 scenarios" above)
  kg_visualizer.ipynb                        the graph around any concept, interactive; lists the concept folders
  explore_subgraph.ipynb                     step through one scenario: code, masked code, hits, subgraph, figure
concept_wise_graph/
  <concept>/<concept>.ipynb, .png, .md       one folder per concept of the graph: notebook, picture, every edge with its full label
experiments/
  config.json                                default paths and extractor settings (hops 0, keep_generic false)
  pattern_bank.json                          the compiled pattern bank summary written by train.py (the model "checkpoint")
  logs/train_log.txt                         pattern compile + pattern-test check
  logs/subgraph_report.txt                   one line per scenario over tests/data/scenarios_gold.json
  logs/subgraph_report_not_from_code.txt     the same over scenarios_not_from_code.json (misses expected)
  logs/traverse_<sid>.txt                    trace of Stages 2 to 7: start ranking, candidates, kept edges, labels, clauses, clause coverage, levels
  llm_cache/<hash>.json                      every prompt sent in Stage 3 and the model's reply (re-runs are free and deterministic)
results/
  results.md                                 summary table, then per scenario: code, figure, concept nodes, edges with logic, misconception nodes, level counts
  figures/<sid>.png                          node visualization of each subgraph
  tables/summary.csv                         one row per scenario (counts, concept ids, edges traced, misconception node ids)
  metrics.json                               coverage and size metrics
  stage2_results.md, tables/stage2_vs_gold.csv   the diagnoses against the gold (checking only)
  viewer/<sid>_steps.md, _demo.html, _G.html, _figureNN.png   the step report, page, interactive graph and figures of each run
paper/
  main.tex, references.bib, main.pdf         mid-term progress report (ACM format)
  figures/                                   figures used by the paper
slides/
  Pradhyumn_Nair_midterm_slides.pptx         mid-term presentation
tests/
  test_subgraph.py                           Stage 1 (228 tests)
  test_traverse.py                           Stages 2 to 7 with a mocked model (27 tests, 1 skipped)
  test_l4_check.py                           Stage 8 and its settings with a mocked model (17 tests)
  data/scenarios_gold.json                   the earlier gold-labelled set, used by the tests and by compare.py
  data/concept_pattern_tests.json            must_tag / must_not_tag snippets for all 166 code-visible concepts
```

## Commands

```bash
pytest -q                      # 272 tests (the tests of Stages 2 to 8 use a mocked model, no real call)
python src/train.py            # compile every pattern, check the 398 labelled snippets, write experiments/pattern_bank.json
python src/evaluate.py --scenarios tests/data/scenarios_gold.json --log experiments/logs/subgraph_report.txt
                               # Stage 1 on the gold-labelled set: data/processed, the report, results/ (figures, summary.csv, results.md, metrics.json)
python src/evaluate.py --scenarios data/raw/scenarios_not_from_code.json --no-figures --no-json
jupyter notebook scenario_explanations/explore_subgraph.ipynb
python src/traverse.py MY07      # Stages 2 to 7 on one scenario (needs the claude CLI, or `--backend anthropic` with the SDK and a key)
python src/traverse.py --all     # every scenario of the scenario file (cached replies are reused; anything else is asked again)
python src/compare.py            # the diagnoses of tests/data/scenarios_gold.json against its gold (checking only)
python src/demo.py --scenario MY07   # all eight stages on one of the 40 scenarios, with its step report
python src/run_all.py --scenarios data/raw/scenarios_40.json                          # the same for all 40, and each run's folder
python src/run_all.py --scenarios data/raw/scenarios_loop_LP.json --lp                # the 20 LP scenarios, into LP_level_classified/runs
python src/overall_level.py --scenarios data/raw/scenarios_loop_LP.json --out LP_level_classified/results_LP   # Stages 7 and 8 on stored runs: the results table
python src/concept_notebooks.py      # one notebook per concept into concept_wise_graph/ (or name concepts to run only those)
scenario_explanations\start_notebook.bat   # open think_on_the_graph.ipynb to run a new scenario
```

Without `--scenarios`, `evaluate.py`, `traverse.py` and `demo.py` read the scenario file named in
`experiments/config.json`, which is the 40 scenarios. `evaluate.py` and `traverse.py` then write over the stored
`data/processed/MYnn_subgraph.json` and `MYnn_diagnosis.json` of those runs, so use them on the 40 only to re-run
them on purpose.

## Stages 2 to 7: the walk and the diagnosis (`traverse.py`, `prompts.py`)

These stages read the question and the student's answer and walk the Stage 1 subgraph G the way Think-on-Graph
walks a knowledge graph. The stage numbers and terms are those of the scenario READMEs
(`scenario_explanations/runs/MYnn/README.md`), which explain each stage in plain words with one output of the run;
this section adds the detail of the code. Settings are in the `traversal` block of `experiments/config.json`
(width N = 3, depth D = 3, model, prune tool llm / bm25 / sentencebert).

The model is asked in Stage 3 only, and there in two places: the edge prune (3.2, replaceable by BM25 /
sentence-BERT) and the edge label (3.3). The start concepts, the stop test, the faults, the root cause and the
levels are rules with no model call.

### Stage 2. Clauses and start concepts (no model)

- **2.1 Clauses.** Quote characters are removed, then the answer is split at sentence ends, at `;`, and before
  `because` / `so` (after a comma, a space or a closing quote); a parenthetical remark of two or more words becomes
  its own clause. `/` is kept: inside a written output it is a line break. The clauses are numbered c1, c2, …
- **2.2 Start concepts.** The candidates are every non-generic concept of G, that is, the concepts Stage 1 tagged
  in the code, plus a generic concept whose tagging text occurs verbatim in the answer (the student names it in
  code, e.g. `=` for assignment in "a = b"). When there are more than N, they are ranked by BM25 of the student's
  answer against each concept's text (its id with underscores as spaces plus the texts of its misconception and
  concept edges), ties broken by the number of Stage 1 code hits, then by id. The top N are the start concepts.

### Stage 3. The traversal: walking G (the model is asked here)

A beam search of width N over at most D depths plus one closing round. At each depth, for each current concept:

- **3.1 Edge search** (no model). A concept that has just been entered is read inwards, in two families: its
  misconception and error edges, and its **level ways**. Every way of a has_level edge in the graph is an edge of
  its own (`lvl:<concept>@<L>#i`, logic = the way's exact rule); ways of kind "misconception" are left out because
  the misconception edges already carry them. A concept already read inwards is read outwards: its prerequisite /
  parallel edges inside the same connected piece. An edge is offered once, not from each of its ends; primary role
  first. A level way leads nowhere: it describes the concept itself.
- **3.2 Prune** (model, first question). One call per concept and family picks up to N edges the answer engages
  with; the scores are rescaled to sum to 1 (the prune score), or BM25 / sentence-BERT similarity is used instead
  of the call. Pruning each family on its own means a level way never competes with a misconception edge for a
  place. Edge ids the model invents are ignored.
- **3.3 Label** (model, second question). The pruned misconception / error edges of a concept are judged together
  in one call, one reply line per edge: held / correct / not applied, each shown with its wrong rule and its right
  rule (the twin). Judging them side by side lets the model give held to the rule whose claim the student actually
  makes when several wrong rules would fit the same words, and still hold two when the student holds two (held
  means the answer follows the wrong rule in what sets it apart from the right rule: where the student gives a
  reason it must be this rule's own, a result the rule would also predict but reached by another reason does not
  hold it, and a rule about something neither the program nor the answer contains is not applied). The other edges
  get one call each: confirmed / broken / not applied for a concept edge shown with its logic; shown / not shown
  for a level way shown with the concept, the way's name and what an answer that shows the way does, and nothing
  else: no level name, no deciding question, no level in an id, so the way is judged against its own text like
  every other edge and its level comes only from where it sits in the graph. For a way above L2 (setting
  `level_v2`, on in `experiments/config.json`) the question gives two more things the graph stores for the way:
  where the way stops (its boundary, for example "Executing the two in sequence is L2") and whether the words must
  be correct. It says that a step-by-step trace or a bare predicted output shows a way only when the way itself is
  a trace or a prediction, and it offers a third answer, wrong: the student does this kind of thing, but what is
  said contradicts Java. A wrong way is not shown and is no evidence; it is listed in the output under
  `level_v2.wrong_ways`. Ways up to L2 keep the plain question. Every reply gives the clause numbers
  it rests on and a confidence from 0 to 1. The evidence is clause numbers, not a free quote, so the code knows
  exactly which words each label rests on, and two labels on the same clause are known to rest on the same words.
  A label with no clause behind it is not applied.
- **3.4 Score and keep.** Score = prune score × confidence. The best N are kept in tiers: tier 0, held
  misconceptions and broken edges, always kept; tier 1, held errors; tier 2, correct / confirmed / shown edges,
  which fill what is left of the N places, best score first (an edge reached from both ends in one round counts
  once). Confirmations therefore never crowd out a finding. Kept edges are added to the paths. Every edge with a
  label other than not applied, kept or not, is recorded as **evidence**, so a dropped "correct" label still explains its clause and the levels
  of Stage 6 are read from all of it.
- **3.5 Move to the next concepts.** The far end of each kept concept edge is entered, so its own misconception
  edges and level ways are read at the next depth and it gets a level of its own; the concept of each held
  misconception stays current, so that its prerequisites are examined (to walk back); and every entered concept
  whose concept edges are unread stays current until they are read.
- **3.6 Stop test** (no model). (i) Graph check: every concept the walk has entered has had its concept edges, the
  prerequisite and parallel links to the other concepts of its piece, read. For a faulted concept that is where
  the root cause lies; for a concept the student got right it is the conceptual trace, the confirmed links between
  concepts, which is as much part of the diagnosis as the faults. (ii) Clause coverage: a clause is covered when a
  labelled rule edge names it (a misconception / error edge labelled held or correct, a concept edge labelled
  confirmed or broken). A shown level way does not count here: it says how the student reads the code, not which
  rule the clause applies. The walk stops with reason "sufficient" when both hold, and with "half_stop" when no
  concept is left to go to. When clauses remain uncovered (up to depth D), they bring in concepts the walk has not
  entered yet: BM25 of those clauses against the unvisited concepts of the start pool, the best N, no model call.
  This has its own cap of N, so it does not compete with the concepts already waiting to be read, and it is what
  lets a correct multi-concept answer, whose labels give no direction of their own, reach every concept the
  student wrote about. Otherwise the walk goes on to depth D, followed by one **closing round** in which the
  concepts entered last have their misconception edges and level ways read (reason "max depth"). The clauses no
  evidence covers are reported as unexplained.

Every prompt and reply is cached in `experiments/llm_cache/` by the exact text of the prompt, so a re-run asks only
the prompts that changed and gives the same result.

### Stage 4. From labels to faults (rules, no model)

The walk leaves a set of labelled edges. Each kept edge labelled held is a candidate **fault**, but one wrong
sentence usually lights up several edges, so fixed rules remove the double counting. Nothing is deleted from the
record; the rules only decide what counts as a fault. They run in the order below. Two labels rest on the **same
words** when they name at least one clause in common, which is known exactly because every label of 3.3 came with
its clause numbers.

- **4.1 Collect the candidates.** From the paths (the edges kept in 3.4) take every edge labelled held and every edge
  labelled broken. These are the candidates.
- **4.2 An error beside a misconception.** A misconception is a wrong belief; an error node is the visible result
  of a belief in a program. If a concept has a held misconception and also a held error, the error is moved to
  `error_evidence` and is not counted. A held error on a concept with no held misconception stays a candidate.
- **4.3 Two wrong rules on one concept.** The candidates are sorted by score, best first. If two misconceptions are
  held on the same concept and rest on the same words, both stay (a student can hold several at once, and the graph
  words one wrong idea in several ways, e.g. IfConditionWatched / IfWaitsForCondition on if_statement). The weaker
  one is marked `shares_evidence_with` the stronger one.
- **4.4 One fault, one place.** The graph can attach the same misconception to more than one concept and gives
  each attachment a role: `primary` (the concept whose rule the misconception violates) or `context` (a concept
  where it also shows up). If the same misconception is held at two concepts: when exactly one of them is primary,
  the candidate at the other concept is dropped; otherwise, when one concept is a prerequisite of the other, the
  candidate at the prerequisite is dropped, so the fault is filed at the concept that depends on it.
- **4.5 Shadows.** One wrong sentence is often labelled twice: once at the concept it is really about, and once
  more at a broader concept nearby. The second label is a **shadow**: a second reading of the same words, not a
  second fault. Without this step the broader label would count as a fault of its own and, because it sits further
  back in the graph, Stage 5 would take it as the root cause. A held misconception X is a shadow of another held
  misconception Y when both conditions hold:
  1. **X has no words of its own.** Every clause that X points at, Y points at too.
  2. **X sits in a broader place than Y.** One of these is true:
     - (a) *the same misconception in the wrong place:* X and Y are the same misconception, Y is at the concept the
       graph marks as `primary` for it, and X is not;
     - (b) *a general concept:* X is on a generic concept, one that nearly every program has (such as `expression`
       or `statement`), and Y is on a specific one;
     - (c) *a prerequisite:* the concept of X is something the concept of Y is built on (a prerequisite of it,
       directly or several steps back), and the model was not more confident about X than about Y.

  The labels are tested in a fixed order: those on generic concepts first, then those not at their primary concept,
  then from low to high confidence. A label found to be a shadow is taken out before the next one is tested, so the
  specific, confident label is the one that stays. Every held misconception of Stage 3 is tested, also one that 3.4
  did not keep or 4.4 dropped. A shadow stays in the output, in the list `shadowed`; it is not a fault, cannot be
  the root cause and does not set its concept to L0.
- **4.6 Broken edges.** A broken prerequisite edge A → B says the student did not carry the rule of A into B. If it
  rests on the same words as a held misconception, it is that misconception's consequence (`consequence_of`) and
  is not counted. Otherwise it is counted as a fault at B, the concept that failed to use its prerequisite (for a
  broken parallel edge, which has no direction, at the concept from which the walk read it).

What is left in `held_misconceptions`, together with the broken edges counted in 4.6, are the faults.

**Example (MY01).** The student says the `(double)` cast turns `7 / 2` into `3.5`. 4.1 finds four held edges:
CastAfterIntDivision at `explicit_cast` and at `integer_division`, TargetTyping at `type_conversion` and at
`expression`, and three broken edges. 4.4 drops CastAfterIntDivision at `integer_division`, because `explicit_cast`
is primary for it. 4.5 marks the two TargetTyping labels as shadows. The one at `type_conversion` points at clauses 1, 2, 3, the
same clauses as CastAfterIntDivision at `explicit_cast`, and `type_conversion` is a prerequisite of `explicit_cast`:
a shadow by (c). The one at `expression` points at the same clauses again and `expression` is a generic concept: a
shadow by (b).
4.6 marks the three broken edges as consequences. One fault is left: CastAfterIntDivision at `explicit_cast`.

**What happens without this stage.** Replaying the 40 stored runs with these steps switched off changes 20 of them:
extra copies of the same fault appear in 19, and in 16 the root cause moves to another concept, usually a
prerequisite or a generic one.

### Stage 5. Root cause (rule, no model)

Several concepts may carry a fault, and the root cause is the one to teach first. The rule uses the prerequisite
edges of G: an edge A → B says A must be understood before B, so a fault in A explains a fault in B, and the search
goes backwards along these edges.

- **5.1 Mark the concepts with a fault.** The concepts with a held misconception or error left after Stage 4, and
  the concepts at which a broken edge was counted in 4.6.
- **5.2 Walk back from each one.** Starting at each concept with a held fault, visit all its prerequisites, then
  their prerequisites, and so on, as far as G goes. Each time a visited concept is itself marked in 5.1, it
  replaces the starting concept as the candidate. If none is marked, the starting concept is its own candidate.
- **5.3 Choose among the candidates.** The candidate with the fewest prerequisites of its own in G is the root
  cause: it stands furthest back. At a tie, the one whose held label has the higher confidence is taken.
  If that is equal too, the candidate found first stays (the starting concepts are taken in alphabetical order);
  this does not happen in any of the 40 runs. With nothing held there is no root cause.

### Stage 6. Level of each concept (rule, no model)

Every concept has five levels, taken from the SOLO taxonomy: L0 prestructural (the answer holds a rule that
contradicts Java, or reads the code in an everyday sense), L1 unistructural (it states one correct rule without
applying it), L2 multistructural (it applies the rules to the code step by step), L3 relational (it relates the
parts to each other and to the purpose of the whole), L4 extended abstract (it goes beyond the question and the
given code). A single concept is levelled from L0 to L3 only; L4 is decided for the whole answer, in Stage 8.
Each level has **ways**, concrete things a student does at that level, such as "output prediction" at L2. The
model is never asked for a level; it only said in 3.3 whether a way was shown, and the level is read from where
that way sits in the graph, in two steps.

- **6.1 Gather the evidence per concept.** Take every concept that appears in the evidence of Stage 3 (kept in 3.4
  or not). For each one collect two lists: the misconceptions held on it that are not shadows, and the ways shown
  on it. With the setting `level_v2`, a shown way above L2 is counted only if two things hold: the model's
  confidence in it is above `level_min_conf` (0.60), and its clauses are not all clauses that a held misconception
  rests on (shadows included). So a weak yes, or a wrong sentence already counted as a misconception, cannot lift a
  concept to L3 or L4. The ways left out are listed in the output under `level_v2.not_counted`, with the reason.
- **6.2 Apply the first rule that fits.**
  (a) A misconception is held on the concept: the level is L0. The entry names the misconception (the one left
  after Stage 4, otherwise the one with the highest score) and carries the L0 way's own text from `level_mis_links` as
  `rule`; other misconceptions held there are listed under `also_held`.
  (b) Ways are shown and all of them are L0 ways (everyday reading, inconsistent trace): the level is L0.
  (c) Ways are shown and at least one is above L0: the level is the highest one shown, because the levels build on
  each other (an answer at L4 also does L3); the other shown ways are listed under `also_shown`.
  (d) Nothing is held and no way is shown: the concept gets no level.

- **6.3 A way filed at L4 counts as L3** (settings `l4_after_l3` and `l4_as_l3`, on in `experiments/config.json`).
  The graph files three kinds of way at L4: predict a change, diagnose an error, transfer to a new program. They
  are offered and labelled in the walk like every other way, but a shown one counts as a way at L3: an answer that
  predicts the change, finds the error or writes the program that the question asks for has met the task, and that
  is relational. So no concept is above L3.

A held error node is not a misconception, so rule (a) does not apply to it. With the setting `rule_fixes` (on in
`experiments/config.json`) there is one exception: when the root cause carries a counted error and no misconception,
that concept is L0.

### Stage 7. Overall level (rule, no model)

One level is reported for the whole answer (`src/overall_level.py`; the rule, its sources and its test on the 20 LP
scenarios are in [`LP_level_classified/`](LP_level_classified/)).

- **7.1 Components.** The non-generic concepts that have a level, plus any concept on which a real mistake is held.
- **7.2 A real mistake is held** (the walk names a root cause): the overall level is L0, however well the other
  parts are done.
- **7.3 Otherwise** the overall level is the level that the largest share of the components has; on a tie, the
  lower level. No component, no level.
- **7.4 Coherence.** The share at each level is reported beside the level. When the highest and the lowest component
  are two or more levels apart the answer is marked LOW coherence: the one number hides real differences.

The walk's own earlier rule (the level of the root concept, otherwise the middle one of the sorted levels) is kept in
the output as `overall_level_stage7`, for comparison.

### Stage 8. The L4 check (one narrow question to the model; rules decide)

L4 is not the level of one concept. It is decided once per answer, and only when Stage 7 gives L3: the levels build
on each other, so an answer must first relate the parts before it can go beyond them. An extended abstract response
"goes beyond the immediate problem to be solved" (Lister et al. 2006), "beyond the task requirements" (Vrachnos &
Jimoyiannis 2017). Doing what the question asks is L3, even when the question itself gives a change, an error or a
new problem. This stage is this project's own step.

- **8.1 The L4 ways of the components** (from the graph). For every component of Stage 7, the ways that the graph
  files at L4 on that concept: each "predict a change", "diagnose an error" and "transfer to a new program" way of
  its `has_level` edge to L4, with the way's exact rule. All of them are taken; there is no pruning here.
- **8.2 Beyond, within or not shown** (the model, one question per answer). The model gets the code, the question,
  the numbered clauses and these ways. For each way it answers *beyond* (the answer does what the way describes and
  adds something that the question and the code do not contain; it names the clauses and the new thing), *within*
  (the answer does it, but only with what the question or the code gives, for example the change or the error the
  question itself names) or *not shown*, with a confidence.
- **8.3 Rules decide.** A *beyond* counts only if all of these hold: its confidence is above `level_min_conf`
  (0.60); its clauses are not all clauses that a held misconception rests on; and the rules find something new in
  its clauses. "New" is something outside the scope of the question (the concepts the recognition patterns tag in
  the code and the question, and the code tokens and constructs of both): a code token or construct; a concept
  named by its exact name or by a code token; an input condition the code and the question do not state ("for
  negative n", "if n <= 1"); or a generalization over code ("whenever", "any loop that", "in general"). A number or
  an output that comes from tracing the code is never new. A construct named as absent ("without braces")
  describes the given code and is not new. A *beyond* in which the rules find nothing new is treated as *within*.
- **8.4 The final level.** At least one counting *beyond*: the overall level is L4. Otherwise it stays L3. An
  answer whose Stage 7 level is not L3 is not checked and keeps its level.

The setting `l4_check` chooses the form of the check: `way` as above (the configured one), or `clause`, where the
rules first pick the clauses that hold something new and the model is asked about each one (is this clause the task,
or does it go beyond the question and the program?). On the 20 LP scenarios and the 40 MY scenarios both forms give
the same final levels.

Example (LP19). The question asks for a new loop and how it relates to the given one. The answer writes the loop and
relates it (L3), and then adds: "If I wanted more than one statement repeated I would add braces." The model answers beyond for the way
"transfer to a new program" on `loop_body`; braces are in neither the code nor the question, so the rules confirm it,
and the answer is L4. In LP16 the
question itself asks what happens if braces are added, so the same remark would be inside the scope: L3.

The output (`<sid>_diagnosis.json`) also lists the evidence, which edge covers each clause, the uncovered clauses,
the stop reason (sufficient / half_stop / max depth) and the number of prompts per step (prune, label). The
record of Stage 8 is written beside it as `<sid>_l4check.json`: the base level, the scope, each L4 way with the
model's reply, its clauses and confidence, what the rules found new and whether it counts, and the final level. The model
never answers from its own knowledge: every label is an edge of the graph plus the clauses of the answer it rests
on.

## The stages through the code files

The sections above explain what each stage does. The sections from here on explain the same stages through
the code: which file and function does each step, the variables it keeps, and the file it writes.

| Stage | File | Functions | Section below |
|---|---|---|---|
| 1 | `src/preprocessing.py` | `mask_java`, `split_statements`, `command_segments`, `Prepared` | How the matcher works |
| 1 | `src/model.py` | `tag_code`, `extract_subgraph`, `subgraph_from_code` | How the matcher works; How the subgraph is taken out |
| 2 | `src/traverse.py` | `Graph`, `split_clauses`, `select_start`, `bm25_scores` | How the subgraph is read for the walk; Stage 2 in code |
| 3 | `src/traverse.py` | `traverse` (the loop), `parse_prune`, `parse_label`, `parse_label_set`, `covered_clauses`, `LLM.ask` | Stage 3 in code |
| 3 | `src/prompts.py` | `PRUNE`, `LABEL_MIS`, `LABEL_CONCEPT`, `LABEL_WAY`, `LABEL_WAY_V2` | Stage 3 in code |
| 4 | `src/traverse.py` | `mark_shared_evidence`, `filed_at_dependent`, `shadowed`, `same_words` | Stage 4 in code |
| 5 | `src/traverse.py` | `traverse` (the root-cause walk) | Stage 5 in code |
| 6, 7 | `src/traverse.py` | `traverse` (the level rules, the overall level) | Stages 6 and 7 in code |

The scripts around them: `src/demo.py` runs all eight stages on one scenario and writes its page, `src/evaluate.py`
runs Stage 1 over a scenario file, `src/train.py` checks the patterns, `src/steps_report.py` and `src/viz.py` write the
step report and the figures of a run, and `src/upload.py` builds the run folder.

`evaluate.py` flags: `--hops 1` adds one prerequisite hop (off by default, so nodes are exactly the tagged
concepts); `--keep-generic` switches the generic-node rule below off; `--no-figures` skips matplotlib /
networkx. Defaults come from `experiments/config.json`.

`train.py` is the training step of a model that has no learned parameters: the parameters are the regexes
stored in the KG. It compiles every pattern of every channel, runs the must_tag / must_not_tag snippets of
all 166 code-visible concepts, and saves the pattern-bank summary and a log. It exits non-zero on any compile
error or failed snippet.

## Stage 1 in code: how the matcher works (`preprocessing.py`, `model.py`)

1. `mask_java` blanks the contents of string literals and of comments (char literals such as `'A'` are code and
   are kept), keeping every length and
   newline, so a `%` or `;` inside `"..."` cannot match a pattern. Line numbers of hits stay correct.
2. `split_statements` cuts the masked text at `;` `{` `}` when the parenthesis depth is 0, so a
   `for (…; …; …)` header stays one statement. Statement-scoped signals run on these pieces.
3. Shell lines (`% java Prog 3 < in.txt`) are cut into `java …` / `javac …` segments for the command patterns.
4. For each concept's `reader` block the channels are run, each hit recorded as
   `{channel, name, decisive, match, line}`:

   | channel | KG field | runs on |
   |---|---|---|
   | pattern | `code_patterns` | whole masked program (raw text if the block says `code_text: raw`) |
   | signal | `signals[].regex` | program or each statement, per `scope`; signals without a regex (compiler messages) are skipped and reported in `warnings`; a signal whose `sources` does not include `code` is skipped; a signal with `text: raw` runs on the unmasked text |
   | operator | `operator_symbols` | substring search in the masked program |
   | type | `java_types` | whole-word search |
   | command | `command_patterns` | the `java` / `javac` shell segments |

   Concepts with `code_visible: false` (7 of the 173) never tag. `aliases` are never used.
   The program is masked and split once and shared by all 166 pattern sets.

## Stage 1 in code: how the subgraph is taken out (`model.py`)

1. **Tagged concepts, minus bare generic ones.** The KG marks 21 concepts `generic` (statement, identifier,
   literal, int, assignment, variable, …); they fire on almost any Java line. A generic concept stays a node
   only when the code ties it to something specific: the KG has a prerequisite or parallel edge between it and
   a non-generic tagged concept (assignment next to variable_swap, string_literal next to println), or one of
   its own decisive signals fired (class_declaration with a file-name mismatch). This rule reads nothing but
   the KG, so it is the same for every snippet; nothing scenario-specific is applied anywhere.
2. `prerequisite` / `parallel` edges with both ends inside, ids `pre:a->b`, `par:a~b`, with the KG `logic` text.
3. `misconception` / `error` edges from each node, ids `mis:a->M`, `err:a->E`, with role, logic, twin logic,
   and the target record's wrong belief and correct rule.
4. `has_level` edges from each node (ids `lvl:a->a@Lk`) with their ways, and the level node records
   (name, criterion, deciding question).
5. `linked_misconception` entries of every way, as `{level_node, misconception, way, way_index, rule_type, exact_rule}`.
6. **Connectivity is reported, never repaired.** `components` lists the connected pieces of the concept
   nodes over the concept edges. When there is more than one piece a warning names them. Many
   subgraphs fall into several pieces because the KG has no edge between concepts that occur together
   (for example loop_body and for_loop, arithmetic_operators and remainder_operator, run and
   command_line_args, do_while_loop and loop_control). Those are gaps in the KG; the extractor does not invent
   edges to close them.

Output JSON per scenario:

```
scenario, concepts[{id, why, hits, generic}], concept_edges, misconceptions, mis_edges,
levels, level_edges (with ways), level_mis_links, components,
counts{tagged, concepts, generic, from_hop, concept_edges, misconceptions, mis_edges, levels, level_edges, level_mis_links, components},
warnings
```

## How the subgraph is read for the walk (`traverse.py`, class `Graph`)

`traverse(sg, sc, cfg, llm, log)` is the one function that runs Stages 2 to 7. It takes the Stage 1 subgraph `sg`, the
scenario `sc` (code, question, answer) and the `traversal` settings, and returns the diagnosis as a dict. It first
wraps the subgraph in a `Graph`, which builds six lookups once so that nothing is searched twice:

| Lookup | What it gives |
|---|---|
| `mis_by_concept` | the misconception / error edges that leave a concept |
| `cedges_by_concept` | the prerequisite / parallel edges at a concept, from either end |
| `mis_records` | the record of a misconception or error (wrong belief, correct rule) |
| `piece_of` | the connected piece a concept is in (from `components`) |
| `level_link`, `level_link_rule` | for a (concept, misconception) pair, the L0 level node and the L0 way's own text |
| `ways_by_concept` | the level ways of a concept as edges: each way of a `has_level` edge becomes `lvl:<concept>@<L>#i` with the way's exact rule as its `logic`; ways of kind `misconception` are skipped |

`edge_text(e)` is the one line shown to the model for an edge: `id | wrong rule: … | right rule: …` for a
misconception / error edge, `id | level L way W: …` for a level way, `id | rule: …` for a concept edge.

Every model call goes through `LLM.ask(prompt, step)`. The key of a call is the first 24 hex digits of
SHA-256 of `backend|model|prompt`; if `experiments/llm_cache/<key>.json` exists its reply is returned, otherwise the
prompt is sent (`claude -p --output-format text --model <model>`, up to three attempts, 180 s each) and the prompt and
reply are saved under that key. `step` is `prune` or `label`; the counts per step are reported in the output.

## Stage 2 in code: clauses and start concepts (`traverse.py`)

1. `split_clauses(answer)` removes quote characters, splits at sentence ends and `;` (`_SENTENCE_SPLIT`), takes a
   parenthetical remark of two or more words out as its own piece (`_PAREN`; `(double)` or `(x)` stays where it is),
   splits before `because` / `so` (`_CONNECTIVE`), and strips punctuation from each piece. The result is the list
   `clauses`; the model later sees them as `c1: …`, `c2: …`.
2. `select_start(g, answer, N, log)` builds the candidates: the concepts of G not marked `generic`, plus a generic
   concept when the code text of one of its Stage 1 hits occurs in the answer (`_names_in_code`: a word must stand
   as a whole word, so `int` does not count inside `prints`; a symbol such as `=` may stand anywhere). With at most
   N candidates all are used. Otherwise `bm25_scores(answer, [concept_text(g, c) …])` ranks them, where
   `concept_text` is the concept id with underscores as spaces plus the `edge_text` of its misconception and concept
   edges. Ties go to the concept with more Stage 1 hits, then to the id.
3. `bm25_scores(query, docs)` is plain BM25 with k1 = 1.5 and b = 0.75 over lower-cased tokens (identifiers,
   numbers, and each symbol as its own token):
   score(doc) = Σ over query words w of idf(w) · tf · (k1 + 1) / (tf + k1 · (1 − b + b · len(doc) / avg_len)),
   with idf(w) = ln(1 + (n − df(w) + 0.5) / (df(w) + 0.5)).
4. If there is no start concept the function returns at once with `status: not diagnosable from the graph`.

## Stage 3 in code: the walk (`traverse.py`, `prompts.py`)

State kept across the walk:

| Variable | Meaning |
|---|---|
| `current` | the concepts expanded at this depth (at depth 1, the start concepts) |
| `starts_at` | concept → the depth at which it is read inwards (its misconception edges and level ways) |
| `paths` | the labelled edges the keep step kept, in order |
| `evidence` | every labelled edge with a label other than `not applied`, kept or not |
| `used` | ids of edges on a path (never offered again) |
| `examined` | ids of edges ever offered to the prune step (used by the graph check) |
| `pool` | the concepts uncovered clauses may bring in: the same candidates as the start rule |
| `pre_in` | concept → the sources of its prerequisite edges in G |

The loop is `for depth in range(1, D + 2)`; the last value is the closing round, in which `current` is cut to the
concepts with `starts_at == depth` and nothing new is entered. At each depth, for each concept in `current`:

1. **Edge search (3.1).** If `starts_at[concept] == depth` there are two families, `mis_by_concept[concept]` and
   `ways_by_concept[concept]`. Otherwise there is one family: the edges of `cedges_by_concept[concept]` whose other
   end is in the same piece. Edges in `used`, or already offered at this depth (`offered`), are dropped; the rest
   are sorted primary role first, then by id.
2. **Prune (3.2).** `prompts.PRUNE` is filled with the code, the question, the answer, the concept and one
   `edge_text` line per edge, and asks for at most N of them. `parse_prune` reads every `{edge_id (Score: x)}` in the
   reply, drops ids that are not among the offered edges, keeps the best N and divides by their sum, so the prune
   scores add up to 1. With `prune_tools` set to `bm25` or `sentencebert` the same top N are taken by similarity of
   the answer to each `edge_text` instead of the call.
3. **Label (3.3).** The pruned misconception / error edges of the concept go into one `prompts.LABEL_MIS` call;
   `parse_label_set` reads one line per edge, `edge_id | label | clauses: 2, 4 | confidence: 0.9`, and an edge the
   reply leaves out is `not applied`. A level way gets its own `prompts.LABEL_WAY` call (labels `shown` / anything
   else reads as `not applied`); with `level_v2` a way above L2 gets `prompts.LABEL_WAY_V2` instead (it adds the
   way's `boundary` and `correctness` from the graph and the label `wrong`, which is recorded in `wrong_ways` and
   then read as `not applied`). A concept edge gets its own `prompts.LABEL_CONCEPT` call (`confirmed` / `broken` /
   `not applied`); both replies have three lines, `Label:`, `Clauses:`, `Confidence:`, read by `parse_label`.
   `_clause_ids` turns "2, 4" or "c2 and c4" into clause indices and drops numbers out of range; the confidence is
   clipped to 0..1. A label with no clause is set to `not applied`.
4. **The candidate record.** Each labelled edge becomes
   `{depth, source, edge, target, kind, label, clauses, quote, confidence, prune_score, score, logic, twin_logic}`
   (plus `role` for a misconception edge and `level`, `way` for a level way). `quote` is the text of the named
   clauses joined by `;`, and `score = prune_score × confidence` (0 when not applied). A record whose label is not
   `not applied` is appended to `evidence`.
5. **Keep (3.4).** After all concepts of the depth: an edge reached from both ends counts once, with its higher
   score. `tier(c)` is 0 for a held misconception or a broken edge, 1 for a held error, 2 otherwise. All tier-0
   records are kept; the others are sorted by (tier, −score) and fill what is left of N places. The kept records go
   to `paths` and their ids to `used`.
6. **Next concepts (3.5).** `nxt` collects: the source of each kept held misconception / error; both ends of each
   kept concept edge, and an end not yet in `starts_at` gets `starts_at[end] = depth + 1`; nothing for a level way.
7. **Graph check (3.6 i).** For every concept in `starts_at`: if its depth is still ahead, or one of its concept
   edges inside its piece is not in `examined`, it is added to `pending` and to `nxt`.
8. **Clause coverage (3.6 ii).** `covered_clauses(evidence, clauses, rules_only=True)` maps each clause to the first
   evidence record that names it, skipping level ways. If clauses are uncovered and `depth <= D`, their text is
   scored by BM25 against `concept_text` of the pool concepts not yet in `starts_at` or `nxt`; those with a score
   above 0, at most N, are entered with `starts_at = depth + 1`.
9. **Stop.** No `pending` and every clause covered: `stop_reason = "sufficient"`. No concept in `nxt`:
   `"half_stop"`. Otherwise `current = nxt` and the loop goes on; if it runs out, the reason stays `"max depth"`.

## Stage 4 in code: from labels to faults (`traverse.py`)

1. `held_all` is every record on `paths` labelled `held`. A held error on a concept that also has a held
   misconception is moved to `evidence_errors` (output `error_evidence`); the rest is `held`.
2. `mark_shared_evidence(held)` sorts by score and marks a held misconception `shares_evidence_with` a stronger one
   on the same concept when the two share a clause (`same_words`). Nothing is dropped.
3. `filed_at_dependent(held, pre_in)` handles the same misconception held at two concepts. If the two edges have
   different roles and one is `primary`, the record that is not primary is dropped. Otherwise the record at the
   prerequisite end is dropped, so the fault is filed at the dependent concept.
4. `shadowed(kept, all_held, pre_in, generic)` returns `edge → the edge it is a shadow of`. A held label x is a
   shadow of a kept label y when the clauses of x are all among the clauses of y and one of these holds: it is the
   same misconception and y is `primary` while x is not; x is on a generic concept and y is not; or the concept of x
   is a prerequisite of the concept of y, over any number of prerequisite edges, and the confidence of x is not
   higher. The labels are sorted before testing: generic concepts first, then labels not at their primary concept,
   then by rising confidence and score; a label found to be a shadow is removed before the next is tested, so the
   specific, confident label is the one that stays. Held labels in `evidence` that are not in `held` are then
   tested against what stayed. Shadows are removed from `held` and listed under `shadowed`.
5. `broken` is every record on `paths` labelled `broken`. One that shares a clause with any held misconception gets
   `consequence_of` that edge. `broken_concepts` is the target B of each remaining broken edge `pre:A->B`
   (for a broken parallel edge, the concept from which it was read).

## Stage 5 in code: the root cause (`traverse.py`)

`held_by_concept` maps each concept with a record left in `held` to its misconceptions. For each such concept the
code walks `pre_in` backwards with a stack; whenever a prerequisite reached is in `held_by_concept` or in
`broken_concepts`, it becomes the candidate `best`. Each candidate gets the key
`(number of prerequisites of best in G, −highest confidence of a held misconception on best)`, and the candidate
with the smallest key is `root_cause = {concept, misconception}`. The starting concepts are taken in sorted order
and a later candidate replaces the current one only with a strictly smaller key, so at a complete tie the first one
stays. With nothing held, `root_cause` is `None`.

## Stages 6 and 7 in code: the levels (`traverse.py`)

For each concept that appears in `evidence` (as the source of a record, or as the far end of a concept edge):

1. If `evidence` has a held misconception on it that is not a shadow, kept on a path or not: level `L0`, way
   `misconception`. The record used is the one left in `held` after Stage 4, otherwise the one with the highest score; `rule` is
   the L0 way's text from `level_link_rule`, and `source` is `level_mis_links`, or `held_misconception` with a
   `note` when the graph has no L0 way naming that misconception at that concept. Other held ones are listed in
   `also_held`.
2. Else, if ways are shown and all of them are L0 ways: level `L0` with that way.
3. Else, if ways are shown: the shown way with the highest level that is not L0 (at equal level, the higher score);
   the other shown ways are listed in `also_shown`.
4. Else the concept gets no entry.

With `level_v2`, the shown ways are filtered before these rules: a way above L2 is dropped when its confidence is
not above `level_min_conf`, or when the set of its clauses is contained in `mis_clauses`, the clauses of every held
misconception record in `evidence`. A dropped way goes to `not_counted` with its reason and takes no part in rules
2 and 3.

With `l4_after_l3` and `l4_as_l3`, a shown way whose level in the graph is L4 is copied for the level rule with
`level: "L3"` and `graph_level: "L4"`; the evidence record keeps L4. (`l4_after_l3` without `l4_as_l3` leaves the
L4 ways out of the walk altogether: `Graph(sg, skip_l4=True)`.)

A held error is not a misconception, so rule 1 does not apply to it (with `rule_fixes`: except at the root cause).
`traverse()` still returns its own earlier overall level: `levels[root.concept].level` when there is a root cause,
otherwise the level at index `(count − 1) // 2` of the sorted levels.

**Stages 7 and 8 in code** (`overall_level.py`, `l4_check.py`). `overall_level.finish(diag, sg, sc, tcfg, llm,
reader)` is called by `demo.run` and by the notebook after the walk. It computes `components(diag, sg)` and
`overall_level(levels, mistake_held)` (Stage 7), then `l4_check.check(...)` (Stage 8), and writes into the
diagnosis `overall_level` (the final level), `overall_level_stage7` (the walk's own value) and `overall`
(components, shares, coherence, base level, what decided, the result of the check). In `l4_check.py`:
`l4_ways` (8.1), `check` (8.2 to 8.4; the model is asked with `prompts.LABEL_L4`, or `prompts.TASK_OR_BEYOND` in
the form `clause`), `question_scope` and `new_kinds` (what is new, 8.3), and `summary` (one line for the tables). `python src/overall_level.py
--scenarios <file>` makes the same two steps for stored diagnoses and writes the results table.

Output JSON per scenario (`data/processed/<sid>_diagnosis.json`):

```
scenario, settings{width, depth, prune_tools, model, backend}, clauses, start_concepts,
held_misconceptions[{concept, misconception, kind, quote, score, shares_evidence_with?}],
error_evidence[{concept, error, quote}], shadowed[{concept, misconception, shadow_of, quote, score}],
broken_edges[{edge, quote, score, consequence_of?}], root_cause{concept, misconception},
levels{concept: {level, way, quote, edge, source, rule?, also_held?, also_shown?, note?}}, overall_level,
overall_level_stage7, overall{rule, components, shares, coherent, largest_share, base_level, decided_by, l4_check},
paths, evidence, clause_coverage{clause: edge}, unexplained_clauses, stop_reason, depth_reached,
llm_calls, llm_cache_hits, llm_calls_by_step{prune, label},
level_v2{wrong_ways[{concept, edge, level, way, clauses, quote, confidence}],
         not_counted[{concept, edge, level, way, quote, confidence, reason}]}      (only with the setting level_v2)
```

`unexplained_clauses` uses `covered_clauses` without `rules_only`, so a clause named only by a shown level way
counts as explained there, although it did not count for the stop test.

## What `evaluate.py` writes

`evaluate.py` draws each subgraph: concept nodes (dark blue, generic ones light blue) laid out per connected
piece, prerequisite arrows and dashed parallel edges, the five level squares under each concept, misconception
(red) and error (orange) nodes around each concept, and a side panel listing the misconception and error nodes
per concept. `results/results.md` opens with the summary table (counts, the edges traced, the misconception
node ids) and then lists each scenario with its code, figure, concept nodes, edges with logic, misconception
nodes and level counts. `results/tables/summary.csv` holds the same per-scenario data. The order of every list in the outputs is
fixed (sorted ids), so two runs produce identical files.

## Tests (`pytest -q`, 272 passing: 228 for Stage 1, 27 for Stages 2 to 7, 17 for Stage 8)

- masking keeps length and blanks literals and comments; statement splitting keeps a `for` header whole;
  shell segments are cut correctly;
- every one of the 166 code-visible concepts has must_tag / must_not_tag snippets and passes them; the 7
  code-invisible concepts never tag;
- the matcher stays fast on long inputs (per-regex time limit, best of three runs);
- the S007 subgraph has the expected nodes, edges, misconception edges and levels; 23 small task snippets tag
  the right concepts;
- every gold concept of every scenario in the earlier gold-labelled set (`tests/data/scenarios_gold.json`) is found, and the concept nodes are exactly
  the tagged concepts (no hop, no node the code did not show).

## Pattern changes made in the KG (v3.9.5-reader4)

The KG file is the only place patterns live, so pattern errors were fixed in the KG itself. All 77 changes
(35 corrections of existing patterns, 42 additions) are listed in `kg["reader"]["pattern_fixes_reader4"]` with
the old and new regex, and each touched reader block carries `patterns_fixed_in`. They were found by running all 166 concepts over the test snippets and the 20
scenarios and reading every cross-fire (precision), and by running 581 variant snippets of chapter-1 constructs
and reading every miss (recall). None of them is tied to a scenario.

Precision fixes (a pattern fired where the concept was not present):

| Concept(s) | Error | Fix |
|---|---|---|
| remainder_operator, arithmetic_operators | the shell prompt `%` and prose across a line break tagged the operators | operands must sit on one line; bare `%` operator symbol dropped |
| comparison_operators | redirection `<` `>` on shell lines tagged it | pattern skips lines starting with `%`, `$`, `java`, `javac`; bare symbols dropped |
| command_line_args, black_box_model | `java Average < data.txt` counted `<` as an argument | argument may not start with `<`, `>`, `\|` |
| overflow | identical to integer_constants, so naming `Integer.MAX_VALUE` was "overflow" | needs arithmetic on the constant (`MAX_VALUE + 1`, `-MIN_VALUE`, `Math.abs(MIN_VALUE)`) |
| widening_conversion, type_conversion | `0.1 + 0.2` matched as int `1 + 0.2` | int literal may not be the fraction digits of a double |
| program_layout | one `if … ; else …;` or one `case …: …; break;` counted as two statements on a line | else / case / default lines skipped |
| compile_time_error | a continuation line ending in `+` or `,` was a "missing semicolon" | lines ending in an operator or comma not flagged |
| while_loop | the `while (c);` tail of a do-while tagged a while loop | that tail excluded |
| array_compared (x2), array_printed_regex, flag_set_in_loop, loop_variable, uninitialized_read_regex | unbounded `[\s\S]*?` gaps, quadratic on long inputs | bounded to 800 (2000) characters, same convention as integer_division |

Recall additions (the concept was present and no pattern fired), 42 new patterns or signals, for example:
`System.err.print` / `println` for print and println, `.format(` for formatted_output, brace-less `do`, `if`
inside `if` and loop inside loop without braces, while-loop array traversal, `s += "text"` for
string_concatenation, `String.valueOf` / `Integer.toString` for string_conversion, `\r` `\f` and unicode
escapes, `(int)` on a char and `++` on a char for char_arithmetic, a lower-case class name for
naming_convention, arithmetic on the literal `2147483647` for overflow, `Long.MAX_VALUE`, tolerance
comparisons for floating_point_precision, an `int_into_double` signal for widening_conversion and
type_conversion, `Integer.parseInt(` and `* 1.0` for type_conversion, `StdRandom` calls, library calls such as
`Math.max(` for method_call, the String API for api, Scanner reads for standard_input, output redirection
`> file` for standard_output, `args.length` for command_line_args, a type-mismatch literal and `=` in a
condition for compile_time_error, negative indices for run_time_error, parenthesised sums before `*` for
operator_precedence, array transpose for matrix_operations, `a[i]++` for frequency_counting, `!a && !b` for
de_morgan, and a `file_name_mismatch_regex` signal on class_declaration.
