"""Fixed paragraphs of the run pages written by level_page.py (the sources of each step, as on the earlier pages)."""

TEXT = {'where1': '**Where this step comes from**\n'
           '\n'
           '- Each concept is levelled on its own. Jin et al. 2019, IJSE, p. 1325: “some researchers identify multiple progress variables of an LP, '
           'with each progress variable elaborating the development in one dimension of the LP”. Here each component is one progress variable.\n'
           '- The whole answer is one unit of evidence. Jin, Lima & Wang 2025, EM:IP, p. 5: multi-part answers “were combined into a single response '
           'to allow for a comprehensive analysis of student reasoning”.\n'
           '- Which concepts count (non-generic concepts with a level, plus any concept where a real mistake is held) is the rule of the LP test '
           'instructions.',
 'where2': '**Where this step comes from**\n'
           '\n'
           '- Levels are read from indicators (the ways), not from one overall impression. Jin, Lima & Wang 2025, EM:IP, p. 2: “Analytic rubrics '
           'specify indicators to be detected from students’ responses”; analytic scoring “often results in greater details and precision”. P. 5: '
           '“analytical rubrics that contain item-specific indicators for each LP level”.\n'
           '- Rule (a). Lister et al. 2006, p. 2: a prestructural response manifests “a significant misconception of programming”. Also Teague & '
           'Lister 2014, p. 1, and ProgMiscon (Chiodini et al. 2021), p. 2.\n'
           '- Rule (b). Pea 1986, p. 2; Teague & Lister 2014, p. 1 (“cannot trace code”).\n'
           '- Rule (c). Lister et al. 2006, p. 2 (the SOLO levels build on each other); Jin, Lima & Wang 2025, p. 6 (an answer is scored at the '
           'level whose indicator it shows).\n'
           '- No way shown, no level. Workbook boundary: “a bare correct output is not levelled”.\n'
           '- The levels, their ways and their indicators are fixed before any student answer is read (Jin et al. 2019, p. 6). They are the SOLO '
           'levels for code (Lister et al. 2006) matched to the neo-Piagetian stages (Lister 2011; Teague & Lister 2014).\n'
           "- The confidence limit of 0.60 for ways above L2 is this project's own rule; it has no source in the literature.",
 'where3': '**Where this step comes from**\n'
           '\n'
           "- **This step is this project's own; none of the papers states it.** It takes rule (a) of step 2, which the sources give for one concept "
           '(Lister et al. 2006, p. 2: “a significant misconception of programming”), and applies it to the whole answer.\n'
           '- The papers by Jin et al. would go a different way here: when the parts of an answer sit at levels far apart, Jin et al. 2019, p. 1337, '
           'say “we cannot make any inferences about the students’ levels”. That is why the count of step 4 and the coherence check of step 5 are '
           'always shown beside the L0.',
 'where4': '**Where this step comes from**\n'
           '\n'
           '- Shares and the largest share. Jin et al. 2019, IJSE, pp. 1338–1339, Table 4, reports level classification probabilities per student, '
           "for example Student 210: L2 .68, L3 .32 (the level with the largest share is the student's level), and Student 220: L1 .50, L2 .50, "
           'described as “rely on Level 1 and Level 2 reasoning”.\n'
           '- The tie rule (the lower level) is an adaptation of the LP test instructions: Jin et al. report Student 220 at both levels; one number '
           'is needed here, so the lower is taken.\n'
           '- Adapted from Jin et al.: they apply this across many items and students with a partial credit model (Jin et al. 2017, JRST, pp. '
           '862–863: “we used the resulting person proficiencies from the item response model analysis”); here it is applied across the components '
           'of one answer with simple shares.',
 'where5': '**Where this step comes from**\n'
           '\n'
           '- Why the check is made. Jin et al. 2019, p. 1337: “Most students in our study provided responses at different levels for different '
           'assessment items”, so one level can hide real differences.\n'
           '- Adjacent levels are coherent. Jin et al. 2019, p. 1338: “each student produced responses at adjacent levels, suggesting that those '
           'students’ ideas are coherent to a certain degree”.\n'
           '- Far apart, no inference. Jin et al. 2019, p. 1337: “If the result shows evidence of ‘knowledge-in-pieces’ (e.g. probabilities of '
           'responses at different levels are about the same) … we cannot make any inferences about the students’ levels”.',
 'step1_intro': 'Stage 1 read the program and found 12 concepts in it. Not all of them count for the overall level. A concept is taken as a '
                '**component** when two things hold:\n'
                '\n'
                '- it is not a *generic* concept (one that almost every Java program has, such as `statement`), unless a real mistake is held on '
                'it;\n'
                "- the student's answer shows something about it, so that it has a level.",
 'caption': '*The concepts of this program and the links between them, after the run. A coloured concept has a level (red L0, orange L1, yellow L2, '
            'light green L3, green L4); a grey concept was found in the code but the answer shows nothing about it. A thick black outline marks the '
            'root cause, and a diamond is a wrong rule the student holds. The picture also colours generic concepts that have a level; the table '
            'above says which of them are counted.*',
 'step2_intro': 'Each component gets its level by the first of these rules that fits:\n'
                '\n'
                '- **(a)** a wrong rule (misconception) is held on the concept: **L0**, whatever else is shown;\n'
                '- **(b)** only L0 ways are shown (everyday reading, inconsistent trace): **L0**;\n'
                '- **(c)** otherwise the **highest** level at which a way is shown. One shown way is enough, because the levels build on each '
                'other.\n'
                '\n'
                "A way above L2 is counted only when the model's confidence is above 0.60 and it does not rest only on the words of a held mistake.",
 'step3_intro': "A real mistake is a wrong rule (misconception) or a broken rule (error) that the student's own words show, after the same mistake "
                'found at two concepts has been counted once. If there is one, the walk also names the concept where the mistake starts, the **root '
                'cause**: among the concepts with a mistake, the one furthest back along the prerequisite links.',
 'levels_after': "A level is never asked from the model directly. For each concept the model only says which *ways* of showing a level the student's "
                 'words show (for example "output prediction", which sits at L2) and which wrong rules the student holds. The level is then read off '
                 'by fixed rules.',
 'sources': 'The quotations and page numbers on this page are those given in the LP test instructions for these scenarios; they were not checked '
            'again against the papers here.\n'
            '\n'
            '- Jin et al. 2019, *IJSE* (pp. 1325, 1337 to 1339, Table 4): progress variables, levels differing across items, coherence, level '
            'shares.\n'
            '- Jin, Lima & Wang 2025, *EM:IP* (pp. 2, 5, 6): analytic rubrics, indicators for each level, one response as the unit.\n'
            '- Jin et al. 2017, *JRST* (pp. 862 to 863): the partial credit model, the full method for many students and items.\n'
            '- Lister et al. 2006 (p. 2): the SOLO levels for code; Lister 2011 and Teague & Lister 2014 (p. 1): the neo-Piagetian stages.\n'
            '- Pea 1986 (p. 2); ProgMiscon, Chiodini et al. 2021 (p. 2): misconceptions.\n'
            '- Where the sources disagree: Jimoyiannis (2011) codes some misconception-driven answers at L1 to L2, not L0, and modifying given code '
            'as L3, not L4 (also Vrachnos & Jimoyiannis 2017).\n'
            '\n'
            'The rule and how it was made are in the [folder README](../../README.md).',
 'intro': 'This page explains, with the numbers of this run, how one overall level was worked out for this answer. Every step of the run itself '
          "(what the graph offered, the model's replies, all labels, all figures) is in the notebook [`LP16.ipynb`](LP16.ipynb) and in "
          '`report.html`.'}
