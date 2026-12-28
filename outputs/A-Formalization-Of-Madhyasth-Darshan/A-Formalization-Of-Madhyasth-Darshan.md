# A Formalization of *Madhyasth Darshan*

*Nature, the person and society as one network of changes*

**Author:** [AnalyticMadhyasthDarshan.org](https://github.com/raghavamohan/AnalyticMadhyasthDarshan) — a group of people studying Madhyasth Darshan philosophy. Source repository: [raghavamohan/AnalyticMadhyasthDarshan](https://github.com/raghavamohan/AnalyticMadhyasthDarshan).

**Edited on:** December 29, 2026, 5:04 AM IST

**Status:** Working draft, outside the study catalogue.

**Basis:** MVD, SB, JV and KD were read in full. MSM was read in full in the Hindi, from machine-read text of the scan. AVD, JVD, AA and the Hindi glossary (PS) were consulted for particular passages. The Hindi page itself was checked for every page cited from KD, AA, MSM and PS, for SB, pp. 275–276, which the PDF has only in Hindi, and for a few marked passages of the other texts. MVD, SB, JV, AVD and JVD are cited by PDF page; KD, AA, MSM and PS by printed page. KD and AA are quoted from working English translations that are still under review. Translations from MSM, PS and SB, pp. 275–276, are this book's own. The model is a reconstruction, and it still awaits review by someone who knows the Hindi texts.

## About this book

*Madhyasth Darshan* gives one account of nature, from the smallest atom to a society that lasts. This book puts the account into an exact form, so that one can work out what follows from it, what does not, and what has to be assumed. The form is a list of changes. Each line of the list says what goes in and what comes out.

| Part | What it does |
|---|---|
| I. Finding a form | Tells which forms were tried, which was chosen and why, where category theory and topos theory fit, what formalizing helped with, and what comes later |
| II. The base | Sets out what all later parts use |
| III. Matter and life | From two particles meeting to a dead plant becoming soil |
| IV. Exchange and value | Work, goods, fair exchange, prosperity, and what the accounts leave out |
| V. *Jeevan* | Completion, what *jeevan* takes in and what it opens, and what could show it from outside |
| VI. The person | The line of faculties, where justice, *dharma* and truth belong, and acting on a partial view |
| VII. Society | Two people, the family, the tens, one society, and how it is kept up |
| VIII. The whole | The parts joined into one round, in order at every level |
| IX. Taking stock | The sciences, what holds and what does not fit, the questions for the texts, and the studies in this collection |

Parts III to VIII each open with what the texts say, what the part shows, and what formalizing added. The symbols, the proofs, the checks by program and the points of translation are in the appendices, and the text can be read without them.

**Signs.** §12 is a chapter and §12.3 a section. B.12 is a proof in Appendix B. The number of a change belongs to the list of the part in which it stands.

**Where to begin.** Part I can be read by itself. A reader who knows the texts may want to go from there to chapter 37, which puts 37 questions to them, and to chapter 36, which lists what was found to hold and what was not.

## Contents

**Part I. Finding a form**

- [1. The book in brief](#1-the-book-in-brief)
- [2. What the texts ask of a formalization](#2-what-the-texts-ask-of-a-formalization)
- [3. The routes that were examined](#3-the-routes-that-were-examined)
- [4. What was chosen, and why](#4-what-was-chosen-and-why)
- [5. Where category theory and topos theory fit](#5-where-category-theory-and-topos-theory-fit)
- [6. What formalizing helped with](#6-what-formalizing-helped-with)
- [7. What comes later](#7-what-comes-later)

**Part II. The base**

- [8. Units, changes and the ground](#8-units-changes-and-the-ground)
- [9. Order, and how the orders build up](#9-order-and-how-the-orders-build-up)

**Part III. Matter and life**

- [10. The list of twenty-one changes](#10-the-list-of-twenty-one-changes)
- [11. What is kept, and what is copied](#11-what-is-kept-and-what-is-copied)
- [12. The first cycle](#12-the-first-cycle)
- [13. Growth, decay and fertility](#13-growth-decay-and-fertility)
- [14. Order in matter and life](#14-order-in-matter-and-life)

**Part IV. Exchange and value**

- [15. Goods, work and exchange](#15-goods-work-and-exchange)
- [16. What an even exchange does](#16-what-an-even-exchange-does)
- [17. Where the measure comes from](#17-where-the-measure-comes-from)
- [18. Profit and prosperity](#18-profit-and-prosperity)
- [19. The village](#19-the-village)
- [20. Where the measure stops](#20-where-the-measure-stops)

**Part V. *Jeevan***

- [21. Completion](#21-completion)
- [22. What *jeevan* takes in and opens](#22-what-jeevan-takes-in-and-opens)
- [23. What follows for acting and knowing](#23-what-follows-for-acting-and-knowing)
- [24. What could be found from outside](#24-what-could-be-found-from-outside)
- [25. Opening more than one takes in](#25-opening-more-than-one-takes-in)
- [26. *Jeevan* and the sciences](#26-jeevan-and-the-sciences)

**Part VI. The person**

- [27. The line inside a person](#27-the-line-inside-a-person)
- [28. Rest, sight and knowledge](#28-rest-sight-and-knowledge)

**Part VII. Society**

- [29. Two people](#29-two-people)
- [30. The family and the tens](#30-the-family-and-the-tens)
- [31. One society](#31-one-society)
- [32. From one generation to the next, and how many](#32-from-one-generation-to-the-next-and-how-many)

**Part VIII. The whole**

- [33. The parts joined](#33-the-parts-joined)
- [34. One whole, at every level](#34-one-whole-at-every-level)

**Part IX. Taking stock**

- [35. The sciences](#35-the-sciences)
- [36. What holds, what needs a premise, what does not fit](#36-what-holds-what-needs-a-premise-what-does-not-fit)
- [37. Thirty-seven questions for the texts](#37-thirty-seven-questions-for-the-texts)
- [38. How it fits the studies in this collection](#38-how-it-fits-the-studies-in-this-collection)

**Appendices**

- [Appendix A. Symbols](#appendix-a-symbols)
- [Appendix B. Proofs](#appendix-b-proofs)
- [Appendix C. Checks by program](#appendix-c-checks-by-program)
- [Appendix D. Points of translation](#appendix-d-points-of-translation)
- [References](#references)

# Part I. Finding a form

## 1. The book in brief

- **What was looked for.** A form in which the darshan's statements can be set down so exactly that one can work out what follows from them, what does not, and what has to be assumed. No such form can show that the statements are true (§2).
- **What was tried.** Seven routes: the State-Dynamic Model that this collection already has, groups, orders and laws of motion, the rewriting of networks, an existing proposal in topos theory, category theory, and reaction networks (§3).
- **What was chosen.** A reaction network over a constant ground: a list of kinds of unit and a list of changes, each saying what goes in and what comes out. The texts speak of nature in this way themselves. Rounds and steps without return stand side by side in it, and whether something can last can be worked out (§4).
- **Where category theory and topos theory fit.** They are languages, and the list is the content. The list says what can happen. Category theory says how changes and parts join. Topos theory says what holds, and from where it can be seen. If every step could be undone, neither would be needed. It is the step with no way back that calls for both (§5).
- **What formalizing helped with.** It turned general words into tests, showed what follows from what, told premises from results, brought together passages that seem to disagree, found what the texts leave open, gave results that nobody had looked for, and showed where accounts and balances fall silent (§6).
- **What comes later.** First a review by someone who knows the Hindi texts, then one list for all the parts, an exact map between parts and whole, and the layer of views (§7).

What the parts show, in a line or two each:

- ***Matter and life* (Part III).** Finite matter in unending activity has to go round. Matter can be in order by itself, and life only if it gives back what it takes.
- ***Goods* (Part IV).** Exchange can bring everyone what they need without profit. The accounts cannot tell a gift from a theft.
- ***Jeevan* (Part V).** It can act without altering itself or giving up energy, because it settles which of several possible changes takes place. For the same reason no balance can show it. §24.4 compares an animal, a deluded human being and an AI agent.
- ***The person* (Part VI).** Justice, *dharma* and truth each show where one faculty leads and are held only at the next one in. Effort rests when what leads no longer changes.
- ***Society* (Part VII).** Lasting without force brings the four marks of an ordered society in part. On two premises, counting on them for good needs realised people.
- ***The whole* (Part VIII).** The parts join into one round if a day's work makes more than two days' upkeep. Nature is stable without people, but with them it needs awakened ones.

## 2. What the texts ask of a formalization

### 2.1 Claims with a definite structure

A formalization should be chosen by what the texts claim. Ten of their claims have a definite structure.

| Claim | Where | What it asks of the mathematics |
|---|---|---|
| There is one ground, the same everywhere. It is not a unit and does not change. | MVD, pp. 34, 75; JV, p. 31 | A constant, kept apart from everything that is counted |
| Nothing is created or destroyed. | SB, p. 113; JV, p. 125 | Every change must balance |
| Units combine in definite proportions, and the result has a conduct of its own. | MVD, p. 42 | Whole numbers of units turning into a new kind |
| Some changes go round and return. | SB, pp. 52, 77, 261; AA, p. 15 | Cycles |
| Some changes never return, and the line they cross has no width. | JVD, p. 114; KD, p. 63; PS, p. 203; SB, p. 92; AVD, p. 140 | One-way steps with nothing in between |
| A disturbed unit returns to its natural state, and the disturbance leaves no trace. | SB, p. 90; MSM, p. 126 | Many states leading to one |
| Effort, motion and result each arise from the other two. | MVD, p. 105; SB, p. 58 | A relation among three things |
| Units of one kind are alike, and so are all *jeevans*. | KD, p. 108; JV, p. 34; MSM, p. 37 | Exchanging two alike units changes nothing |
| Exchange is to be free of profit and loss, and evaluation can go wrong. | MVD, p. 269; SB, p. 146 | Rates of exchange and a common measure |
| *Jeevan* guides the body, and its own constitution stays as it was. | SB, p. 55; MVD, p. 84 | A part that decides which changes happen and is not used up |

Three passages give the overall shape. The first names the biological-plane cycle, the delusion-plane cycle, the deific-plane cycle and release from planes (SB, p. 52). The word for cycle, *chakra*, stands in the Hindi for each of the three and is missing from the English. The second says that all activities either recur after a definite period or arrive at result and change, problem and resolution (MSM, p. 173). The third shows that the difference is meant. The darshan's word for a one-way step is *sankraman*, transition, which means "there not being any possibility of reverting to its preceding state" (JVD, p. 114; so also KD, p. 63). A search of the Hindi of SB, MVD, AVD and JVD found some forty-five uses of the word, and none is of a change that comes back. The passage from the material order to the biological is said not to be one, because the biological order changes back (SB, p. 77). Recurrence and one-way arrival are both basic here. A formalization that can express only one of them loses half of the account.

### 2.2 The ideas that have to be kept

Behind these claims stand the ideas on which the whole philosophy rests. A form that loses one of them is not a formalization of this darshan. The table says what each of them asks for. Chapter 6 tells what became of them.

| Idea | What a form has to be able to say |
|---|---|
| *Jeevan* is complete, and its capacity does not run out (SB, pp. 55, 80) | How something can act without end and be no less for it |
| It influences matter without being altered by it (SB, p. 80; JVD, p. 114) | How a thing can decide what happens without pushing and without being pushed |
| Knowledge is of coexistence, of *jeevan* and of humane conduct (MVD, p. 260) | What each of the three is needed for |
| Knowledge is more than information (MVD, p. 291; AVD, p. 160) | Where each of the two has its place, and how the one turns into the other |
| Effort, motion and result (MVD, p. 105) | How any two bring about the third, and how each comes to completion |
| Law, regulation and balance in nature; justice, *dharma* and truth in human beings (MVD, p. 174) | That these are one order, met in two ways |
| The faculties that justice, *dharma* and truth need (MVD, pp. 282–284; PS, p. 88) | Where in a person each belongs, although not directly |
| Form, property, essential nature and *dharma*, and the seeing of them (PS, p. 91) | How much of a unit each faculty can see, and what comes of seeing only a part |
| The five strengths and the forces of physics (SB, pp. 84–85) | What the five pairs have in common, so that the pairing is more than a list of names |
| Units build larger and larger units, up to societies (SB, p. 13; MSM, p. 148) | What stays the same at every size |
| Resolution, prosperity, trust and coexistence mark the societies that last (AA, p. 98) | Which of the four come with lasting, and which need more |
| A lasting society needs realisation (KD, p. 72; AVD, p. 171) | From what this follows |
| Nature itself needs awakened societies (AA, p. 85; MVD, p. 68) | In what sense, and from what this follows |
| One whole, in order from top to bottom and at every level (SB, p. 13; KD, p. 104) | What it is for a whole to be in order, and how one level bears on the next |

### 2.3 The limit

The texts also set a limit on the whole undertaking. Mathematics is "more than the eyes and less than understanding" (SB, p. 87; so also KD, p. 132, and AVD, p. 140), and the pervasive ground cannot be fixed by plus and minus (MSM, p. 214). A model can state how the darshan's claims fit together, what follows from them and what does not. It cannot show what it is to know or to be happy, and it cannot prove the claims true.

## 3. The routes that were examined

Each route was tried on the ten claims of §2.1. The question was always the same two-sided one: what can be said in this form, and what would have to be left out or put in?

### 3.1 The State-Dynamic Model

The study [*From Unit Activity to Human Orderliness*](../../Studies/A-State-Dynamic-Model-Of-Coexistence/A-State-Dynamic-Model-Of-Coexistence.md) already writes the darshan as a process: units and their states, what takes place among them, and what comes of it. It is the fullest reconstruction in the collection, and its distinctions are kept here. The ground stands apart from units. Body and *jeevan* are two units that act together and not a third. An act is one thing and its later evaluation another. The study says plainly that it supplies no differential equations, probabilities or proofs (Appendix A.1 there). What was looked for beside it is a small core in which statements can be proved or refuted.

### 3.2 Groups

A group is a collection of steps that can be done one after another, and in which every step has an undoing step. The turns of a wheel are the usual example. Several things in the texts suggest it. Units of one kind are alike (KD, p. 108; JV, p. 34), exchange is to leave neither side with a gain (MVD, p. 269), and the planes are cycles (SB, p. 52). The strongest suggestion is the passage in which effort, motion and result each come from the other two (MVD, p. 105). Hamilton's three units [multiply by the same rule](https://en.wikipedia.org/wiki/Quaternion_group). But under such a rule effort repeated twice, or at most four times, would amount to nothing, and the texts say that it adds up: a boulder breaks through "the cumulative effect of all preceding strikes" (JV, p. 106). What remains is a relation in which any two of the three settle the third, as voltage and current settle resistance.

Two claims at the centre of the darshan rule a group out as the base. The first is completion. *Sankraman* means a step with no way back, and in a group every step has one. The second is regulation. When a disturbed unit has come back to its natural motion, the reference and effect of the disturbance are wiped out (MSM, p. 126). Two units disturbed in different ways end in the same state, and nothing in that state tells which was which (B.1). It may be replied that a deeper law could still be reversible, as physics supposes for heat. A closed and finite system under such a law [sooner or later comes back](https://arxiv.org/pdf/0809.1304), as nearly as one likes, to where it once was. Completion would then be hard to reverse and not beyond reversal, which is a different claim from the one that the texts make.

Groups keep a place where something goes round, where units are alike, and in even exchange. They are one tool among several and not the base.

### 3.3 Orders, machines and laws of motion

An order of before and after can say that the complete atom comes after the unfinished one. It has no cycles. A machine with finitely many states has cycles, one-way steps and regulation, but it does not count units, so neither definite proportion nor the using up of things can be said in it. A law of motion, as in physics, counts and predicts. It needs rates and forces, which the texts do not give. Under a smooth law, moreover, a unit approaches a final state without reaching it in a finite time, whereas the texts make completion instant (MVD, p. 91), across a line that "does not have any length, width or thickness" (AVD, p. 140).

### 3.4 The rewriting of networks

In Stephen Wolfram's programme the world is a network that simple rules rewrite step by step. The [technical note](../../Studies/A-State-Dynamic-Model-Of-Coexistence/Technical-Note-Wolfram-Computational-Universe-And-EMR.md) on it asked whether effort, motion and result can be written as one such step. Its answer is a qualified yes. They can, as a way of running events on a computer, if the three are taken as sides of one event and not as three stages. The programme looks for one basic rule from which everything comes. The texts give no such rule, and if rules are drawn up from the texts, the list of changes is there again. What rewriting has in addition is arrangement, since it sees who is joined to whom. That may be needed later (§7).

### 3.5 A proposal in topos theory

A formal proposal for the darshan already exists. Balmukund Meena's [*Minimal Decidable Site for the Madhyasth–Darshan Classifying Topos*](https://doi.org/10.5281/zenodo.16786431) (2025) sets out a vocabulary of 26 predicates and one flag, and builds from it a topos, a world of sets with a logic of its own. In it each of the five faculties has an operator. Two of its ideas are a real gain. What can be said to hold may depend on where one stands, and "not yet shown" is not the same as "shown to be false". Both are kept here (§5.3).

It cannot serve as the base, for three reasons that the [technical note](../../Studies/A-State-Dynamic-Model-Of-Coexistence/Technical-Note-MD-TOPOS-And-The-State-Dynamic-Model.md) on it sets out more fully. It knows only one sort of thing, so that units, relationships, acts and evidence cannot be told apart. A step that is said to add nothing to the theory does add a condition. And it has no list of what can turn into what. It can say that something is at a certain stage, but not how it gets there, what this uses up, or whether it can last.

### 3.6 Category theory

Category theory is the mathematics of joining. Its arrows can be put end to end, and whole descriptions can be carried over into one another. Two earlier studies in this collection were written in it or took it as their model. They were merged in July 2026 and withdrawn in August. The [research note on physics](../../Studies/The-Ontology-of-Coexistence/Research-Note-Physics-Of-Satta-Unit-Interaction.md) beside the Ontology study says where the difficulty lies (§14.2 there). Before units can be treated as objects and their interactions as arrows, someone has to say which arrows are admitted and how they combine, and the texts do not say it. The point is well taken, and it says what was missing. A list of changes, drawn up from the texts, settles both (§5.2).

### 3.7 Reaction networks

The last route comes from chemistry. A reaction network is a list of kinds and a list of changes, and each change says how many units of which kinds go in and how many of which kinds come out. The equations of chemistry are the [familiar case](https://arxiv.org/pdf/1805.10371). In computer science the same structure is known as a [Petri net](https://arxiv.org/html/q-bio/0608019v2) and is used for any events that need some things and yield others. Nothing in it has to be chemical. A seed, a day's work and a child who is brought to understanding can stand in the list as well as a molecule can.

This is the route that was found apt. It can state all ten claims, and what it asks for is what the texts offer in plenty: which units, in what proportions, become which others.

## 4. What was chosen, and why

### 4.1 A first list to read

A small garden shows how such a list is read. It has soil, seeds, plants and dead matter, all counted in measures of one size, and it has one more kind that comes in at the end. The example is made up. §10.2 puts what the texts say in its place.

| No. | Change | What goes in | What comes out |
|---|---|---|---|
| 1 | Growing | One seed, two measures of soil | One plant |
| 2 | Seeding | One plant | Two seeds, one measure of dead matter |
| 3 | Dying | One seed | One measure of dead matter |
| 4 | Rotting | One measure of dead matter | One measure of soil |
| 5 | Completion | One measure of soil | One complete atom |

Five things can be read off.

- **Nothing is lost.** A plant counts as three measures and everything else as one. Each line then has as much on the right as on the left.
- **There is a round.** One seed grows, the plant gives two seeds, one of the two dies, and both measures of dead matter rot. Everything is now as it was at the start.
- **The round needs all of its lines.** Without rotting, every plant that grows takes two measures of soil that never come back. A garden with ten measures of soil can then grow five plants and no more, however long it waits.
- **Some steps have no way back.** No line turns a complete atom into anything else, so it has left the round for good. A loss can be as final. When the last seed and the last plant are gone, no line brings one back. The list shows that both steps are final. It does not show that the first is a completion and the second a loss. That has to be said by the texts.
- **Whether it can last can be worked out.** Lines 1 to 4 can go on for ever if rotting happens twice as often as each of the others. Line 5 cannot go on for ever in a garden of fixed size, because each time it takes a measure out of the round.

These are the questions of the whole book in small. What is kept? What goes round? Which steps are final? What can last, and what does it need for that?

### 4.2 The choice

The darshan is formalized here as **a network of changes over a constant ground**. The table compares the forms by what they can express.

| Form | Cycles | One-way steps | Definite proportions | Regulation | What it would have to add |
|---|---|---|---|---|---|
| Group | Yes | No | Only with negative amounts | No | An undoing step for every change |
| Order of before and after | No | Yes | No | No | Nothing, but it says too little |
| Machine with finitely many states | Yes | Yes | No | Yes | Nothing, but it does not count units |
| Law of motion | Yes | Only in the limit | Yes | Only in the limit | Rates and forces, which the texts do not give |
| Rewriting of networks | Yes | Yes | Yes | Yes | A basic rule from which everything comes |
| Reaction network over a constant ground | Yes | Yes | Yes | Yes | A list of changes, to be drawn up from the texts |

Category theory and topos theory are not in the table, because they are not rivals of these forms. They are languages in which any of them can be written (§5).

### 4.3 Five reasons

1. **It has the form of the texts' own statements.** Units combine "in a specific proportion" (MVD, p. 42), plants become soil and soil plants, families give and take. Each of these says what goes in and what comes out.
2. **Rounds and one-way steps stand side by side,** and neither has to be assumed. Which kinds go round, and where there is no way back, follows from the list.
3. **Lasting becomes a question that can be worked out.** Can all the changes go on together without anything running down? This is what the texts call balance, and for any list it can be answered by calculation.
4. **Nothing has to be measured first.** The list can be examined as it stands. If someone later finds out how fast a change goes, the same list becomes an ordinary law of motion.
5. **The mathematics is ready.** Chemistry, computer science and the [study of living systems](https://arxiv.org/abs/q-bio/0501016) have worked it out for purposes of their own.

### 4.4 What it cannot do

It does not see arrangement. A situation says how many units there are and not how they are placed, so form is caught only as far as the names of the kinds catch it. It does not produce its own list, which has to be drawn from the texts passage by passage. And it does not say what it is to know or to be satisfied. The levels of *jeevan* enter it as names of conditions, and what such a condition is like from within stays outside.

### 4.5 What would change it

If a passage were found that states a general rule for combining any two activities together with their undoing, a group might do after all. If one were found that gives a return from constitutional completeness, the list could take it in, but the order of the planes would fall (§8.1). Neither was found in the texts read for this work.

## 5. Where category theory and topos theory fit

### 5.1 Three questions

The list answers one question: what can happen? Two others are left. How do changes join into courses, and parts into wholes? And what holds, seen from where? The first of these is the subject of category theory, and the second of topos theory.

| Question | Where the answer comes from | What it covers in the darshan |
|---|---|---|
| What can happen? | The list of changes, drawn from the texts | Which units turn into which, in what proportion, and whether there is a way back |
| How does it join? | Category theory | Acts one after another; persons in a family, families in a village, four orders on one earth |
| What holds, and from where can it be seen? | Topos theory | What is so from some stage onwards; what each faculty, each person and each council has in view |

![Three panels stand side by side on one ground. The first shows what can happen: a round of changes and a step with no way back. The second shows how it joins: persons in a family, families in a village. The third shows what holds and from where: five levels, with not yet below a line and from here on above it.](layers.svg)

*Three questions over one ground. The list gives the content. The other two say how it is joined and from where it is seen.*

### 5.2 How things join

**Courses.** A course is a run of changes, each of them possible when its turn comes. Courses can be put end to end, and doing nothing is a course too. What goes on here can go on while something else goes on there (B.2). Arrows that join in this way make up a [category](https://plato.stanford.edu/entries/category-theory/). The one thing that a category does not promise is an undoing for every arrow, and so it suits this darshan. Where things go round there is a way back, and where there is a *sankraman* there is none. That a list of changes gives rise to such a category [has been known since about 1990](https://arxiv.org/abs/1808.05415).

**Wholes.** What one part gives out, another can take in, and there is a worked-out theory of how such [open networks are joined](https://arxiv.org/abs/1704.02051). In the model, parts are joined at the kinds that they share. If three are joined, it makes no difference which two are joined first (B.12). This is why one and the same test of order can be put to a person, a family, a village and the earth (§34.1).

**What carries over and what does not.** What a whole can *keep up* can be worked out from what each part can keep up, together with what it gives and takes. What a whole can *reach* cannot. Let one part turn *a* into *s* and *t* into *b*, and let another turn *s* into *t*. Neither gets from *a* to *b*, nor does the one followed by the other. Together they do, because things pass to and fro between them (B.12). The theory of joined networks [finds the same](https://arxiv.org/abs/1808.05415). A family or a village can bring about what none of its members could, even one after another.

### 5.3 What holds, and from where

**Lasting statements.** Put the conditions of a thing in the order of what can lead to what. Call a statement *lasting* if, once it holds, it goes on holding whatever happens. "This atom is complete" is one, and so is "this person has understood justice". Such statements can be joined by *and* and *or*, but their *not* is peculiar. To say lastingly that something does not hold is to say that it never will. Between "it holds" and "never" there is room for "not yet". On a scale of five levels, such as the levels of awakening in §27.1, a lasting statement can hold from any one of the five onwards or never. That makes six answers in place of two (B.6).

The texts speak in this way. A lack has no existence of its own (MSM, p. 127), so what is not yet there is not a second thing beside what is. And there is "equal potential in all humans" to understand (JV, p. 34), so of no one is "never" said.

A logic of this kind is at home in topos theory. A topos is, roughly, a world of sets with a logic of its own, and one sort of topos consists of sets that [vary from stage to stage](https://arxiv.org/abs/1012.5647). The changes that a person can open rightly make up a set of this sort, since it grows with the level (§25.2).

**Views that have to fit.** The other root of topos theory is [gluing](https://en.wikipedia.org/wiki/Sheaf_%28mathematics%29). Each faculty, each person and each council sees only a part. When do partial views that agree wherever they meet come from one view of the whole? If the links between those who see have no loop, agreement link by link is always enough. If there is a loop, it need not be (B.13). For tables of data this is an [established theorem](https://arxiv.org/abs/2012.12126). The faculties of a person stand in a line, and the councils of ten within ten form a tree. The relationships of a society are full of loops, and there something common to all is needed (§31.1).

### 5.4 What ties the three together

One result joins the list, the category and the topos. Suppose that every step had a way back. The net effects of all courses would then form a group (B.2). A lasting statement would hold always or never, "not yet" would have no place, and ordinary yes-or-no logic would do. Conversely, as soon as one step has no way back, there is a statement that holds from there on and not before (B.6). Topos theory has this as a [general theorem](https://ncatlab.org/nlab/show/Boolean+topos). Completion is therefore more than one claim among others. The step without return is the reason why the darshan needs a wider mathematics than groups and yes-or-no logic.

The same result gives an exact meaning to a plane. Two conditions lie on one plane exactly when no lasting statement holds in one of them and not in the other. What goes round leaves no lasting mark. What is completed does.

### 5.5 The garden seen in all three ways

The garden of §4.1 shows the three side by side.

**What can happen** is the table with its five lines.

**How it joins.** "Grow, then give seeds" is one course put together from two. A second garden next to the first runs its own courses at the same time, and neither gets in the other's way. Now let the two share their soil. If more rots in the first than it takes up again, the second can live on the difference for as long as that goes on. Whether both can last together is settled by what each gives to the shared soil and takes from it. What goes on inside either of them does not have to be known.

**What holds, and from where.** Follow one measure of matter. It is soil, then part of a plant, then dead matter, then soil again. "It is part of a plant" may be true this year and false the next. Of such a measure only three lasting things can be said: what holds always, what holds from completion on, and what never holds. The second is there because of line 5 alone. Of a measure of soil it is true neither that it is complete nor that it never will be, and this is "not yet". Strike out line 5, and only "always" and "never" are left.

Of the garden as a whole more can be said. "No seed and no plant is left" also holds from some moment on and for ever after, and it is a loss. This logic tells what lasts from what passes. It does not tell a gain from a loss.

All the content is in the five lines. The category says how they may be put together, and the topos says which statements about them last.

### 5.6 How they are used here

Neither theory says what a seed does or what *jeevan* is. They keep the parts in step, and they keep "not yet" apart from "never". In this book they are used for just that, in the test of order at every level and in what is said of levels and views. To write out the whole model in them is worth doing once the list is settled, and not before (§7).

## 6. What formalizing helped with

A model does not make the darshan more certain. It makes it more exact. That helped in seven ways.

### 6.1 Seven kinds of help

| What it did | Examples | Where |
|---|---|---|
| **1. It turned general words into tests.** | *Order:* can all the changes go on together while nothing runs down? *Free of profit:* does a day's work bring in the same, whatever it is spent on? *Trust:* can the next act be counted on, or all later ones? | §§9.1, 17.4, 29.4 |
| **2. It showed what follows from what.** | Finite matter and unending activity force a round. If nature has no price, labour is the one measure left. If no ingredients can stand in for others, compounds form in definite proportion. | §§9.5, 17.1, 11.5 |
| **3. It told premises from results.** | That completeness is never lost follows from nothing else and needs evidence of its own. That a society of lasting trust needs realised people follows from two premises, and that nature needs awakened ones from two others. | §§36.1, 31.5, 34.3 |
| **4. It brought together passages that seem to disagree.** | Justice goes with *vritti* on one page and with *chitta* on another: it shows at the first and is held at the second. The value of wheat stays the same and falls: its usefulness stays, and the labour in it falls. Completion is gradual and instant: gradual in number, instant in arrangement. | §§27.3, 17.3, 21.4 |
| **5. It found what is missing.** | 37 questions that the texts leave open, each with what depends on it. Slips in the English translations, three of which have been corrected since. | Chapter 37, Appendix D |
| **6. It gave results that nobody had looked for.** | At completion about half as many particles as the complete atom has in orbit must change place at one stroke. Of the four and a half activities at work before awakening, one and a half take in and three give out. A day's work has to make more than two days' upkeep if soil and people are both to be kept. | §§21.4, 22.1, 33.3 |
| **7. It showed where a way of showing falls silent.** | Accounts do not show trust, cannot tell a gift from a theft, and do not notice people being used up. No balance of matter or energy can show that *jeevan* is at work. Statements in the texts that conflict with the sciences do not spread to the rest. | §§20.3, 23.1, 33.3, 35.2 |

### 6.2 What became of the ideas

These are the ideas of §2.2, with what the form added to each.

| Idea | What formalizing made of it | Where |
|---|---|---|
| *Jeevan* is complete, and its capacity does not run out | Whatever stands unaltered on both sides of every change is as fit for the next act as for the last, so capacity without end follows from completeness. That completeness is never lost is a claim of its own. | §§23.2, 9.5 |
| It influences matter without being altered by it | It can settle which of several waiting changes takes place, without a push and without energy. For the same reason no balance can show that it is there. That anything in the body waits is the strongest premise of the model. | §§23.1, 24.2 |
| Knowledge is of coexistence, of *jeevan* and of humane conduct | What is right depends on what the whole needs and on one's own place in it. Neither alone settles it, so the third knowledge needs the other two. | §28.3 |
| Knowledge is more than information | Information belongs to signs and is copied. Knowledge is a level that each *jeevan* reaches for itself. There is an exact reason why words alone do not suffice. | §23.7 |
| Effort, motion and result | Three sides of every change, of which any two settle the third. In the making of goods they can be counted. In a person effort is the strain of a lead that keeps changing, and it ends when the lead rests. | §§8.3, 17.2, 28.1 |
| Law, regulation and balance; justice, *dharma* and truth | The first three became tests, with balance the strongest. The second three are the same order as human beings meet it, in one round and not in three separate pairs. | §§9.1, 9.3, 14.1 |
| The faculties that justice, *dharma* and truth need | Each shows where one faculty leads, and is held at the next one in. This is what "not directly" means. | §27.3 |
| Form, property, essential nature and *dharma*, and the seeing of them | What a unit is made of, what it can take part in, what it does for the whole, and what stays. A partial view is good enough exactly when no two units that look alike on it call for different treatment. | §§8.2, 28.2 |
| The five strengths and the forces of physics | One fivefold strength in three stages, as a rule of reading. One pair is stated in the texts, two can be argued, and two are open. A blind test is at hand. | §26.3 |
| Units build larger and larger units, up to societies | Order at each level brings the next within reach. A thing of 1,000 parts can take 2,000 times less work if every ten parts hold on their own. | §9.4 |
| Resolution, prosperity, trust and coexistence mark the societies that last | In part they follow from lasting alone, if nobody is held by force | §31.4 |
| A lasting society needs realisation | Follows from two premises, which are now named | §31.5 |
| Nature itself needs awakened societies | Three questions in one. Stable structures formed without human beings. Once they have come, the strong form follows from two premises. | §34.3 |
| One whole, in order from top to bottom and at every level | One test. Is each unit in order in itself, and do the units together cover what they take from one another? It can be put again one level up. | §34.1 |

### 6.3 What it did not do

It has not shown that the darshan is true. It does not say what it is to know, to be just or to be happy. Where numbers appear, they mostly come from examples made for the purpose. What is proved is the general statement behind them, and it is only as good as its premises. These are listed in §36.1.

## 7. What comes later

The order below is the one in which the work should be done. Category theory comes in with the third step and topos theory with the fourth.

1. **Review by someone who knows the Hindi texts.** The model, the lists of changes and the questions of chapter 37 should be gone through with such a reader first. A single passage can overturn a premise.
2. **One list.** The lists of the parts should be brought into one table, each change with its passage, in a form that a program can read. Every result could then be traced back to the texts.
3. **An exact map between the parts and the joined list.** Chapter 33 joins the parts by a small list with one change of every sort. That each of these stands for a course in the detailed lists has still to be written out and proved. This is the first real task for category theory, because such a map has to respect how courses are put together (§5.2).
4. **The layer of views.** Levels, faculties, persons and councils, with what each has in view, are to be written in the language of §5.3. This is the task for topos theory. A set of changes that grows with the level is where it meets the list. The proposal of §3.5 can be taken up again at this point, on a small fragment for which the list is settled. Both technical notes recommend beginning with the material order.
5. **Proofs checked by machine.** Those of Appendix B are short enough to be written out in a proof assistant.
6. **Rates, where they can be measured,** as for soils and stores. The list then becomes a law of motion in these places.
7. **Arrangement, if it turns out to matter.** The rewriting of networks (§3.4) would then take the place of the bare count.
8. **Tests from outside.** Three are ready to be made: a blind matching of the four forces with the four outer faculties (§26.3), four things to look for in real groups (§32.5), and the question whether a person's past counts beyond the present state of the brain (§24.2).

Throughout, resemblances of number and analogies stay out of the evidence.

# Part II. The base

## 8. Units, changes and the ground

Everything in the later parts is built from nine pieces. They are set out here in words, and Appendix A gives them in symbols.

### 8.1 The nine pieces

1. **The ground.** One constant, present in every change and altered by none. It is not a kind, so it is never counted, added or taken away.
2. **Kinds.** Every unit belongs to a kind, and every kind to one of the four orders. The kind of an atom is a pair of numbers: the particles in its nucleus and those in its orbits (MVD, p. 42).
3. **Situations.** A situation says how many units of each kind are present.
4. **Changes.** Each change says what goes in and what comes out, and it must balance. It runs one way. Where the texts describe a return, the return is listed as a change of its own.
5. **Courses and planes.** A course is a run of changes. Two kinds share a plane when each can lead to the other. Between planes there is only a one-way order. This gives cycles (*pad-chakra*), transitions between them (*sankraman*) and a last stage outside all cycles (*pad-mukti*).
6. **Natural states.** For each kind there is a step that takes every disturbed state to the natural one. Doing it twice is the same as doing it once. Beyond a limit it fails and the unit breaks up (SB, p. 259).
7. ***Jeevan*.** A kind whose make-up no change alters, in a condition that can develop. Part of the condition is a level from 0 to 4 (§27.1). It is below 4 in the second cycle and at 4 from activity completeness onwards. The level decides which changes of the body can be opened rightly (§25.2).
8. **Value.** The labour in a good, rates of exchange, and the ways in which evaluation goes wrong. Justice is not defined by rates. It remains the fourfold condition of the [Axiology study](../../Studies/Axiology-Value-Theory/Axiology-Value-Theory.md): recognition, fulfilment, evaluation and mutual satisfaction (Appendix A.2 there).
9. **Order.** A set of kinds is in order when its changes produce nothing outside the set and everything that they use up is made again.

![Three planes, each containing a cycle, joined by one-way steps that end in release, all resting on one ground](planes.svg)

*The shape of the model. What goes round in each cycle is taken from the glossary (PS, pp. 91, 130, 138). The names of the second and third steps are read from several passages together (question 2 in chapter 37).*

### 8.2 The four sides of a unit

The darshan's account of nature can be told as one course. Units have their energy and strength from being saturated in the ground (KD, p. 106). Each has four sides. Through these they join, under law, regulation and balance, into larger and larger units. One kind of atom completes itself and becomes *jeevan*. With a body it lives as an animal, and then as a human being. Human beings who understand justice, *dharma* and truth form families, an undivided society and a universal order, and that order in turn keeps the rest of nature in balance.

One statement holds at every size: "Each unit is orderliness with its ness and participates in overall orderliness" (SB, p. 13). The *ness* (*twa*) of a thing is what makes it the kind of thing it is. The two halves of the statement are state and motion: "Strength in state evidences orderliness in oneself; power in motion evidences participation in the overall orderliness" (KD, p. 106). To participate is to recognise and fulfil (SB, p. 123), and human beings alone do this by knowing and believing (AVD, p. 32; KD, p. 64). The network has a place for both. A change happens when the units it needs are present together, which can be read as recognition in its simplest form. What it brings about is taken up by other changes, which is fulfilment.

**The four sides** of a unit are read from the network as follows.

| Side | In the model |
|---|---|
| Form (*roop*) | What the unit is made of and how it is put together |
| Property (*gun*) | The changes that it can take part in with others. It is "the effect produced by the coming together of more than one entity" (MVD, p. 50). |
| Essential nature (*svabhav*) | Its part in putting together and taking apart (MVD, p. 51). This shows only in what the whole network does. |
| *Dharma* | What stays through every change open to the unit: existence in matter, growth as well in plants, the hope of living as well in animals, and happiness in human beings (MVD, p. 51; PS, p. 93) |

### 8.3 Effort, motion and result

Effort, motion and result describe the same unit by what it does. Any two of them settle the third: "The outcome of motion and result is effort. The outcome of effort and motion is the result. The outcome of result and effort is motion" (MVD, p. 105). The texts explain them through the four sides, in three zones that overlap.

| | Outer | Middle | Inner |
|---|---|---|---|
| In every unit (SB, p. 61) | Result: form, with immortality | Motion: property and essential nature | Effort: essential nature and *dharma* |
| As it can be perceived (KD, p. 20) | Gross: form and property | Subtle: property and essential nature | Causal: essential nature and *dharma* |
| In a human being (MVD, p. 204) | Body, with heart and breath | *Mun*, *vritti*, *chitta* | *Buddhi*, *atma* |

In the model every change has all three. Effort is the drive towards the change, motion is its passage, and result is the net difference that it makes to form. Each of the three is completed once, by a step that does not return: result in immortality, effort in rest, and motion in its destination (SB, p. 58; PS, pp. 33, 76, 79). These are the three arrows of the figure in §8.1.

Where the units of a change can be counted, the three can be counted as well. In the making of goods they are days of work, the pace of work and the amount made (§17.2). In a person, effort is what discord among the faculties feels like, and it can come to rest (§28.1).

## 9. Order, and how the orders build up

### 9.1 Law, regulation and balance

**Law, regulation and balance** are three conditions on a set of kinds. By law, nothing is made that has no place in the set. By regulation, whatever is used up is made again, as from seed to tree to seed (SB, p. 276). By balance, all the changes can go on together and no kind runs down. Balance is the strongest and contains the other two (Appendix A; §14.1). Two of the words have a second sense in the texts, for which the model has a place as well. Law is also the definite conduct of each unit (JVD, p. 172), and every change on the list takes it for granted. Regulation is also the return of a disturbed unit to its natural state (MSM, p. 126), which is item 6 above.

### 9.2 An example with four orders

An example with eight changes shows the three conditions at work. It follows matter through the four orders.

| Change | What goes in | What comes out |
|---|---|---|
| A plant grows from soil | Material, plant | Two plants |
| A plant decays | Plant | Material |
| An animal lives on plants | Plant, animal | Two animals |
| An animal decays | Animal | Material |
| A human body lives on plants | Plant, human being | Two human beings |
| A human body decays | Human being | Material |
| A good is made | Material, human being | Good, human being |
| A good is used | Good | Waste |

Which sets of kinds can keep themselves going? A program that tries every set gives the answer (Appendix C). Leaving aside sets that merely hold idle waste, material can, and so can material with plants, and material with plants and animals. No set that includes human beings can, because what people make ends as waste that nothing takes up. When a ninth change is added, by which people return waste to the material order, two more sets appear, and both contain human beings.

In the terms of §9.1, the first three orders meet all three conditions. With people who give nothing back, law and regulation still hold and balance fails. With people who give back, all three hold again. This is no discovery, since the return was exactly what had been left out. Its use is that it says precisely what complementarity asks of the fourth order. The texts describe the first three orders as complementary to one another (SB, p. 108) and the human contribution as "still under consideration" (JV, p. 60; so also AA, p. 42).

### 9.3 Justice, *dharma* and truth

Justice, *dharma* and truth are the same order as human beings meet it, since they have to know an order before they can keep it (MSM, p. 148). One sentence takes all six in turn. Knowledge is law, law is regulation, and regulation is balance; balanced living "itself is justice in humans"; living in the universal order with justice is *dharma*; and realisation in coexistence is *dharma* and truth (MVD, p. 174). Elsewhere the chain closes into a round, from law through justice, *dharma*, truth and coexistence to awakened living, which "itself is the necessary law for the human tradition" (MVD, p. 162). Taken as three separate pairs, only the first is stated outright: "Law itself is justice" (MVD, p. 221; so also pp. 14, 137). That *dharma* answers to regulation and truth to balance rests on their places in the row, and justice is joined to regulation too (MVD, p. 223; PS, pp. 98, 103). The correspondence is therefore better read as one round in two halves than as three pairs.

### 9.4 How the orders build up

Nature's course is "development, composition and awakening" (MSM, p. 148). The three differ in whether they can be undone. Composition can: a plant or a body falls back into its materials, and "Composition is not complete development" (SB, p. 76). Development brings an atom to completeness once and for all, and awakening does the same for that atom's activity. A plant needs composition only. An animal needs development as well, because its *jeevan* is a completed atom. A lasting human society needs all three.

| Order | Held together by | Carried on by | Makes clear | Chiefly known by |
|---|---|---|---|---|
| Material | Bonds between particles, atoms and molecules | Result (*parinam*) | Law | Form |
| Biological | Cells built to a pattern | Seed | Regulation | Form and property |
| Animal | A body and a *jeevan* joined, whose *mun* follows the body (MVD, p. 278) | Lineage | Balance | Form, property and essential nature |
| Human | The same, and persons joined by relationship | Understanding (*sanskar*), with lineage for the body alone | Justice, *dharma* and truth, once awakened | All four |

(SB, pp. 236, 276; AVD, p. 189; MSM, pp. 148, 190; PS, pp. 38, 76.)

Things fare through changes in four ways, and each of the parts brings one of them to light.

| | What | How it fares | Parts |
|---|---|---|---|
| Kept | Matter | No change alters the number of particles | III |
| Copied | A method, as in a seed or a skill | Whoever has it still has it, and another has it too. When the last carrier is gone, it is gone. | III, IV |
| Carried | Labour value | It comes in with work, passes from good to good and from hand to hand, and goes out in use | IV |
| Held | A level of understanding | Each *jeevan* reaches it for itself. It is not used up, and it cannot be handed over. | V |

In the first three orders, the way each is carried on also settles how its members behave. In the fourth it does not. The body comes by lineage, but the understanding by which a person acts has to be learnt from someone who has it or found by exploration (MVD, p. 280). This is the one point at which the course can fail.

Building in stages has a practical reason as well, which [Herbert Simon](https://homes.cs.washington.edu/~ztatlock/599z-17sp/papers/complexity-simon-62.pdf) pointed out. Suppose that a thing of 1,000 parts has one chance in 100 of falling apart at each step of its building. If every ten parts hold on their own, building it takes about 2,000 times less work (Appendix C). Order at each level is what brings the next level within reach. Biology describes a comparable ladder of [major transitions](https://en.wikipedia.org/wiki/The_Major_Transitions_in_Evolution), in which smaller entities came together into larger ones and new ways of passing things on arose. Its last step is human society with language. The darshan's last step is human society with understanding.

### 9.5 What already follows

Five things follow from the base alone, before any particular list is drawn up.

- **Finite matter and unending activity need a round.** If the matter is limited and every change on the list can always happen again, there is a run of changes that uses every one of them and ends exactly where it began (B.3). This is what *avartansheelata* describes when it asks for a link "from any point whatever" up to the goal "and back again to the starting point" (AA, p. 15). The practical rule follows at once. Minerals and forests may be used only "in proportion to their regeneration" (MVD, p. 264).
- **Completion without return needs a countless supply.** A step with no return is part of no round, so in a finite stock it happens a limited number of times and then stops. Yet the progression towards completeness is "eternally present" (SB, p. 52). If both are to hold, there can be no limit to the number of atoms. The texts say that units are "countless" (MVD, p. 34), and the word is doing real work in the account.
- **That completeness is never lost is a separate claim.** Add a return from completeness to the list, and everything else stays consistent. The claim follows neither from saturation nor from conservation, cycles or regulation. The word *sankraman* contains it by definition, but a definition cannot show that anything in nature answers to it. The persistence of *jeevan* rests on this claim, and it needs evidence of its own.
- **The kind of an atom needs two numbers.** Some passages fix it by the number of particles (SB, pp. 58, 182). If that were one number, no atom could grow from hungry to overfull, as atoms are said to do (SB, p. 144). It would have to pass through the complete number, where all gain and loss stop for good. With nucleus and orbits counted separately (MVD, p. 42) there is a way round.
- **A round with an open way out is left sooner or later** (B.10). Only what has no way out can last for good.

> **What formalizing helped with in Part II.** One test now covers law, regulation and balance, and it shows which of the three is the strongest. *Countless*, which might pass for an ornament, turns out to carry weight. And the one claim on which the persistence of *jeevan* rests stands apart from all that would hold without it.

# Part III. Matter and life

**What the texts say.** Particles seek one another and form atoms. Atoms join, and unlike units form compounds in definite proportions. Two compounds that form in water make the first cells. Cells multiply, a seed becomes a plant, and a plant gives seeds. What has died rots and makes the soil fertile.

**What this part shows.**

- **Twenty-one changes carry what the texts say of matter and plants**, from two particles meeting to a dead plant becoming soil. Nineteen are in the texts, some of them only in outline, and two are inferred (§10.2).
- **One thing is kept, and another is copied.** Every change keeps the number of particles, and nothing else is kept by all of them. In the model this is the *dharma* of existence. The method by which a living thing is composed is not kept. It is handed on from cell to cell and from seed to seed, or it is lost. This is the *dharma* of growth (§11).
- **Definite proportion can be proved** wherever no ingredients could be exchanged for others that contain the same atoms (§11.5).
- **Death and rotting close the first cycle.** With them on the list, every kind in both orders can lead to every other, and matter can go round without end. Without them plants could still grow, but nothing that contains a growing plant could last (§§12, 14.1).
- **The round has to be driven.** Its changes cannot all run downhill. The texts place cosmic heat and the heat of the Sun at steps where something from outside is needed (§12.4).
- **Matter can always be remade. A lineage cannot.** Any arrangement of matter can be reached from any other. When the last carrier of a method is gone, the method is gone, unless it can arise anew, out of an earlier method that is still alive or, step by step, out of matter. This is the difference between being carried on by result and being carried on by seed (§12.5).
- **Matter can be in order by itself. Life cannot.** Once matter can bring life forth, it stays in order only if life gives back what it takes (§14.1). The same shape returns at the human level (§34.3).
- **Chemistry and biology agree with most of the list.** They disagree with several statements in the texts that the list does not use, and with one premise that it does use, the exact count of particles in some changes of the atomic nucleus (§14.2).
- **The largest open question is whether cells still arise from matter today** (§37.3).

> **What formalizing helped with.** It proved a law that the texts state, definite proportion, and found the condition on which that law depends (§11.5). It separated two questions that are easily run together: why units are active at all, and why the round goes one way (§12.4). It gave *carried on by result* and *carried on by seed* an exact difference (§12.5). It put law, regulation and balance in a definite order (§14.1). And it turned a side remark into a question with consequences. Do cells still arise from matter today? If they do, and one method can still turn into another, no lineage is ever lost for good. If neither happens any more, every lineage that ends has ended for ever (§12.5).

## 10. The list of twenty-one changes

### 10.1 The kinds

A unit's kind is settled by its make-up and, if it is living, by the method that it carries as well.

| Kind | What makes a unit of this kind | Where in the texts |
|---|---|---|
| Particle | One particle by itself, in search of another | KD, p. 56 |
| Atom | Two numbers: the particles in its nucleus and those in its orbits. There is at least one in orbit, and there are at least as many in the nucleus. | MVD, p. 42; MSM, p. 12; KD, p. 56 |
| Excited atom | The same two numbers in a disturbed state. Excitement of this sort is said not to arise in the biological order. | KD, p. 57; MSM, p. 126 |
| Molecule and lump (*pind*) | Atoms of one sort or several, joined | KD, p. 56; SB, p. 72; MSM, pp. 12–13 |
| Compound: water, acids, alkalis | Unlike units joined in a definite proportion, with a conduct of its own | MVD, p. 42; MSM, p. 13; KD, p. 58 |
| Nourishment-element (*pushti-tattva*) and composition-element (*rachna-tattva*) | Compounds that form in water | KD, pp. 58, 136 |
| Cell (*prana-kosha*) | A definite measure of each of these two elements, and a method of composition | KD, p. 58 |
| Seed and plant | Cells carrying one method, as a small unit or as a whole body | MVD, p. 92; KD, p. 95 |
| Residue | What a cell, seed or plant leaves at death. The matter is the same, and the method is taken to be gone (§12.5). | SB, p. 120; AA, p. 34 |

Three things that the texts speak of are not kinds. A **mixture** is several kinds present together, each keeping its own conduct (MVD, p. 42), so in the model it is simply a situation. **Heat** is relative energy, which shows only between units (MVD, p. 40). It is a condition for some changes and is not counted among units. The **method** is not a further piece of matter. It is how a living unit's matter is laid out and what that unit can do, so the model writes it as a mark on the kind. The ground (*satta*) stays what it was in Part II: one constant, present in every change, altered by none and counted in none.

To have something that can be counted and checked by program, one example is worked out with real substances. Its atoms are hydrogen (1, 1), carbon (12, 6), nitrogen (14, 7) and oxygen (16, 8). The acid is carbonic acid and the alkali is ammonia. Glucose stands for the nourishment-element and glycine, the simplest amino acid, for the composition-element. A cell is one unit of each, and a plant is three times that. The texts do not say which substances the two elements are, so these are stand-ins. The results below hold for the list in general, and where one rests on the example this is said.

### 10.2 The changes

Each change says what goes in and what comes out, and it runs one way. Where the texts describe a return, the return has a line of its own. The equations are in Appendix A.2.

**Particles and atoms**

| No. | Change | What happens | Where in the texts |
|---|---|---|---|
| 1 | Meeting | Two particles make the smallest atom, with one at the centre and one in orbit | KD, p. 56; SB, p. 182 |
| 2 | Absorption (*prasthapan*) | An atom takes in a particle | KD, pp. 56–57 |
| 3 | Excitation | An atom is disturbed by heat, by rays or by being overfull | KD, p. 57; SB, pp. 182, 259 |
| 4 | Displacement (*visthapan*) | An excited atom gives up a particle and returns to its natural motion | KD, p. 57; SB, p. 90 |
| 5 | Calming | An excited atom returns to its natural motion without losing anything | Inferred. That excitement in the material order becomes normal again is stated (MSM, p. 126), but not that it can do so without the loss of a particle. |
| 6 | Break-up | The smallest atom, when excited, falls into two particles | Inferred, since an atom needs at least two particles (MSM, p. 12). That a whole atom can break up is considered in AA, p. 31. |

**Molecules and compounds**

| No. | Change | What happens | Where in the texts |
|---|---|---|---|
| 7 | Joining | Atoms gather into a molecule or a lump | KD, p. 56; SB, p. 72 |
| 8 | Taking apart | A molecule, a compound or the residue falls into its atoms | SB, p. 180; MSM, p. 13 |
| 9 | Compounding | Unlike units join in a definite proportion and give up their own conduct | MVD, p. 42; MSM, p. 13; SB, pp. 142, 260 |
| 10 | Its reverse | A compound returns to what it was made from | MSM, p. 13; SB, p. 261 |
| 11 | Forming the two elements, and the reverse | In water, with cosmic heat, acids and alkalis give the nourishment-element and the composition-element | KD, pp. 58, 136 |

**Cells, seeds and plants**

| No. | Change | What happens | Where in the texts |
|---|---|---|---|
| 12 | Elevation (*udattikaran*) | The two elements make a cell where there was none | MSM, p. 13; KD, p. 136; SB, p. 261 |
| 13 | Multiplication | A cell takes in both elements and becomes two | KD, p. 58; SB, p. 275 |
| 14 | Growth | A seed takes in both elements and becomes a plant | MVD, p. 92; AA, p. 57 |
| 15 | Seeding | A plant gives several seeds and leaves the rest of its body behind | KD, p. 95; MVD, p. 92; SB, p. 276 |
| 16 | Change of method | A carrier of one method becomes a carrier of another | KD, pp. 59, 136 |
| 17 | Making food | A living unit makes carbon dioxide its food and gives out oxygen. That the two elements are what it makes is added here. | KD, p. 78; JVD, p. 128 |
| 18 | Breathing | A living unit uses its food with oxygen and gives out carbon dioxide and water. The texts name the breathing. What it uses up is added here. | SB, p. 262; KD, p. 58 |

**The return**

| No. | Change | What happens | Where in the texts |
|---|---|---|---|
| 19 | Death | A cell, seed or plant becomes residue | MSM, p. 17; SB, p. 120 |
| 20 | Rotting | The residue returns to airs, water and alkali, and the soil becomes fertile. The part of oxygen is added here. | AA, pp. 34, 57; KD, p. 96; SB, p. 261 |
| 21 | Burial | Residue under the ground becomes coal | KD, p. 78 |

![The material order and the biological order side by side on one ground. Matter goes from the two elements into living units, through death to the residue, and by rotting and burial back to airs, water and coal. Inside the biological order seed and plant form a round of their own.](matter-and-life.svg)

*The first cycle. The numbers are those of the tables.*

Two features of the list need a word. First, each change can be read as **effort, motion and result**: the drive of the units towards the change, its passage, and the net difference that it makes to form. Result (*parinam*) also has a stricter sense. It is the changing of the number of particles in an atom, and what comes of it, and such results "go on continually" (KD, p. 57, this book's translation). In that sense only changes 1, 2, 4 and 6 are results, and all the others move atoms about without altering them. This fits the statement that the material order is the one carried on by result (§12.5).

Second, **atoms must be able to lose as well as gain**. The texts say that hungry atoms do both until they become overfull (SB, p. 144). This is more than a detail. If only overfull atoms gave particles and only hungry ones took them, exchange in any fixed stock of matter would come to a stop after a limited number of steps (B.27).

## 11. What is kept, and what is copied

### 11.1 The number of particles is kept

The texts hold that "no entity truly ceases to exist, nor does anything entirely new come into being" (SB, p. 113), and that the material order has "the dharma of existence, whose destruction is not possible" (KD, p. 95). In the model this becomes one rule: every change has the same number of particles on both sides. The rule turns out to be the whole of what is kept. No other count, whether of atoms, molecules, cells or plants, stays the same through every change on the list (B.15). If changes 1 to 6 are set aside, the number of atoms of each sort is kept as well, and again nothing more.

Two things follow. A fixed stock of matter can be arranged in only finitely many ways (B.14), so unending activity in it must come back to where it has been (§9.5). And anything else that lasts, such as a species or a forest, lasts because changes keep making it. No rule of counting protects it.

### 11.2 The method is copied

One carrier of a method may become a thousand, and a thousand may become none, while the number of particles never alters. The biological order has, together with existence, "the dharma of growth", and the evidence of this is "the tradition of one seed transforming into many" (KD, p. 95). In the model this means that a living kind takes part in making more of its own kind. Every change that makes a carrier of a method needs such a carrier to begin with, apart from two. Elevation makes the first cell, and change of method makes the first carrier of a new method out of a carrier of an old one. Matter is different. Water can be made where there has never been any.

### 11.3 The four sides of a unit in matter and plants

The four sides of a unit are read from the network (§8.2). For these two orders the reading is as follows.

| Side | In the model | In the material order | In the biological order |
|---|---|---|---|
| Form (*roop*) | What the unit is made of | Its numbers of particles and atoms | The same, laid out by a method |
| Property (*gun*) | The changes it can take part in with others | Absorbing, joining, compounding | Growing, seeding, making food and breathing as well |
| Essential nature (*svabhav*) | Its part in putting together and taking apart | Integration and disintegration: every material kind is made by some change and used up by another | Vitalising or devitalising: what it does feeds other living units or takes food from them |
| *Dharma* | What stays | Existence: its particles, through every change | Growth as well: its method, as long as one carrier is left |

(MVD, pp. 50–51; KD, p. 95.)

### 11.4 If every change could be undone

The make-up of a whole is the sum of the make-ups of its parts, and the texts insist on this: "that which is constituted from something is not greater than that from which it is constituted" (SB, p. 76). Suppose now that every change could also be undone. Then a cell would count as the same thing as the matter it was made from, and a living seed as the same thing as a dead one (B.16). Nothing would be left but the number of particles, which measures the *dharma* of existence and no more. Conduct, method and direction are what tell a living cell from the same matter in the ground, and these come from the list of changes.

### 11.5 Definite proportion, mixture and compound

Compounds are said to form in definite proportions (MVD, p. 42; MSM, p. 13), and molecules "enter into combinations only in a definite quantity and by law" (SB, p. 276). For water the reason is easy to see. A molecule of hydrogen brings two hydrogen atoms, a molecule of oxygen brings two oxygen atoms, and water has two of the first for each one of the second. Only two parts of hydrogen to one of oxygen come out even. The same argument holds in general. If no ingredients could be exchanged for others that contain the same atoms, a compound can be made from them in one proportion only, and every larger batch is a multiple of the smallest (B.17).

The condition matters. If oxygen is at hand in two forms, as ordinary oxygen and as ozone, water can be made in many proportions, because one form can stand in for the other. Matter alone does not then fix the proportion. If the proportion is fixed all the same, that belongs to the conduct of the units and has to be listed as a change of its own.

The difference between mixture and compound can also be stated exactly. In a mixture the molecules "all maintain their respective conducts" (MVD, p. 42). In the model, whatever a part could do alone it can still do in the company of others (B.18). In a compound the parts are used up, so every change that needed them is closed until the compound comes apart. Anything brought in excess stays over as it was, and the outcome is a compound mixed with what is left. That the compound shows "a new kind of conduct" (MVD, p. 42) is a further fact. It cannot be worked out by adding up the parts. The list has to record it, by saying what the compound can do.

## 12. The first cycle

### 12.1 One plane

Two kinds share a plane when each can lead to the other by some chain of changes (§8.1). With the return on the list, every kind leads to every other, from the lone particle to the plant, and the two orders make one plane (B.19). There is even one round that uses every change on the list (B.20). This is the first of the three cycles that the texts name (SB, p. 52), the *pranapad chakra*. It is defined as the recurring activity of developing from the material order towards the biological order and declining from the biological order towards the material order (PS, p. 130; so also SB, p. 261).

Without the return the plane falls apart into matter, the residue, the first cell, and one separate piece for each method. Death alone does not repair this. If the residue were never taken up again, the round would still be open. Either rotting or burial is enough to close it. One passage makes this return the beginning of cyclicity itself. All compositions made of cells are seen to change into the material order as they decompose, and "this is the first evidence of cyclicity" (MSM, p. 17).

### 12.2 One full turn

The worked example can be followed through a whole turn by hand. It begins with one seed, food for it, and some air, water and alkali.

| After this change | Seeds | Plants | Nourishment-element | Composition-element | Carbon dioxide | Water | Alkali | Oxygen | Residue |
|---|---|---|---|---|---|---|---|---|---|
| At the start | 1 | 0 | 2 | 2 | 16 | 14 | 2 | 0 | 0 |
| The seed grows (14) | 0 | 1 | 0 | 0 | 16 | 14 | 2 | 0 | 0 |
| The plant makes nourishment-element, twice (17) | 0 | 1 | 2 | 0 | 4 | 2 | 2 | 12 | 0 |
| The plant makes composition-element (17) | 0 | 1 | 2 | 2 | 0 | 0 | 0 | 15 | 0 |
| The plant gives two seeds (15) | 2 | 0 | 2 | 2 | 0 | 0 | 0 | 15 | 1 |
| One seed dies (19) | 1 | 0 | 2 | 2 | 0 | 0 | 0 | 15 | 2 |
| The residue rots (20) | 1 | 0 | 2 | 2 | 16 | 14 | 2 | 0 | 0 |

The last line is the first line again. No matter was added and none was left over. When one seed yields two, one of the two has to return to the soil if the round is to close. A lineage can increase only while there is matter outside living bodies for it to take up.

### 12.3 Two rounds in one

Two rounds run at once in this turn. In the outer one the same matter comes back after having been other kinds. Carbon passes from air to food, from food to plant, from plant to residue, and from residue back to air. In the inner one the same method comes back in other matter. The seed at the end is of the same kind as the seed at the start, but if the plant shares its matter evenly, two thirds of that seed was food in the ground when the turn began. In the first round matter stays and form changes. In the second form stays and matter changes. The first is the *dharma* of existence going round, and the second is the *dharma* of growth. The texts describe the second as regulation, which "has become clear as cyclicity from seed to tree and from tree to seed" (SB, p. 276).

### 12.4 What drives the round

For any finite list of changes, exactly one of two things is true. Either some of the changes make up a round, or there is a quantity that falls in every one of them (B.21). Mathematicians know this as [Gordan's theorem](https://en.wikipedia.org/wiki/Farkas%27_lemma). A round can therefore never run downhill all the way, whatever "downhill" is taken to mean. In physics it means free energy: at constant temperature and pressure, a change that goes by itself is one in which [free energy falls](https://openstax.org/books/chemistry-2e/pages/16-4-free-energy). Under those conditions some step in every round has to be driven from outside.

The texts place an outside driver where one is needed. Heat and rays act where the two elements form (KD, pp. 58, 136), the *prana-sutras* of a cell multiply only with "a definite degree of heat" (KD, p. 58), and the Sun's heat lifts the water that returns as rain (KD, p. 83). In plants the driven step is the making of food, and [sunlight](https://openstax.org/books/biology-2e/pages/8-1-overview-of-photosynthesis) drives it. Ecology states the general rule: energy [passes through one way while matter is recycled](https://openstax.org/books/concepts-biology/pages/20-2-biogeochemical-cycles).

This bears on how saturation in the ground is to be read. The ground is the same in every change, so it cannot be what makes a round go forwards and not backwards. In the model saturation answers why units are active at all, and the Sun answers why this round goes the way it does. That division of work is this book's inference. The texts keep the two apart in their own way. Heat is relative energy, which shows between units, while the basic impulsion in matter comes from absolute energy (MVD, p. 40).

### 12.5 Carried on by result, carried on by seed

The material order is carried on by result and the biological order by seed (MVD, p. 217; SB, p. 236). The network shows how much lies in this difference.

**Matter can always be remade.** Take any two arrangements of the same particles, as lone particles, atoms and molecules. Each can be turned into the other by changes on the list (B.22). None of these kinds can therefore be lost for good.

**A method can be lost.** Call every living unit that has a certain method a carrier of it, and all of them together a lineage. If cells no longer arise from matter and methods no longer change, only carriers make carriers. Once there are none, there never will be (B.23). Nothing on the list prevents this, because every carrier can die. The texts describe one exception. The dead cells of worms and leeches are said to come alive again and to serve as seed for bodies like the first (MSM, pp. 18–19). If plants could do the same, the residue would still carry the method and a lineage could outlast its last living member. The list assumes that they cannot, in line with the finding that living things come only from living things (§14.2).

What can be lost for good depends on which changes are still going on.

| Still going on | What can be lost for good |
|---|---|
| Neither elevation nor change of method | Any method. If everything living goes, the residue goes with it. |
| Change of method, without elevation | Only a set of methods that includes the earliest. A later method can come again as long as an earlier one is alive. |
| Elevation, without change of method | Any method but that of the first cell |
| Both | Nothing |

The first line contains a small surprise. The residue, which is the fertile part of the soil, is the one material kind that can disappear, and it disappears only with life. The texts say the same from the other side: it is only through plants rotting and decomposing that the earth is seen to be fertile (AA, p. 34).

This agrees with three statements in the texts. The "stability and definiteness" of the biological order "diminish relative to the Material Order" (SB, p. 77). This earth may carry all four orders or only one, and "at the minimum one order (material order) continues to remain" (JV, p. 125). If the four orders are not together on this earth, "they will be on some other planet" (JV, p. 126). The list bears out the first two. The third goes beyond it. It needs elevation to go on somewhere, for ever, and that is a claim about the whole of existence and not about any finite stock.

## 13. Growth, decay and fertility

The results so far use the list alone. This chapter adds rates, which the texts do not give. It supposes the simplest ones, namely that every change goes in proportion to the units that have to meet for it. The results are only as good as that premise.

### 13.1 How long a lineage lasts

If each carrier may die by chance and none arises anew, a lineage in a fixed stock of matter ends some day with certainty (B.25). How long this takes depends on how many carriers the stock can support. In the example below, a carrier with plenty of food gives two new ones in an average lifetime. The lineage starts at its settled level, which is half the largest number that the stock allows.

| Largest number of carriers | Average time until the last one, in average lifetimes |
|---|---|
| 10 | 13 |
| 20 | 68 |
| 40 | 2,042 |
| 60 | 75,517 |
| 80 | 3,045,581 |

A lineage is therefore safe through its numbers and not through any rule. A mathematical study of such processes finds the same divide: below a threshold a population soon dies out, and above it the population [lasts for a long time](https://arxiv.org/abs/q-bio/0401016).

### 13.2 Growth and decay hold each other

Let matter be either free food or part of living bodies. When food is plentiful, growth outruns decay, and when bodies are many and food is short, decay outruns growth. The living share settles at one level from either side (B.26). Below a certain stock there is no such level and life dies out. This is one way to read the statement that an excess of the generative becomes the cause of degeneration, and an excess of the degenerative the cause of generation (MVD, p. 153).

Two methods that live on exactly the same food cannot both last under these rates, unless they manage on exactly the same amount. The one that manages on less remains. If each needs more of what the other needs less of, both can last. Plants in one soil are said to absorb nutrients "according to their respective needs" (MVD, p. 49), so in the model it is the difference of needs that lets many methods live on one ground. Biology calls the first half of this [competitive exclusion](https://en.wikipedia.org/wiki/Competitive_exclusion_principle), and seldom finds it so clean in nature.

### 13.3 Fertility

One passage is precise. When the biological order decomposes, "fertility begins to increase in the earth", and as fertility increases, "the biological order keeps advancing" (KD, p. 96). Suppose that plants loosen matter from rock where they grow and that it stays in the round after they rot. Then plants and fertility raise each other. The increase has a ceiling, since what circulates can never be more than the whole stock.

If a share of the free matter is always carried off, as by rain and rivers, the outcome depends on where one starts. Above a certain point plants and fertility still rise together, to a level short of the whole. Below it they run down together, and the soil has to be helped from outside before plants can raise it again. If the loss is large, they run down from any starting point.

## 14. Order in matter and life

### 14.1 Law, regulation and balance in two orders

§9.1 states these three as conditions on a set of kinds. By **law**, nothing is made that has no place in the set. By **regulation**, whatever is used up is made again. By **balance**, all the changes can go on together and no kind runs down. A set is in order when all three hold.

| | Law | Regulation | Balance |
|---|---|---|---|
| Matter alone, where life cannot arise | holds | holds | holds |
| Matter alone, where life can arise | fails | holds | fails |
| Both orders, with the return | holds | holds | holds |
| Both orders, without the return | holds | holds | fails |

**Each order shows one of the three most clearly.** The material order is lawful through result, the biological order is regulated through seed, and the animal order is balanced through species (SB, p. 236), although nothing in existence is without law or regulation (SB, p. 276). The network shows why regulation comes into view with plants. Matter that is used up can be made again out of other matter, so its regulation has no bearer of its own. A living kind can be made again only through its own kind, and this is the round from seed to tree and back.

**Balance contains the other two.** It contains regulation, since a kind that is used up and made by no change would run down. Because the number of particles is kept, it contains law as well. Nothing can pile up unless something else runs down, and if nothing runs down, then nothing piles up either, inside the set or outside it. A set in balance therefore makes nothing that lies outside it, and whatever it uses up it makes again (B.24). This gives the three a definite order, with balance the strongest. The texts join them in a chain of the same kind, in which law is regulation and regulation is balance (MVD, p. 174), and they say that "regulation contains law" (SB, p. 276). That last statement fits only in one sense. If law is the definite conduct of each unit, then every change on the list presupposes it. If law means that a set is closed, regulation can hold without it, as the second line of the table shows. *Regulation* has a second sense too, the return of a disturbed unit to its natural state (MSM, p. 126). On this list it is the excited atom that comes back by itself (change 5).

**No living order lasts without the return.** If the return is missing, matter that enters living bodies and residue never leaves them, and every growth adds to it. In a fixed stock, growth could then happen only so many times. No set of kinds in balance can have a living unit doing anything at all (B.24). In the worked example, with every change going on, only one set that contains anything living is in order, and it is the complete list of both orders. If elevation has stopped there are three, and each of them contains every material kind.

**Matter and life do not need each other in the same way.** "For the biological order the material order is complementary, and for the material order the biological order is complementary" (KD, p. 96, this book's translation). In the model the living depend on matter for everything they are made of, while matter by itself can be in order. The Moon is the texts' example of a body without chemical splendour (SB, p. 260). This changes as soon as conditions allow life to arise. Then matter alone is no longer closed, because it brings forth cells, and it stays in order only if what goes into the living comes back. §34.3 reaches the same conclusion about human beings: nature forms stable structures without them, but once its course has brought them forth it cannot stay stable without awakened ones. The pattern is already present at the first step.

### 14.2 What chemistry and biology say

| In the texts | In the sciences | Relation |
|---|---|---|
| Nothing ceases and nothing entirely new comes into being (SB, p. 113) | In chemical change the [atoms of each element](https://openstax.org/books/chemistry-2e/pages/4-1-writing-and-balancing-chemical-equations) keep their number. In nuclear change the [total mass number and the total charge](https://openstax.org/books/chemistry-2e/pages/21-2-nuclear-equations) are kept. | Agrees for atoms, and only in part for particles. In [beta decay](https://openstax.org/books/chemistry-2e/pages/21-3-radioactive-decay) a neutron turns into a proton and an electron, so the count of particles goes up. |
| An atom's kind lies in the numbers of its nucleus and orbits (MVD, p. 42) | [Mass number and atomic number](https://openstax.org/books/chemistry-2e/pages/2-3-atomic-structure-and-symbolism) | Agrees for neutral atoms. A charged atom of [potassium-40](https://en.wikipedia.org/wiki/Potassium-40) and a neutral atom of argon-40 have the same two numbers. |
| The smallest atom has two particles and one path (MSM, p. 12) | The common hydrogen atom has one proton and one electron | Agrees |
| Definite proportion (MVD, p. 42; MSM, p. 13) | The [law of definite proportions](https://en.wikipedia.org/wiki/Law_of_definite_proportions) | Same form. [Some compounds](https://chem.libretexts.org/Bookshelves/General_Chemistry/ChemPRIME_%28Moore_et_al.%29/03%3A_Using_Chemical_Equations_in_Calculations/3.02%3A_Equations_and_Mass_Relationships/3.2.01%3A_Cultural_Connections-_Berthollides-_A_Challenge_to_Chemical_Stoichiometry), such as an oxide of iron, have no fixed proportion. |
| Water comes from one thing that burns and another that supports burning (SB, p. 142) | Hydrogen and oxygen | Agrees |
| Plants take in carbon dioxide and give out oxygen (KD, p. 78; JVD, p. 128) | [Photosynthesis](https://openstax.org/books/biology-2e/pages/8-1-overview-of-photosynthesis). Plants also [breathe](https://en.wikipedia.org/wiki/Cellular_respiration). | Agrees |
| The greater part of the biological order's matter changes back into the material order (MSM, p. 17) | The quick round of carbon through living things carries [1,000 to 100,000 million tonnes a year](https://science.nasa.gov/earth/earth-observatory/the-carbon-cycle), the slow one through rock 10 to 100 million | Agrees |
| Buried forests became coal (KD, p. 78) | [Coal](https://en.wikipedia.org/wiki/Coal) formed from dead plants | Agrees. The same page infers that those forests lived on carbon monoxide, because burning coal gives it off. Here there is a conflict: it comes from [incomplete burning](https://en.wikipedia.org/wiki/Carbon_monoxide), and plants take in carbon dioxide. |
| One cell becomes two, and so many (SB, p. 275) | [Every cell comes from a cell](https://openstax.org/books/microbiology/pages/3-2-foundations-of-modern-cell-theory) | Agrees |
| Chemical substances are elevated into cells (MSM, p. 13; KD, p. 136) | Life is thought to have arisen from matter, and the step [has not been observed](https://en.wikipedia.org/wiki/Abiogenesis). The [oldest traces of life](https://en.wikipedia.org/wiki/Earliest_known_life_forms) are microbial. | Open |
| When one kind of composition is enriched, the *prana-sutras* accept a second (KD, p. 136) | New kinds arise by [inherited variation and selection](https://openstax.org/books/concepts-biology/pages/11-1-discovering-how-populations-change) | Different explanations of one fact. The list records only that the step happens. |
| Since plants appeared, fertility has kept increasing (AA, p. 34) | Plants do [build up soil on new ground](https://en.wikipedia.org/wiki/Primary_succession). On old ground that is never renewed, [nutrients and the mass of trees decline](https://eprints.lancs.ac.uk/id/eprint/31345). | Agrees for young soils. A rise without end is not found, and §13.3 does not allow it either. |
| No chemical splendour is seen on the Moon (SB, p. 260), and it is said to have no water (AA, p. 31) | No life is known there, but [water ice](https://en.wikipedia.org/wiki/Lunar_water) has been confirmed | Agrees as to life, out of date as to water |
| Water first formed on the earth by the action of cosmic rays alone (JV, p. 117) | [Asteroids](https://en.wikipedia.org/wiki/Origin_of_water_on_Earth) are thought to be the main source of the earth's water | Conflict |
| Atoms of all types are formed on every planet (SB, p. 142) | Most elements heavier than helium are [made in stars](https://en.wikipedia.org/wiki/Stellar_nucleosynthesis) | Conflict |
| Worms and insects arise from rotting leaves (KD, pp. 59, 136), and leeches from the powder of a dried leech (MSM, p. 19) | Living things [come from living things](https://openstax.org/books/microbiology/pages/3-1-spontaneous-generation) | Conflict |

The list uses none of the statements marked as conflicts, so they can be mistaken without touching it. The first line is another matter, because the count of particles is the model's own premise. If the particles are read as protons, neutrons and electrons, what is kept is not one count but two, the mass number and the charge. The proofs survive this. They need some count that is kept and is at least one for every unit, and there is such a count: a neutron counts as two particles, and a proton and an electron as one each. This is how beta decay treats them. Neutrinos and antimatter do not fit such a count and are left aside. Where the text above says that one number is kept, there would then be two.

### 14.3 What is left out here

The list stops short of three things on purpose. It has no change by which an atom becomes complete, and so nothing about *jeevan*, which is the subject of Part V. It leaves out animals and human beings, and with them the food that they take from plants and what they return. These come in with Part IV and with the joined list of §33.1. It also says nothing about how much energy each change takes or yields. Two simplifications should be kept in mind: a plant gives its seeds once and then dies, and one step stands for the long course by which one method led to another.

Two findings would change the list. If a passage were found in which living cells arise from something other than the two elements, change 12 would have to be redrawn. If one were found in which matter comes into being or passes away, the rule of §11.1 would fall, and most of the proofs with it.

# Part IV. Exchange and value

**What the texts say.** Goods come from work on what nature gives. Exchange is the giving and taking of the value of labour on the basis of usefulness, free of profit and loss (PS, p. 172). Prosperity is production in excess of need (PS, p. 191).

**What this part shows.**

- **Eight changes carry what the texts say of goods:** making, exchange, exchange through the village reserve, use, return, gift, taking and teaching (§15).
- **Matter is kept, labour value is carried, and a method is copied.** Labour value comes in with a day's work. It passes from good to good in making and from hand to hand in even exchange, and it goes out when a good is used (§15.4).
- **Even exchange changes who holds what, and nothing else.** It can still bring every family what it needs, so profit is not needed for getting goods to where they are wanted. It is also the one part of economic life that can be undone. Making, use and teaching cannot (§16).
- **Labour is the measure because nature has no price.** The texts put what nature gives beyond price. One measure is then left that every making keeps, and it is the work that went in, past and present (§17.1).
- **Making is effort, motion and result, and here they can be counted.** Days of work times the pace of work give the amount made, so any two of the three settle the third (§17.2).
- **One test of fairness misses profit, and another finds it.** Every price list passes the test that nobody gains by going round a loop of exchanges, whatever profit its prices contain. The second test asks: does a day's work bring in the same, whatever it is spent on, and does all of it go to the one who works? (§17.4)
- **Profit cannot reach everyone, and prosperity can.** In any one measure all gains and losses cancel. What a family has over its need is taken from nobody (§§16.3, 18.5). Profit also bends the rates when everyone adds the same share, and it can make a longer method win over a shorter one (§18).
- **Prosperity needs a store as well as a margin.** Without a margin every store runs out sooner or later. Without a store the first bad year is enough (§18.7).
- **The rule for wheat needs the mean.** Of the middle points that the words allow, only the mean credits the growers with exactly the days that they worked. Better land still brings its grower more, and the texts do not say whose that is (§19.1).
- **The account of days is not justice.** It cannot tell a gift from what is taken from the helpless. It does not see the earth being used up. It holds nothing of the values in relationship (§20).
- **Most of this mathematics is known in economics.** The two part ways over what explains prices in a market and over the history of money (§20.6). The largest open questions are whose the gift of better land is, and who bears the difference when work gets easier (§37.4).

> **What formalizing helped with.** It gave a reason why labour should be the measure, which the texts assert (§17.1). It turned *free from profit and loss* into a test, showed that the first form of the test, by loops, was too weak, and supplied a stronger one (§17.4). It removed an apparent conflict: the value of wheat is said to stay the same (JV, p. 123) and the value of labour to fall (AA, p. 145), and both can be true if usefulness and labour are kept apart (§17.3). It found that the rule for wheat, which sets a common value at the "middle point" of the harvests (AA, p. 66), works only if the mean is meant, and that it leaves open whose the gift of better land is (§19.1). And it showed exactly what accounts leave out (§20).

## 15. Goods, work and exchange

### 15.1 The terms

In the texts the value of a unit is its essentiality (*maulikta*) (PS, p. 153; MVD, p. 237). Thirty values are counted: four of *jeevan*, six human, nine established and nine expressed in relationship, and two of objects (PS, p. 154). This part is mainly about the last two, and about the labour by which they come into an object.

| Term | In the texts | In the model |
|---|---|---|
| Production (*utpadan*) | Usefulness value and aesthetic value are established on natural abundance by deploying labour (PS, p. 46; MVD, p. 268) | A change that uses up work and materials and gives a good |
| Primary capital (*mul punji*) | Labour, deployed by body and mind together, with skill, proficiency and scholarliness (PS, p. 153) | Days of work |
| Usefulness value and aesthetic value | What the thing does for people, and what protects and adds to that use (PS, pp. 49, 56; JV, p. 138) | Whether a good counts, and for which need |
| Value of labour (*shram mulya*) | The basis on which a produced object is valued and exchanged (AA, p. 15) | The days of work, past and present, in one unit of a good. This number is called its *labour value* here. |
| Exchange (*vinimay*) | The giving and taking of labour value on the basis of usefulness value, by a method free of profit and loss (PS, p. 172) | Two holders swap goods of equal labour value |
| Exchange-reserve (*vinimay kosh*) | The same, within the family-based system of the village (PS, p. 172) | One more holder, which keeps the list of values |
| Profit (*labh*) and loss (*hani*) | Giving less and taking more, and the reverse (PS, pp. 163, 221; MVD, p. 58) | A swap of unequal labour values |
| Remuneration (*pratiphal*) | Useful objects as the fruit of labour (PS, p. 121; AVD, p. 170) | What a family's work brings in |
| Righteous wealth (*svadhan*) | Wealth got as remuneration, gift or award (PS, p. 213; MVD, p. 189) | What comes by any change below except taking |
| Prosperity (*samriddhi*) | Production in excess of need, the absence of lack (PS, p. 191; MVD, p. 72) | Work covers need with something over |
| Priceless (*amulya*) | Beyond the limit of evaluation, as natural abundance is (PS, pp. 25, 189) | No entry in the account of value |

The texts speak of objects (*vastu*). They are called goods here, to keep them apart from the units of the earlier parts. They speak of a unit of labour (AA, p. 119) but do not say how large it is. This book uses the day, so that "five days" means five days' work.

### 15.2 The kinds

| Kind | What it is | Where in the texts |
|---|---|---|
| Nature's materials | Soil, water, plants, minerals. No one holds them. | PS, p. 189; AA, p. 49 |
| A good | A sack of grain, a length of cloth, a tool, held by one family or by the reserve | AA, p. 105; JVD, p. 188 |
| A day's work | A person who is rested and ready to work | MSM, p. 64; AA, p. 62 |
| A method | Skill, proficiency and scholarliness that a person has | AA, p. 106; MSM, p. 172 |
| Used goods | What is left of a good after its use | AA, p. 106; JV, p. 153 |

A day's work and a method are not further pieces of matter. In the network they are marks on a person, just as the method of a cell was a mark on the cell in Part III (§10.1). Neither is the need for a good a kind. It is the amount that a family uses in a year.

One small village is worked out as an example throughout. It makes three goods, and its figures are made up. The results hold for any number of goods, and where one rests on the example this is said.

### 15.3 The changes

| No. | Change | What happens | Where in the texts |
|---|---|---|---|
| 1 | Making | A person who has the method spends work on nature's materials, uses up some goods, and a new good results | PS, p. 46; MVD, p. 268; AA, pp. 76, 116 |
| 2 | Exchange | Two families hand each other goods of equal labour value | PS, p. 172; MVD, p. 269; AA, pp. 27, 65 |
| 3 | Exchange through the reserve | The same, with the exchange-reserve on one side | PS, pp. 61, 159, 172; JVD, p. 188; AA, p. 137 |
| 4 | Use | A good serves nourishment, protection or life with others, and strength for work is renewed | JV, p. 123; AA, p. 114 |
| 5 | Return | Used goods become nature's materials again, and nothing is drawn faster than it forms | MVD, p. 264; SB, p. 141; AA, p. 142 |
| 6 | Gift and award | Goods pass one way, and the giver is glad to give them | PS, p. 213; AVD, p. 170 |
| 7 | Taking | Goods of more value are got for goods of less, or for nothing, from someone who is helpless or does not know | PS, p. 163; MVD, pp. 58, 67 |
| 8 | Teaching | One who has a method teaches another, and both then have it | AA, pp. 140, 145 |

One part is inferred, that use renews strength, which is taken from "nourishment" (JV, p. 123). A service, such as washing or repair (AA, p. 136), is making and use in one step. A loan from the reserve is an exchange whose two halves lie apart in time. The texts want it free of interest and repaid in goods (AA, pp. 137–138). Changes 2 and 7 differ only in the values on the two sides and in the state of the one who gives, and §20.3 returns to this.

### 15.4 Kept, carried, copied

| | Matter | Labour value | Method |
|---|---|---|---|
| Making | Kept | A day's work comes in, and the value of the goods used up passes into the new good | Needed, and not used up |
| Even exchange | Kept | Changes hands in equal amounts | Not touched |
| Use | Kept | Goes out | Not touched |
| Return | Kept | None left | Not touched |
| Gift, taking | Kept | Changes hands one way | Not touched |
| Teaching | Kept | The days of both are spent | One becomes two |

Part III found one thing that is kept and another that is copied (§11). Goods bring in a third, which is neither. Labour value is *carried*. It comes in with work, goes from good to good and from hand to hand, and goes out in use. As long as the methods stay the same, what a village's goods are worth is the work that has gone into them, less what use has taken out. §19.2 shows what changes when the methods do.

![A round of matter outside and a round of labour inside. Nature's materials become goods by making, goods reach those who need them by exchange, use turns them into used goods, and these return to nature. A day's work enters in making, passes through exchange, and is renewed by use. A method stands beside making and is copied by teaching.](exchange-and-value.svg)

*The two rounds. The numbers are those of the changes above. Matter goes round outside, and the round closes only if used goods are returned (§20.1). Labour goes round inside, and leaves something over only if the goods that renew a day's work hold less than a day (§18.4).*

## 16. What an even exchange does

### 16.1 It changes who holds what

After any number of even exchanges there is as much of each good as before, and each family holds as much labour value as before. Nothing else has to stay the same. Any count that every even exchange leaves alone is made up of these two (B.28).

The texts put it in the same way: "Even after exchange, the remuneration remains just as much as was produced. This itself is also the satiation point of the method of exchange" (AA, p. 76). After give and take "there is reinstatement of satisfaction and natural status" (SB, p. 53). In the model an exchange at equal values is complete in itself, since nothing is owed on either side. It has a point of rest, and gain has none.

### 16.2 It can bring every family what it needs

Any sharing of the goods can be turned by even exchanges into any other sharing that has the same amounts and leaves each family the same value (B.29). It follows that if there is enough of each good, and what each family holds is worth at least what it needs, then even exchanges can bring every family its need (B.30). Profit is not needed for this.

One thing is assumed, that goods can be divided. If they cannot, a difference has to stand over in someone's books. The common reserve does this, since it records both labour value and currency (JVD, p. 188).

### 16.3 One side's gain is the other side's loss

"Therefore, for every incident of profit somewhere, there is a corresponding loss somewhere else" (AVD, p. 275). In the model this holds for any one measure of value, whatever it is. What one side gains by that measure the other side loses, so the gains of all families add up to nothing (B.31). All can therefore never gain at once: "profit was never going to reach everyone" (AA, p. 52).

It may be objected that both sides of an exchange are usually better off, or they would not make it. There is no conflict. Each is better off by its own need, since the grower has grain to spare and no cloth, and the weaver has cloth to spare and no grain. This is what even exchange is for (§18.6). What cannot happen is that both gain by one and the same measure.

### 16.4 The part that can be undone

Two even exchanges in a row can be taken as one, and any even exchange can be undone by another. Whatever is done by a run of them, two things are left as they were, the amount of each good and the value that each family holds.

The other changes are of another sort. Bread that is eaten does not come back, a day that is worked is not worked again, and what is taught is not untaught. Exchange is the part of economic life that can be undone, and making, use and teaching are the parts that cannot. A theory that begins with exchange, as much of economics does, begins with the part in which nothing is made.

## 17. Where the measure comes from

### 17.1 From the making

An even exchange needs to know what is equal to what, and exchanging cannot settle that (§17.4). The making can. In the worked village it takes the following to make one unit of each good.

| Good | Goods used up | Days of work now | Labour value |
|---|---|---|---|
| Grain, one sack | A tenth of a sack as seed, a twentieth of a tool | 4 | 5 |
| Cloth, one length | A fifth of a sack for starch, a twentieth of a tool | 2½ | 4 |
| Tool, one | A tenth of another tool | 9 | 10 |

The last column adds up all the days behind each good. A tool takes 9 days and a tenth of a tool. That tenth took nine tenths of a day and a hundredth of a tool, and so on back: 9 + 0.9 + 0.09 + … = 10. A sack takes 4 days now, half a day in the seed and half a day in the wear of the tool. Such numbers exist, are positive and are the only ones that fit, as long as the village can replace what it uses up. What is left after everything used up has been replaced is then worth exactly the days that were worked (B.32).

Tools, buildings and seed are in this account as past labour. The texts call "human labour" the "fundamental form of capital" (JVD, p. 168; so also PS, p. 153), and the account agrees. A tool adds to a good the part of itself that wears out, and nothing more.

**Why labour?** The answer rests on one premise, that what nature gives has no price. If ore or land is given a price, then making keeps a second measure beside labour, and a third for a second material, and nothing in making says how to weigh one against another (B.32). The texts supply the premise. Natural abundance is priceless, beyond the limit of evaluation, and the delusion that plants, forests, minerals, air and water can be a monopoly has to go (PS, pp. 25, 189). What is gathered in the forest is treated in this way, since the reserve will "give their value only on the basis of their collecting" (AA, p. 135). Minerals are valued "on the basis of mineral production" (same page, in a sentence from which words seem to be missing). With nature beyond price, labour is the only measure left that passes through every making. "Evaluation can be made only of labour, not of symbolic objects" (AA, p. 112) then follows, and does not have to be assumed.

One sentence sounds different. For the evaluation of objects it names the sum of the power that people put to use, with time and means, and "of natural abundance being at hand" (AA, p. 119). The model takes the last as a condition of the work: where nature is near and rich, the work goes at a better pace. It could also be read as a term of its own in the sum, and that would bear on the question of land (§§19.1, 37.4).

### 17.2 Whose day counts as a day

Some people work faster than others. For exchange the texts look at the product. An object that has become clear in measured form, in whatever time and with whatever technique and dexterity, is recognised "as one product or one unit of labour. It is natural for it to be exchanged for work (labour) equal to it" (AA, p. 119). Whether all can be equally skilled is asked on the same page and answered within the family, where the work gets done and nobody weighs who did more (§20.2). The model takes the first part to mean that one product has one value, whoever made it. The words do not say so outright. The rule for wheat, which sets one common value from the harvests of many growers, points the same way (AA, p. 66). Two things follow (B.33).

First, families that make the same good in the same time have days that count alike, and this passes along chains. If the grower also weaves, and the weaver also makes tools, the days of all three are tied together. Where no chain of shared work joins two makers, their goods do not settle how their days compare.

Second, the value of a good cannot also be the time that each maker took. Someone who needs six days for what others do in four brings in four days' worth. That maker's days could be counted at two thirds each, but this works only if the same two thirds hold for everything that both make.

The day in this account is therefore the work that the usual method needs, and not time on a clock. The texts warn against the other reading: "Time became primary; the thing was forgotten". What is needed is "evaluation to occur on the basis of activity and its outcome" (KD, p. 134).

**Effort, motion and result.** Activity is "precisely the joint form of labour, motion and result" (AA, p. 36; so also p. 22). The Hindi words are *shram*, *gati* and *parinam*, the three that are translated elsewhere as effort, motion and result. *Gati* is also the word for the pace of work. The human being's "own pace of work is fundamentally the basis of measurement. With this, the quantity of production comes to light" (AA, p. 119). In making, then, all three can be counted. The effort is the days, the motion is the pace, and the result is the amount made, which is the days times the pace. Any two settle the third, as they do in general (§8.3). The days of work now in one sack are one divided by the pace, and so a better pace lowers them (§19.2). That making is a case of the three is the model's reading, but the words are the texts' own.

**Skill.** Labour is to be evaluated by five things together, "skill, proficiency, speed of work, time and means" (AA, p. 145). The model has a place for each. Time and speed together give the amount made, and means are the days past. Skill and proficiency could come in by the days that it took to learn them. If 600 days of learning and 300 of teaching stand behind 9,000 days of work, a trained day would count as 1.1 days. That way of counting is this book's proposal. The texts do not say how the five are to be put together.

### 17.3 Usefulness decides whether, labour decides how much

The texts name two grounds of value. What is exchanged is labour value, and it is exchanged on the basis of usefulness value (PS, p. 172). The value of an object "is determined on the basis of usefulness" (JVD, p. 168), and the two are linked in a chain: "Labour-based object, object-based usefulness, usefulness-based valuation" (AA, p. 49). The model reads this as an answer to two questions. Usefulness decides *whether* a thing counts. Work spent on what serves no need adds nothing. Labour decides *how much* of one useful thing goes for another.

This also removes an apparent conflict. The usefulness value of a kilogram of wheat "is the same as what it was one hundred years ago" (JV, p. 123), and "The object value remains constant" (JV, p. 137). Yet the village is also to bring about a decrease in the value of labour, along with faster production of every object (AA, p. 145, in a sentence whose grammar is not clear). If two different values are meant, both can be true. A sack of wheat feeds as many people as it did, and it takes fewer days to grow.

**The four sides.** To over-value a thing is to take it to be more than its form, properties, essential nature and *dharma* (PS, p. 6). Full evaluation therefore takes in all four sides of a unit (§§8.2, 28.2). The account of days shows none of them. It says how a thing came about, not what it is, and that is why it needs usefulness beside it.

**Where labour alone is not enough.** The sums of §17.1 assume that each making gives one product. Keeping animals gives milk, ghee, fuel and manure together (AA, p. 134). Labour then settles only what they are worth together, and something else has to divide it. Usefulness may be what does so, but the texts do not say.

### 17.4 What the loop test misses

An exact meaning for "free from profit and loss" (MVD, p. 269) suggests itself: nobody gains by going round any loop of exchanges. This is so exactly when all rates come from one list of values (B.4). The test turns out to be too weak. Take any price list, with any profit in the prices. Going round a loop still gains nothing, because every rate is a ratio of two prices on the one list (B.34). The loop test finds a list that contradicts itself. It never finds one that is merely unjust.

There is a test that does. Take a day's work, spend it on any good, and see what it brings in once the goods used up have been replaced. Under labour values it brings in the same, whatever it is spent on. Under any other list some days bring in more than others (B.34). This tests the rates. Where people work for another's pay it must also be asked whether the pay is all that the day brings in, since there is a special case in which profit leaves every rate as it was (B.35). The test has to be made where goods are made, not where they are exchanged. That is where the texts put it. The committees for production and for exchange "will jointly determine the quantity, quality and values of labour relating to production for the whole village" (AA, p. 143).

## 18. Profit and prosperity

### 18.1 What a mark-up does

Let everyone in the worked village add 10 per cent to cost, with a day's work paid 1.

| Good | Labour value | Price with 10 per cent added | What a day's pay then buys |
|---|---|---|---|
| Grain | 5 | 5.63 | 0.888 of a day |
| Cloth | 4 | 4.60 | 0.869 of a day |
| Tool | 10 | 11.12 | 0.899 of a day |

Three things can be read off, and they hold in general (B.35).

- **A day's pay buys less than a day's labour.** Wherever something is added to cost, those who live by their work get back less work than they give. This is an exact sense for the statement "Profit mentalities are invariably exploitation-based" (AA, p. 120).
- **The rates bend even when everyone adds the same share.** The share is added again at every step of making, so that work done long ago is charged many times. Goods that hold more past labour are raised more. A toolmaker who sells a tool worth 10 days gets cloth worth 9.67 days for it, although both sides added 10 per cent.
- **No mark-up is marked out from the rest except none.** In the worked village any mark-up below 900 per cent gives a consistent price list, and nothing in the makings says which to take. "There is no point of satisfaction in accumulation; hence profit has no definite measure, and therefore it is not universal" (SB, p. 234). At zero, and only there, a day's work brings a day's labour.

### 18.2 Which method wins

Suppose that families take up a new method whenever it costs fewer days at the values of the moment. No good then ever becomes dearer, the search comes to an end, and it ends at the same values whatever order the methods were tried in and whatever the village happens to need (B.36). Labour values are a good guide. Following them leads the whole village to the least work. The guide assumes that there is land and ore enough for the methods chosen, and §§19.1 and 20.1 return to this.

Profit spoils the guide. Suppose that a piece can be made with one tool and 1 day's work, which is 11 days in all, or with half a tool and 7 days' work, which is 12. At labour values the first method wins. If 50 per cent has to be earned on what is laid out for tools, the first costs 16 days' pay and the second 14.5. The second wins, and every piece takes the village a day more.

### 18.3 Even on average is not enough

It might be thought that small gains and losses even out, so that exchange need only be even on average. That does not work. Let families meet in pairs, and let each meeting be fair in the sense that either side is as likely to gain as to lose the same amount. As long as the stakes do not fade away, one family ends with practically everything, and the chance of being that family is each one's share at the start (B.37). In a run with twelve equal families and stakes of a fifth of what the poorer one held, one family held more than 99.99 per cent after 400,000 meetings. Nobody had cheated. Economists call this the yard-sale model (§20.6).

The model leaves out work and use, which can hold the drift back, so this is no forecast. It does show why evenness is asked of every exchange (AA, p. 76) and not of the average. A holding that grows without work goes faster still. At 5 per cent a year a thousandth of the whole becomes the whole in 142 years. The loans of the reserve bear no interest (AA, p. 137). Until such reserves are established everywhere, though, members whose savings it uses are to get the interest that other banks pay (same page).

### 18.4 When there is something over

Prosperity is production in excess of need (PS, p. 191; MVD, p. 72). In the account of days this means that what a family needs is worth fewer days than it works. In the worked village a family needs 20 sacks of grain, 10 lengths of cloth and 2 tools for a year, which is 100 + 40 + 20 = 160 days. If it works 200 days, 40 are over.

For the village as a whole the condition is as simple. Work has to be renewed by food, clothing and shelter. There is something over exactly when the goods that renew a day's work hold less than a day's labour (B.38). What is over does not come from exchange. It comes from this, that a person renewed by less than a day's labour still gives a whole day's work.

The texts say why this can be expected (MSM, pp. 63–64). A human being is *jeevan* and body together. The body's strength is limited, and what production serves is the body's need. The strength and power of *jeevan* are inexhaustible, and in production they are deployed through the body. It is therefore natural for people to produce more than they need. To those who know *jeevan*, needs "appear limited", and "trust in production in excess of need is natural" (AA, p. 114). The model can place each part of this. Need has a measure, and a person has only so many days. What is inexhaustible comes in as understanding, and in the network it comes in as method, the one thing that is not used up by use and not divided by sharing. Better methods lower the days in every good (§19.2), and with need at a measure the margin then widens. That *jeevan*'s share enters through method is the model's reading and not a statement of the texts.

The texts expect prosperity to grow from one generation to the next, through means that are handed on and time that is saved (AA, pp. 106, 118). In the model, means handed on help in two ways. They are a store (§18.7), and they make methods possible that use more tools and take fewer days in all.

Prosperity in this sense is a line that can be crossed. (Right-use and security belong to it as well: AA, p. 113. The account of days shows only the first part.) Satisfaction is felt exactly at the point of being more than need, and accumulation has no such point (MSM, p. 63). Only the family can say where its line runs, because production in excess of need can be evaluated only within the bounds of the family (same page).

### 18.5 All can be prosperous at once

What a family has over is its own days less the value of its own need. Nobody else's margin comes into it. If exchange is even, if each family works more days than its need is worth, and if the right goods are made, every family has something over and can get what it needs (B.30, B.38). The aim of the texts, resolution and prosperity in all families (PS, p. 192), asks for nothing impossible. Profit for all would.

The texts go further: "For one family to be prosperous, it is indispensable that more than one family be prosperous" (AA, p. 62). The model comes close to this. To supply a hundred families of the worked village, 61 would grow grain, 16 weave and 23 make tools, and none of them could live on what it makes. Each needs others who make more of their own good than they use. The others can go on doing so only if their own needs are covered. That they must also have something over follows once there are bad years (§18.7).

### 18.6 Both sides can gain without profit

To be free of profit is not to be without benefit. "Just exchange and benefit constitute prosperity" (KD, p. 10), and the word for benefit there is not the word for profit (Appendix D). Ricardo's example shows how both sides can have it. England needs the work of 100 men for a year to make its cloth and of 120 to make its wine. Portugal needs 90 and 80. Let England give cloth for one lot of Portugal's wine, and count what each side would have spent on making for itself what it gets.

| | If a day is given for a day | If each product has one value |
|---|---|---|
| England | Gives 80 for wine that would take it 120, and saves 40 | Gives 105.3, and saves 14.7 |
| Portugal | Gives 80 for cloth that it could make in 72, and loses 8 | Gets cloth that would take it 94.7, and saves 14.7 |

In the last column the value of each product is the average of the two countries' labour, 95 for the cloth and 100 for the wine. Both sides then save, and they save the same. This is so in general (B.39). A day for a day helps both only if each gives what it makes in fewer days than the other. One common value for each product, taken over both sides alike, helps both whenever their relative paces differ at all, and at the plain average of their labour the two savings are always equal.

Exchange between nations is to be free from profit and loss, and it can be so only "when it is based on object-value and labour-value" (MVD, p. 269). In the model the two go together, provided that the value belongs to the product and not to each side's own time, as in the village (§17.2). One caution applies. The common value has to be taken over all who can make the good. If it were worked out afresh from those who still make it, it would slide back to a day for a day as soon as each side had turned to what it does best.

### 18.7 A margin needs a store

Security of exchange is defined by two things, production in excess of need, and storage (PS, p. 172). In the model both are needed (B.40). A family with no margin runs out sooner or later, however large its store. A family with a margin and no store runs out in its first bad year. With both, the chance of ever running out falls away quickly as the store grows. Suppose that a family has 40 days over on average, but that in one year in ten its work brings in nothing and the whole need of 160 days comes out of the store. A store of 442 days, less than three years' need, keeps the chance of ever running out below one in a hundred.

If bad years come to different families at different times, one common store of that size serves a whole group by the same estimate. If they come to all at once, as in a drought, it does not. This is a reason for the common reserve of a village (JVD, p. 188) and for villages to supply one another and link their reserves (AA, pp. 72, 138).

A store is not accumulation. Its purpose sets its size, and past that size more of it adds almost nothing. There is a natural limit as well, since grain keeps for one, two or even four years and then rots (JV, p. 153).

## 19. The village

### 19.1 The rule for wheat, and the land

A method is given for setting the first value: "wheat is sown in a village in several circumstances. Production too occurs in various quantities. It is natural for its generalisation to take the form of a common value at the midpoint of the quantities produced" (AA, p. 66). Take three fields of equal size, each worked for 100 days, that yield 16, 20 and 30 sacks.

| Rule | Sacks per field | Days per sack | Credited for the 300 days worked |
|---|---|---|---|
| The mean of the harvests | 22 | 4.55 | 300 |
| The middle harvest | 20 | 5 | 330 |
| Halfway between the least and the most | 23 | 4.35 | 287 |
| The mean of the days per sack | | 4.86 | 321 |
| The poorest field in use | 16 | 6.25 | 412½ |

The Hindi word is *madhya bindu*, "middle point", and any of the first three can be called that. Only the mean credits the growers with exactly the days that they worked (B.41). A rule that credits more writes claims into the reserve that no one's work stands behind. A rule that credits less leaves the growers short. The passage speaks of the middle of the *quantities*, and this turns out to be the right thing to average. The days per sack are not. The last line is Ricardo's rule, which is discussed in §20.6.

The mean settles the total. It does not settle the shares.

| Field | Days | Sacks | Credited at 4.55 days a sack | Difference |
|---|---|---|---|---|
| Poor | 100 | 16 | 72.7 | −27.3 |
| Middling | 100 | 20 | 90.9 | −9.1 |
| Good | 100 | 30 | 136.4 | +36.4 |

All three worked alike, and the one with the good field comes out 36 days ahead. So "In the activity of the utilisation of labour there is neither profit nor loss" (AA, p. 76) holds for the growers together and not for each. If the difference is due to the soil, it is a gift of nature, and by the texts' own principle no one's monopoly (PS, p. 189). No passage was found that says what to do with it (§37.4). Three ways are open. The fields can go round, so that in time each grower has worked every field, and what then remains is the grower's own (B.41). A usual harvest can be set for each field and each grower judged by that. Or the share of the land can go to the village as a whole. If instead the difference is due to better work, §19.2 applies.

### 19.2 When work gets easier

Suppose that someone finds a way to grow a sack with 3.1 days' work in place of 4. The labour value of grain falls from 5 days to 4, and that of cloth, which uses grain, from 4 to 3.8. In general a better method never raises a value (B.36, B.42). Three things follow.

- **Everyone's margin grows.** A family's need for a year falls from 160 days to 138, so that a family that works 200 days has 62 over in place of 40.
- **The finder gains only until the list is revised.** At the old value each sack costs 4.1 days and brings 5. Once the method is shared and the value set anew, that gain is gone. The texts ask for such sharing. To teach what one has learnt is a work of kindness (AA, p. 140), and the village is to make "the excellence of any one family accessible in all families" (AA, p. 145).
- **The books go out of step with the store.** A hundred sacks entered at 500 days are worth 400 after the change. Those who brought them are owed more days than the grain now holds. The texts expect values to move, since the security committee is to stay alert to the motion of the assessment made on the day when village self-governance is established (AA, p. 145). They do not say who bears the difference.

Whatever changes in values, the texts hold, "is a change of symbolic currency alone. No change at all occurs in objects" (AA, p. 53). The prices given with this statement (AA, pp. 52–53) bear it out for cement and gold, which both rose a hundredfold. Rice rose between 25 and 175 times, so its rate against the other two did change. The statement holds for usefulness, and it cannot hold for the labour in a good.

### 19.3 The exchange-reserve

If ten goods are exchanged directly, 45 rates have to be agreed. If all exchange goes through one reserve, ten values are enough. The reserve is a hub with a list. This is its strength, and it has a price. A hub has no loops, so no wrong value ever shows up as a contradiction. Nor does it higher up. The village reserve is to be linked with those of the cluster, the district and so on (AA, p. 138), and such a tree has no loops either. Everything depends on the list being right, and the list can be checked only against the makings (§17.4).

**Its own work.** Storing and carrying are work, done by about three persons for a hundred families (AA, p. 138). If half a day goes into storing and carrying each sack, grain comes in at 5 days and goes out at 5½, and nobody has profited. The texts allow for such costs, in that transport is deducted from the price paid to the grower (AA, p. 137).

**The market next door.** As long as the reserve keeps labour values and a market nearby does not, there is something to be made between them. Where everyone adds 10 per cent, a tool costs 2.42 lengths of cloth, and the reserve gives 2.50. Someone who starts with 100 lengths and goes back and forth empties the reserve of 1,000 lengths in nine rounds. By its own books the reserve has lost nothing, since it holds tools of equal value. But the cloth is gone. Something like this happened to Robert Owen's labour exchange in London. Tradesmen brought unsaleable stock from their shops, took labour notes for it, and carried off the best of the goods (§20.6). The arrangement in the texts avoids this at the start. The reserve first buys and sells at the rates of the nearby market, and what it gains by dealing with the outside goes to common facilities (AA, p. 137). The danger comes when the reserve goes over to labour values and the market beside it does not.

**Its currency.** The common reserve records labour value and symbolic currency side by side (JVD, p. 188). An entry in its books is a claim on goods and not a good. It covers no need until it is changed for something (AA, p. 50). A symbol is defined as what is not an attainment but seems like one (PS, p. 122).

### 19.4 The three stages

Justice in exchange is to be reached in three stages (AA, p. 143). First the value of labour is evaluated in the currency of the day. Then the currency is evaluated in labour. In the third stage the value of objects is evaluated on the basis of labour, usefulness and aesthetic value, free of profit, loss and accumulation.

In the model the second stage changes only the unit. When every price is divided by a day's pay, no rate between two goods alters (B.42). What people get for their work changes in the third stage and not before. The second has a use all the same. It puts prices and makings into one unit, so that the distance still to go can be read off good by good. In the village of §18.1 the list would then say 5.63, 4.60 and 11.12 days, where the makings say 5, 4 and 10. The security committee is to be alert that "unnecessary profit and unbearable loss do not occur" (AA, p. 145). The wording seems to allow that some of both remain for a time.

## 20. Where the measure stops

### 20.1 The earth

The account of days does not see the earth being used up. If each tool in the worked village takes five measures of ore, a hundred families draw 2,068 measures a year, and a deposit of 50,000 is gone in 24 years. All the while every family is prosperous.

A second account is needed, and it can be kept in the same way. The sum that adds up the labour behind a good also adds up the ore, wood or water behind it (B.43). The rule for this account is an inequality too: natural abundance is spent "in proportion to their regeneration" (MVD, p. 264; so also SB, p. 141; AA, p. 142). Neither account can stand in for the other, since either rule can be kept while the other is broken. Ore does not form again in any time that matters here, so for ore the rule allows only what is returned. "Exploitation of non-renewable materials" is listed under the tendency of the deluded human being (MVD, p. 264).

### 20.2 Inside the family

Inside a family work is not measured. One day one person does more, another day another, and "no need arises to weigh and measure this" (AA, p. 119). "In the family the goal is the product, not more or less labour" (AA, p. 120). Parents with little food give it to the child first (AA, p. 102). In the network these are gifts, and goods go by need.

The texts thus have two rules in one network, by need within the family and by labour between families. The second rule leaves out those who cannot work, and their need has to come out of the margin of others. In the worked village four families, each with 40 days over, can carry a fifth that cannot work at all. The texts provide for this, as help after accident, calamity or illness (AA, p. 145) and as kindness to the helpless (AA, p. 140).

### 20.3 A gift and a theft look alike

Higher value is given for lower in three situations: "(1) due to helplessness, (2) willingly, and (3) due to ignorance" (MVD, p. 67). In the books all three leave the same entry, one holding smaller and another larger. The second can be counted as a gift (question 20), and wealth got by gift is righteous (PS, p. 213). The first and third are taking. No rule that sees only the books can treat the three rightly (B.44). This is the simplest case of acting on a partial view (§28.2).

### 20.4 Evaluation, trust and justice

**Three errors.** The texts name over-evaluation, under-evaluation and mis-evaluation (SB, p. 146; AA, p. 53). In rates of exchange the first two are one error seen from two sides. To over-value one good against another is to under-value the other, and to over-value everything alike changes no rate at all. Symbolic currency has been over-evaluated and usefulness value under-evaluated (AA, p. 53), and in the model that is a single step. Mis-evaluation is of another sort. Whoever takes a rope for a snake has the kind wrong and not the amount, and no correction of rates mends that.

**Trust.** Trust is the continued fulfilment of values in relationships (PS, p. 175). Even exchange is one part of it, the part that concerns goods. §18.3 shows why it has to be even each time. An exchange that is even only on average cannot be counted on by those whom the average passes over.

**Justice.** One sentence draws the line that this section needs. Under one kind of rule, exchange "is free from gain and loss for oneself or others. It is not, however, free from class-sentiment" (KD, p. 15). Freedom from profit and loss is therefore not yet justice. Justice asks for four things: that the relationship is recognised, that its values are fulfilled, that they are evaluated, and that both sides are satisfied (PS, p. 103; Axiology study, Appendix A.2). The books can show a part of the third. "It cannot be deemed just if both sides are not content" (JV, p. 98).

The values in relationship do not behave like goods. They are not used up by being given: "however much one evaluates and however much one communicates values, the powers natural to jeevan for evaluating and communicating always remain arising" (AA, p. 19). In this they are like methods. The order between the two is plain in the texts: "the working system of the cyclical economy becomes meaningful only after balance in human relationships" (AA, p. 21).

**Who does the weighing.** People living in animal consciousness apply the perspective of profit "to physical vocation and its use", while in an awakened tradition justice, *dharma* and truth are decisive (KD, p. 10). In the model the perspective of profit stays with form and property, and only the other three reach essential nature and *dharma* (§28.2). Someone who weighs by profit sees the goods and the price. The person on the other side is not in that view, and neither is the earth.

### 20.5 Its place in the whole

Each size of human living has a mark of its own (§31.3). This part of the model bears on all four and covers none of them completely. It comes nearest with prosperity.

| Mark | What this part adds |
|---|---|
| Resolution, in oneself | A need that has a measure, without which no one can know that anything is over (§18.4), and evaluation that neither adds nor takes away (§20.4) |
| Prosperity, in the family | Work that covers need with something over, for all at once, and a store for bad years (§§18.5, 18.7) |
| Trust, in society | Exchange that is even each time (§18.3), as one part of trust |
| Coexistence, in the universal order | A second account, in which what is used forms again (§20.1) |

It also joins the family to the larger wholes. Through exchange the work of many becomes the covered need of each, from the family through the village to the tree of reserves above it. In the terms of §34.1, each family is in order in itself when its days cover its need, and takes part in the larger order when what it gives covers what it takes.

### 20.6 What economics says

| In the texts | In economics | Relation |
|---|---|---|
| Goods are exchanged by the value of labour (PS, p. 172; AA, p. 15) | [Smith](https://www.econlib.org/library/Smith/smWN.html?chapter_num=9) held that labour was the only rule of exchange "in that early and rude state of society" before stock was accumulated and land owned | Same form. For Smith the rule ends when tools and land have owners. The texts keep it by leaving nature unpriced and counting tools as past labour. |
| Usefulness decides whether, labour how much (§17.3) | "If the thing is useless, so is the labour contained in it" ([Marx](https://www.marxists.org/archive/marx/works/1867-c1/ch01.htm)) | Agrees |
| There must be a common measure (AA, pp. 15, 119) | "All goods must therefore be measured by some one thing" ([Aristotle](https://classics.mit.edu/Aristotle/nicomachaen.5.v.html)) | Agrees on the need for one. For Aristotle the measure is need (*demand* in the English). |
| "Evaluation can be made only of labour" (AA, p. 112) | Since the 1870s most economists have explained prices from what one more unit is worth to the buyer ([Jevons](https://www.econlib.org/library/YPDBooks/Jevons/jvnPE.html)), later together with what one more unit costs to make | Conflict as an explanation of market prices. The texts do not claim that markets follow labour, only that exchange should. In one case the two agree: with one product to each making, no profit, and nothing scarce but labour, prices [do not depend on demand](https://escholarship.org/uc/item/5n26p4pv). |
| The common value lies at the middle of the harvests (AA, p. 66) | Marx takes the labour needed with average skill under normal conditions. [Ricardo](https://www.econlib.org/library/Ricardo/ricP.html?chapter_num=3) takes the least favourable land in use. | Agrees with Marx, and conflicts with Ricardo. Under his rule better land yields a rent to its owner, and the growers are credited with more days than they worked (§19.1). |
| One's profit is another's loss (AVD, p. 275; reported as a belief of economics itself in AA, p. 5) | True of any one measure. Both sides can gain by their own needs, and an exchange can still be [unfair although both gain and agree](https://plato.stanford.edu/entries/exploitation/). | Agrees, when one measure is meant |
| Profit rests on exploitation (AA, p. 120) | The [fundamental Marxian theorem](https://en.wikipedia.org/wiki/Nobuo_Okishio): profits are positive exactly when workers get back less labour than they give. In more general economies the usual definitions [do not keep it](https://www.ier.hit-u.ac.jp/Common/publication/DP/DP549.pdf). | Same form, within the same limits (one product to each making) |
| People can produce more than they need (MSM, p. 64; AA, p. 114) | The daily cost of keeping labour going and what it does in a day "are two totally different things" ([Marx](https://www.marxists.org/archive/marx/works/1867-c1/ch07.htm)) | Same form. For Marx the difference goes to whoever hires the labour. In the texts it stays with the family that works. |
| Need has a limit and accumulation has none (AA, pp. 46, 114; MSM, p. 63) | [Aristotle](https://classics.mit.edu/Aristotle/politics.1.one.html): wealth for a good life is limited, and there is "no bound" to the riches got by trade | Agrees |
| Exchange between nations by object value and labour value (MVD, p. 269) | [Ricardo](https://www.marxists.org/reference/subject/economics/ricardo/tax/ch07.htm) held that the rule for one country does not hold between countries. Both gain by [trading on relative paces](https://en.wikipedia.org/wiki/Comparative_advantage). | Agrees if each product has one value, and conflicts if a day is to be given for a day (§18.6) |
| Exchange by labour through a common reserve (AA, pp. 136–138, 143) | [Owen's Labour Exchange](https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Labour_Exchange) of 1832 closed in 1834. It lacked sound valuers, could not tell skilled from unskilled work, and was used by tradesmen to exchange unsaleable stock for the best goods. [Warren's Time Store](https://en.wikipedia.org/wiki/Cincinnati_Time_Store) (1827–1830) charged for the shopkeeper's time and is counted a success. Many [time banks](https://en.wikipedia.org/wiki/Time-based_currency) today count every hour alike. | Tried, with mixed results. Owen's troubles were with the list of values, with usefulness and with the market next door, the points on which the model says the reserve depends (§§17.3, 19.3). |
| Production in excess of need, and storage (PS, p. 172) | The theory of [ruin](https://en.wikipedia.org/wiki/Ruin_theory) in insurance | Same form (§18.7) |
| Use in proportion to what forms again (MVD, p. 264) | [Input–output tables](https://www.cambridge.org/core/books/abs/inputoutput-analysis/environmental-inputoutput-analysis/A1048A88EE6213301A079B741A43A7C2) that also count materials and pollution | Same form (§20.1) |
| The reserve keeps a list of what each family will need (JVD, p. 188) | [Hayek](https://www.econlib.org/library/Essays/hykKnw.html): what has to be known is scattered among many people, and prices gather it | Open. The model says how goods are valued. It does not say how a large society finds out what to make. |
| Barter came first, and money after it (AA, p. 4) | No society is known to have [lived by barter](https://en.wikipedia.org/wiki/Barter) before money | Conflict. Nothing here rests on it. |
| Paper currency is the symbol of a symbol, gold (AA, pp. 6, 52; SB, p. 170). Valuation can be free of both (AA, p. 51). | The last tie between the dollar and gold [was cut in 1971](https://history.state.gov/milestones/1969-1976/nixon-shock) | The description is out of date. The proposal does not depend on it. |

Two further results from economics are used above. That fair meetings end with one holding everything is known from the [yard-sale model](https://en.wikipedia.org/wiki/Yard-sale_model). A [short proof](https://arxiv.org/abs/2308.01485) also covers the case in which the richer side is more likely to gain. That a difference in prices between two markets draws goods from one to the other is [arbitrage](https://en.wikipedia.org/wiki/Arbitrage), which is what empties the reserve in §19.3.

### 20.7 What is left out here

This part says nothing about how need gets its measure, which belongs to resolution and so to Part VI. It takes goods as divisible, methods as known and one year as like another. Taxes, interest between banks, and how buyers and sellers arrive at prices in a market are not treated. Neither is the question how a large society decides what to make. The nine established and nine expressed values appear only at the border, in §20.4.

Two findings would change the list. If a passage were found that gives nature's materials a value of their own in exchange, a second measure would stand beside labour, and §17.1 would have to be redrawn. The sentence on natural abundance "being at hand" (AA, p. 119) is the nearest to this that was found. If one were found that wants each side's own time to be matched, one value for each product would fall, and most of §18.6 with it.

# Part V. *Jeevan*

**What the texts say.** An atom to which nothing is lacking completes itself at one stroke and is from then on a conscious unit, *jeevan* (MVD, p. 91; SB, p. 59). No particle ever enters or leaves it again (SB, p. 55). It has five faculties, each with one activity that takes in, called strength, and one that gives out, called power (KD, p. 145). It operates a body. Before awakening only four and a half of the ten activities are effective (JV, p. 73).

**What this part shows.**

- **Seven changes carry what the texts say of *jeevan*:** completion, joining a body, receiving a signal, opening a change of the body, parting from it, activity completeness and conduct completeness (§22.4).
- **What *jeevan* receives and what it opens is a pair that the texts themselves make.** Each of its five faculties has one activity that takes in, called strength, and one that gives out, called power (§22.1).
- **Opening adds nothing to what a body can do.** Some changes of the body wait until they are opened, and the body's food pays for them. *Jeevan* can therefore act without altering its make-up and without giving up energy (§§22.3, 23.1).
- **For the same reason no balance of matter or energy can show that it is there.** Strike *jeevan* out of any course of events, and what is left is a course that the body's own list of changes allows (§23.1).
- **Completion is a wide step.** No atom that keeps the texts' rule for the nucleus is one particle away from it. About half as many particles as the complete atom has in orbit must change place at one stroke (§21.4).
- **What a *jeevan* has reached is held.** Matter is kept, labour value is carried, and a method is copied. A level of understanding does none of these. Each *jeevan* reaches it for itself, and nobody can hand it over or force it (§§23.4, 23.5).
- **The body settles what can be done and what can show. *Jeevan* settles what is done** (§23.3).
- **Only one thing could show *jeevan* from outside: something that it keeps and the body does not.** The statement that memory is not in the brain is therefore no side issue. If everything that *jeevan* keeps were also written in the brain, nothing seen from outside could tell whether it was there (§24).
- **Before awakening, more is given out than taken in.** Of the four and a half activities then at work, one and a half take in and three give out. More freedom does harm as long as the view does not keep up with it (§25).
- **Awakening runs one way under two premises.** A lead that brings strain is given up, and a lead that brings none is kept. The right lead must also have a chance of being tried, and that chance comes from tradition or exploration (§25.3).
- **Information and knowledge have different places.** Information belongs to signs, which are made, copied and lost. Knowledge is the level that a *jeevan* has reached (§23.7).
- **Each feature of *jeevan* has a relative in physics, and nothing known has them all.** The closest single object is an enzyme with several working sites, and the closest kind of system is a controller of fixed make-up (§26.1). The five strengths and the forces of physics can be read by one rule (§26.3).
- **Three statements do not fit what is known, as they stand:** that the brain has no place for memory, that *jeevan* is present as long as blood circulates, and that the body cannot function at all without it (§§24.3, 26.4).

> **What formalizing helped with.** It split one puzzling statement, that *jeevan* acts on matter and is untouched by it, into a part that is consistent and a part that is a premise (§23.1). It showed what evidence from outside would have to look like, and why the statement on memory cannot be dropped without loss (§24.2). It measured the width of the step to completeness, and it found that before awakening more is given out than taken in; no passage was found that remarks on either (§§21.4, 22.1). And it turned the continuity of awakening from an axiom into a result that rests on two premises (§25.3).

## 21. Completion

### 21.1 The terms

| Term | In the texts | In the model |
|---|---|---|
| Constitutional completeness (*gathanpurnata*) | The particles at the centre and in orbit are satisfied in a definite number, and none is taken in or given up any more (PS, pp. 64–65; SB, p. 55) | An atom whose make-up no change on the list alters |
| Transition (*sankraman*) | A step with no way back (JVD, p. 114; PS, p. 203) | An arrow that no chain of changes undoes |
| *Jeevan* | The complete atom, a conscious unit (SB, p. 55; KD, p. 61) | A unit with a fixed make-up and a condition that can change |
| Strength (*bal*) and power (*shakti*) | Strength is state. The activity that projects it is motion, and is called power (KD, p. 145; JV, p. 62). | Ways of taking in, and ways of giving out |
| Turning in (*pratyavartan*) and turning out (*paravartan*) | Evaluating and accepting; communicating and expressing. The two together are the cycle of *jeevan* (PS, pp. 79, 108, 123). | Receiving and opening |
| Signal (*sanket*) | What passes between *jeevan* and body by way of the brain (SB, p. 205; PS, p. 155) | What a body lets through of itself and its surroundings |
| *Sanskar* | Acceptances towards completeness, which are carried forward (MVD, p. 90) | The part of the condition that has been accepted and stays |
| Enriched brain (*samriddha medhas*) | What a body must have if *jeevan* is to operate it (KD, p. 137; SB, p. 205; PS, p. 217) | What joining requires |
| Combined form (*sanyukt roop*) | An animal or a human being, as *jeevan* and body together (PS, p. 80; KD, p. 137; SB, p. 55) | Two linked units, each with its own make-up |
| Inexhaustible (*akshay*) | After an activity the fitness for further activity stays the same (PS, p. 31) | The same on both sides of every change |

### 21.2 What the texts say of it

An unfinished atom is bound to others in molecules, and it is bound by weight. When the activity of contraction and expansion in it increases, "it instantly breaks free from its group and attains constitutional completeness, becoming a jeevan atom" (MVD, p. 91). It gets there by the ordinary process of "particle inclusion and expulsion" (SB, p. 58), at the stage "when the required number of particles for its constitution are all integrated" (SB, p. 59). From then on "there is neither an increase nor a decrease in the number of particles in the atom" (SB, p. 55). One particle stands at the centre and is called *atma*. The others move in four orbits, called *buddhi*, *chitta*, *vritti* and *mun* from the inside out (MVD, p. 78; AVD, p. 118). It is free of molecular bondage and weight bondage, and bound by hope instead (MVD, p. 91). And "the atom does not return to its previous state" (KD, p. 63).

In the model completion is one more change on the list. An unfinished atom goes in, with whatever particles it still takes in or gives up, and one *jeevan* comes out. Two things set it apart from the changes of Part III. Nothing on the list undoes it, and nothing alters the make-up of what has come out. The bondage by hope shows in what it does next. It joins a body and operates it "through the force of hope" (KD, p. 77). How many particles it has, no text says, and the model leaves the number open.

### 21.3 What is still kept

Without completion the changes keep two numbers, that of the particles and that of the *jeevans*. (A third goes with them as a matter of course: there are as many living bodies as joined *jeevans*.) With completion on the list only the particles are kept. The number of *jeevans* can then grow, and it never falls (B.45). Three things follow.

- **The living are never more than the *jeevans*.** Every animal or human being with a *jeevan* needs one of its own. A growing population has to draw on *jeevans* that are free or newly complete. The texts take the *jeevan* of a child to be "already present in nature" (JV, p. 94), and find it reasonable that *jeevans* pass from one earth to another (KD, p. 77).
- **Each completion takes matter out of the round for good.** From a limited stock only so many can come (§9.5). On one earth this limit is out of reach. If each took 61 particles, a number that is only a guess (question 5 in chapter 37), the matter of the Earth would do for about 6 × 10⁴⁹.
- **No *jeevan* comes from another.** Bodies multiply by lineage and methods by copying. In the model *jeevans* come only from matter, one at a time.

### 21.4 How wide the step is

Two statements have to be fitted together. One is about every atom: "At least as many particles are present at the centre as in the orbits" (KD, p. 56). The other is about the complete atom: "There is only one particle in the centre" (AVD, p. 118). At least four are in orbit, since none of the four orbits is empty. No atom under the rule can then become complete by gaining or losing a single particle. The width of the step can be given exactly (B.46). If the complete atom has *o* particles in orbit, at least half of *o* − 1, rounded up, must change place at once. With four in orbit that makes two particles, and with sixty it makes thirty.

The atoms nearest to completeness have as many particles as the complete one, or one more, or one fewer, and about half of them stand at the centre. The step is then mostly a rearrangement. The crowded centre opens out into the orbits, and one particle stays behind. This fits both things that the texts say. The number is reached little by little, by taking in and giving up, and the arrangement at one stroke. Four orbits is also where gain and loss are said to balance (KD, p. 56), and it is the number that the complete atom has (MVD, p. 78).

This is a result about two statements in the texts. It is no evidence that such a step takes place, and no atomic nucleus is known to do anything of the kind.

### 21.5 Leaving the plane

A transition leads into a plane from which there is no way back. Planes were found by asking which kinds can lead to which (§8.1). Once *jeevans* join and leave bodies, this has to be said more exactly. A *jeevan* joins a body, the body dies and becomes soil, and some atom of that soil may one day complete itself. If "leads to" means only that one thing is used up and another is made, then *jeevan* leads to soil and soil to *jeevan*, and all planes fall into one.

The cure is to follow the particles. No particle of a *jeevan* ever goes into soil, because at death body and *jeevan* part as two units, each with particles of its own. Counted in this way the model has four planes in one line (B.47): matter with all bodies, living and dead; *jeevan* in the round between the animal and the deluded human being; *jeevan* in the round between the discerning and the deific human being; and the divine human being, who is in no round. These are the cycles of the glossary (PS, pp. 91, 105, 138). The body stays in the first plane throughout, even that of an awakened human being, because "the body is clearly a form of insentient nature" (SB, p. 55).

## 22. What *jeevan* takes in and opens

### 22.1 Taking in and giving out

The texts give each faculty of *jeevan* two activities. On one side are its strengths: tasting, weighing, direct seeing, enlightenment and realisation. On the other are its powers: selection, analysis, picturing, resolve and the evidence of realisation (PS, p. 32; KD, p. 145). "Strength is called state, and the activity that projects it is called motion" (KD, p. 145). The strengths are ways of taking in. Tasting is defined as an activity of receiving (PS, p. 40). Weighing, direct seeing and enlightenment are each defined as a turning in, natural to *vritti*, *chitta* and *buddhi* (PS, pp. 85, 199, 136). Realisation "is the activity of reflection" (AVD, p. 90), and reflection is the same word in another translation. To ask what *jeevan* receives and what it opens is therefore to use a division that the texts make themselves.

| Faculty | Takes in (strength, state) | Gives out (power, motion) | At work before awakening |
|---|---|---|---|
| *Mun* | Tasting (*asvadan*) | Selection (*chayan*) | Both |
| *Vritti* | Weighing (*tulan*) | Analysis (*vishleshan*) | Analysis, and half of weighing |
| *Chitta* | Contemplation (*chintan*), direct seeing (*sakshatkar*) | Picturing (*chitran*) | Picturing |
| *Buddhi* | Enlightenment (*bodh*) | Resolve (*sankalp*) | Neither |
| *Atma* | Realisation (*anubhav*) | Authenticity (*pramanikta*) | Neither |

(JV, p. 73; KD, pp. 145, 147; PS, p. 32; AVD, p. 91.)

Every *jeevan* "continuously operates through these ten activities", but before awakening only four and a half of them are effective (JV, p. 73). Of weighing, the half at work goes by pleasure, health and profit. The half still to come goes by justice, *dharma* and truth (JV, p. 73; PS, p. 32). What is tasted changes as well: sensations in delusion, and values once one is awake (PS, p. 40).

Set out in two columns, the four and a half show something on which no passage was found to remark. One and a half of them take in, and three give out. An infant begins with tasting and selection. Analysis follows, then weighing by the first three perspectives, and picturing (JV, p. 94). In an animal *mun* is at work, "while vritti and chitta remain neglected" (MVD, p. 278), although another page has three orbits "partially active" (MVD, p. 79). Where the two columns are equal, conduct is definite: one and one in the animal, and in an infant at first, and five and five in the awakened human being. In between they are not equal, and conduct is not definite either. "Every unit of nature, except humans, exhibits definite conduct" (JV, p. 48). §25 gives a reason why the two could go together.

### 22.2 What comes in

Four sorts of signal reach *jeevan*.

- **From the senses.** The body passes them on through the brain (SB, p. 205; MVD, p. 200).
- **From other people.** Words, acts and signs come by the same road. Since "teaching occurs through projection and study through reflection" (KD, p. 113), one person's turning out is what another turns in.
- **From what it has itself given out.** Turning in is first of all the evaluation of what was turned out (PS, p. 123). *Jeevan* sends its signals with "an inherent anticipation of response" (MVD, p. 84), and results "prompt further thought and reflection" (KD, p. 147).
- **From within.** *Mun* takes up the signals of *vritti*, *vritti* those of *chitta*, *chitta* those of *buddhi*, *buddhi* those of *atma*, and *atma* the signals natural to existence (PS, p. 142). These last do not come through a body, and what they tell never changes (§23.6).

In the model a *jeevan* is at any time in some *condition*. The condition contains its level and everything that it has accepted and keeps. What is accepted stays as the capital for further turning out (KD, p. 113, in the Hindi). The signal and the present condition together settle which conditions can come next, and the present one is always among them. They also settle which changes of the body it opens. All *jeevans* have the same make-up and the same range of conditions (JV, pp. 14, 40; SB, p. 59). They differ only in the condition that each is in.

So far this describes any controller. A thermostat takes in and opens too, and so does a computer. The form alone does not say what *jeevan* is. In the texts three things set it apart. It is one unit, whose make-up nothing alters. Taking up is its own act (§23.5). And something reaches it that does not come through a body.

### 22.3 What is opened

The changes of a living body are of two sorts in the model. Some go by themselves, such as digestion and repair. Others wait until they are opened, such as eating, moving, speaking, making and giving back. *Jeevan* never adds a change to the body's list. It opens one that is waiting, at a moment when everything that the change needs is there. The texts say that "jeevan operates the body; jeevan is not operated according to the body" (KD, p. 141), and that it "makes the body function only within its capability" (SB, p. 92).

The texts know a third sort between the two. The power of *jeevan* is said to spread through the organs of sense and to make the body lively, *jeevant* (PS, pp. 79, 155), and blood is said to circulate as long as *jeevan* is present (SB, p. 207). Such changes would go by themselves, but only while a *jeevan* is joined. Medicine does not bear this out for the blood (§26.4), so nothing in the model is built on it.

### 22.4 The changes

| No. | Change | What happens | Where in the texts |
|---|---|---|---|
| 1 | Completion | An unfinished atom becomes a *jeevan* | MVD, p. 91; SB, pp. 58–59 |
| 2 | Joining | A formed body with an enriched brain and a free *jeevan* become a living being | JV, p. 94; KD, p. 137; SB, p. 205 |
| 3 | Receiving | A signal comes in. *Jeevan* takes it up, or stays as it is. | SB, p. 205; PS, pp. 123, 142 |
| 4 | Opening | A change of the body that was waiting takes place | MVD, pp. 84, 200; KD, p. 141 |
| 5 | Parting | *Jeevan* is free again, with what it has accepted. The body becomes remains. | SB, p. 207; PS, p. 155; JV, p. 20 |
| 6 | Activity completeness (*kriyapurnata*) | All ten activities are at work, for good | KD, p. 64; PS, pp. 79, 203 |
| 7 | Conduct completeness (*acharanpurnata*) | Conduct shows it in the human tradition, for good | KD, p. 64; PS, pp. 79, 203 |

![Above, a body on the left and jeevan on the right. Signals pass from the body to jeevan, which opens changes of the body that were waiting. Jeevan has five pairs of activities, one taking in and one giving out, and those at work before awakening are shaded. Below, matter becomes jeevan by completion, one way only. Jeevan joins a body and is free again at parting, while the body goes back to matter.](completion-and-jeevan.svg)

*What* jeevan *takes in and opens, and how it joins and leaves a body. The numbers are those of the changes above. Matter goes round below.* Jeevan *goes between free and joined, and never back to matter.*

**Three completions.** Changes 1, 6 and 7 are the three transitions of the glossary (PS, p. 203). They complete result, effort and motion in turn: immortality of result, rest of effort, and the destination of motion (SB, p. 58). In the model each has a plain meaning. Result is complete when no change alters the make-up any more. Effort is complete when what leads within no longer brings strain (§25.3). Motion is complete when the rule by which one opens no longer changes, so that conduct is definite for good.

**Linked, not mixed.** In a mixture each part keeps its own conduct, and in a compound each gives it up (MVD, p. 42; MSM, p. 13). A living being is neither. It is two units, each with its own make-up, between which signals pass one way and openings the other. The State-Dynamic Model says the same when it calls this a joint form and not a third unit (§§6.3, 6.4 and Appendix A there).

## 23. What follows for acting and knowing

### 23.1 No balance shows it

Take any course of events in which a *jeevan* receives and opens. Strike out the signals and the conditions. What is left is a course made only of changes on the body's own list, each of them balanced in matter and energy. It also works the other way round. Every course of waiting changes that the list allows could have been opened by some *jeevan* (B.48). No weighing of matter or energy can therefore tell whether a *jeevan* was at work.

This answers half of the question how something can act on matter without altering its own make-up and without passing on energy. It gives no push. It settles which of several changes takes place. The body could have made any of them, and it pays for the one that it makes. The philosopher C. D. Broad made a similar proposal in 1925: a mind might redistribute the energy of the brain [without changing its amount](https://plato.stanford.edu/entries/mental-causation/). E. J. Lowe and Sophie Gibb have since proposed ways in which it would not even have to redistribute it (§2.3 of the same article).

The other half stays open. Where the body waits, something has to make the difference, and most accounts of the brain hold that nothing there waits for anything outside the physical world (§26.4). The model assumes that some changes do wait. This is its strongest premise, and no result here supports it. How little energy such an influence would need is worked out in §26.2.

### 23.2 What does not run down

To be inexhaustible is defined as this: after an activity, the fitness for further activity stays the same (PS, p. 31). In the model that is true of whatever stands unaltered on both sides of every change in which it takes part. *Jeevan* does so in its make-up, and the texts give the same reason: "Its powers and strengths are inexhaustible because the jeevan atom remains unchanged in its constitution" (JV, p. 40; so also SB, p. 80). A page that is being read is inexhaustible in this sense, and so is a catalyst. The claim is that acting draws nothing from the one who acts. It is not that energy is given out without limit.

Two things have to be kept apart from this. The body does run down. Eating and sleeping serve its needs (SB, p. 92), and how much can be opened in a day is limited by what it can pay for. And to be inexhaustible is not to be without change. The condition changes with everything that is taken up. This is how powers can become "more renewed and radiant" the more they are used (JV, p. 90).

One statement has to be read with this in mind. A human being is said to release "a greater measure of power than the fuel supplied to the body" (KD, p. 23). In the model this can be true of the powers of *jeevan*, and not of physical energy (§26.2).

### 23.3 The body sets the limits

Suppose that one body lets through all the signals that another does, and more, and can do everything that the other can, and more. Then any two conditions of *jeevan* that can be told apart in the second body can also be told apart in the first (B.49). A body can hide what a *jeevan* is, and it cannot show more than is there. According to the texts the human body "is capable of evidencing all ten activities of jeevan in the human tradition" (MVD, p. 79), and the *jeevan* atom "is the same in me, in you, in a newborn person" (JV, p. 14). In the model this agrees with the plain fact that a newborn child shows little. What does not show need not be missing.

The same goes for injury. A damaged brain lets less through, and in the model this is enough to explain why less shows. Whether it is also the true explanation is a question of fact (§24.3).

The work is thus divided. The body settles what can be done and what can show, and *jeevan* settles what is done.

### 23.4 Kept, copied, carried, held

Parts III and IV found three ways in which things fare through changes (§§11, 15.4). *Jeevan* adds a fourth.

| What | How it fares |
|---|---|
| Matter | *Kept.* No change alters the number of particles. |
| A method | *Copied.* The one who has it still has it, and another has it too. When the last carrier is gone, it is gone. |
| Labour value | *Carried.* It comes in with work, passes from good to good and from hand to hand, and goes out in use. |
| A level of understanding | *Held.* Each *jeevan* reaches it for itself. It is not used up, it cannot be handed over, and it stays with the *jeevan* when the body falls away. |

The last point rests on *sanskar*, which is carried forward (MVD, p. 90), and on the statement that *jeevan* "continues to exist even after death as it does while driving a body" (JV, p. 20). Study is a change in which a learner, a knower and a sign become two knowers and the sign (§23.7). In its numbers this looks like copying. The difference lies in who does it. A method can be taken over by imitation, and an understanding only by the one who comes to understand.

### 23.5 What cannot be forced

"No one has ever been able to force understanding upon another" (JV, p. 39). The model needs one condition for this to hold. Suppose that signal and present condition between them settled the next condition. Then a teacher who knew both could choose the signals that lead to understanding, and the learner would have no say in it. If it is always possible to stay as one is, no choice of signals can compel (B.50). Teaching can make understanding possible and likely. It cannot make it certain.

The texts also hold that "There is equal potential in all humans, young or old, to comprehend it" (JV, p. 34). In the model this says that no condition is a dead end, so that from each of them some way leads on. Having the same make-up does not prove it, because two *jeevans* of one make-up may stand in different conditions. It is a premise of its own.

### 23.6 What never changes carries no news

"The object of understanding doesn't vary. Any variation occurs in its expression" (JV, p. 49). [Information in the technical sense](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf) measures how far a signal could have been otherwise. A signal that is always the same has none (B.51). What *atma* takes up in realisation is therefore not a piece of information, however large. It makes a difference all the same, because the one who takes it up is changed by it. It is also the one lead that never brings strain (§25.3).

There is a cost. A *jeevan* that receives what never changes does just what one would do that was built with a slightly different rule and received nothing of the sort (B.51). From outside, realisation cannot be told from a rule that happens to be right. The same difficulty returns in societies that last (§31.5).

### 23.7 Knowledge and information

The texts tell knowledge (*gyan*) from information (*soochana*), and in the model the two have different places.

| Information (*soochana*) | Knowledge (*gyan*) |
|---|---|
| Signs, one more kind of thing that is made, copied and lost | The level that a *jeevan* has reached |
| Helps to choose among the steps already open | Settles which steps can be taken rightly (§25.2) |
| Spreads by copying | Has to be arrived at by each person |
| Can be false or out of date | Accepts a thing just as it is (PS, p. 76) |
| Carries form and property best | Reaches essential nature and *dharma* as well (MSM, p. 248) |
| Living by language and picturing alone is unstable (AVD, p. 160) | Awakening continues once it is reached (AVD, p. 216) |

Information is found in the senses (PS, p. 209) and has still to be tested by the six perspectives (PS, p. 170). One sentence sets the two terms side by side: people may have information of decline and still move towards it, because they lack clear knowledge of development (MVD, p. 291, in the Hindi).

Study turns the one into the other. A learner, a teacher who knows and some words become two who know, and the words are not used up. "A word can be a name indicating a reality" (AVD, p. 211), and study reaches its goal when that reality is understood (AVD, p. 149). "Without the light of realisation, study cannot enlighten reality" (KD, p. 113). The other way is exploration (MVD, p. 280).

There is a formal reason why words do not suffice. Take four things that stand in a round, each supporting the next, and give them four names. The names can be given out in 24 ways, and with four of these every sentence about the round is true or false exactly as before. No further sentence can choose among the four, but recognising just one of the things settles all the names. This is a small case of a [well-known argument](https://plato.stanford.edu/entries/realism-sem-challenge/) in the philosophy of language, due to Hilary Putnam. Nor does working on the signs help, because whatever is worked out from signs alone tells no more about a thing than the signs did. Claude Shannon, whose theory underlies the technical use of the word "information", set meaning aside [on his first page](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf).

Two uses of the word do not fit the table neatly. *Gyan* is also a name of the pervading ground (MVD, pp. 35, 174; PS, p. 222), and skill is counted as a part of knowing (PS, p. 76).

## 24. What could be found from outside

### 24.1 Two fields

A household has two fields and must sow one of them every year. A rested field feeds it and is tired afterwards. The field left alone recovers. A tired field that is sown again is ruined. Seen from the house both fields look alike, and a good harvest does not say which field it came from.

A herd on the same land has it easier. It goes where the grass is, and the grass shows which field is rested. The household does as well if it remembers which field it sowed last and sows the other.

From outside one can find out how much has to be remembered. Here two conditions are enough, "A was last" and "B was last", however rich the inner life of the farmer may be. In general the signals that went in and the acts that came out settle how many conditions there must be at least (B.52). [Edward Moore](https://www.cs.cmu.edu/~cdm/resources/Moore1956-gedanken-experiments.pdf) founded the theory of such experiments in 1956. What they do not settle is where the conditions are kept. A notch in the doorpost would serve as well as a memory in the brain or in *jeevan*.

### 24.2 Three cases

Suppose then that more is looked at than signals and acts, namely the whole present state of the body and its surroundings, down to the last particle. Two farmers each stand before two fields that are both rested again. The first sowed A last, and the second B. Their bodies are alike in every respect, and so are the fields. Will they do the same? There are three cases (B.53).

- **The present state settles the chances.** Then the two farmers are equally likely to choose A. Whatever *jeevan* did could be put down as one more law of bodies, and nothing seen from outside would ever show it. This is so if *jeevan* receives nothing, because it then stays in its first condition. It is also so if everything that it keeps is written in the brain as well.
- **The past counts beyond the present state.** The first farmer turns to B and the second to A, although nothing in body or field records what was sown last. This would be the sign.
- **What *jeevan* settles has no link with the past.** It would then look like chance.

Only the second case could be found. What would show *jeevan* from outside is therefore not an odd event in the brain, since a strange law of bodies is still a law of bodies. It is something kept that the body does not keep. Even that would not yet show that the keeper is one complete atom. In practice no two bodies are alike, but the question can be put in another form: does knowing a person's past add anything to the best account of the present state of the brain? This is an answer to a question that the Epistemology study leaves open, what observations would differ if *jeevan* were absent (§7.3 there).

Receiving and opening are both needed for this. Opening without receiving would be a law of the body, and receiving without opening would leave no mark in the world. *Jeevan* makes a difference only as the link between the two.

The result changes the standing of one statement. The glossary gives memory to *medha*, an activity, and not to *medhas*, the brain (PS, p. 155), and the brain is said to have no place that could hold memory (MSM, p. 20). This may look like an old remark on physiology that could be dropped without loss. It cannot. If it is given up in part, outer evidence can rest only on what is left. If it is given up altogether, nothing seen from outside could tell a person with a *jeevan* from one without. The ground for *jeevan* would then lie only where the texts mainly place it, in what each finds "within through examination" (KD, p. 61) and evidences in living. Constitutional completeness is among the points that they say cannot be "proven by instruments" (AVD, p. 66).

The clearest sign would be something that goes along from one body to the next, since the new body has no past in which it could have been written. The texts say that there is such a thing. *Jeevan* comes into a new body (JV, p. 55), what it has accepted is carried forward (MVD, pp. 90–91), and delusion and fear make themselves felt in every journey with a body (AVD, p. 88).

### 24.3 What experiments say about memory

- In mice, the cells that were active while something was learnt can be switched on again by light, and [the memory seems to come back](https://en.wikipedia.org/wiki/Engram_%28neuropsychology%29).
- In the same way mice were given [a memory of something that never happened](https://dspace.mit.edu/handle/1721.1/85964). They froze in a place where they had never been harmed.
- In mice that had been made to forget by a drug, the usual reminders failed, and [light on the marked cells still brought the memory back](https://bcs.mit.edu/news/researchers-find-lost-memories).
- A patient who lost parts of both sides of the brain [could form hardly any lasting memories](https://en.wikipedia.org/wiki/Henry_Molaison) after that. He could still think clearly, and learn new skills of the hand.

The model can take in the first two. Light does by hand what the body does otherwise, and *jeevan* takes a false signal for a true one. The third can be read in two ways. It shows that what seems lost may only be out of reach, as the model would have it. It also shows that the way back led through certain cells. The fourth is the hardest. If *jeevan* kept memories by itself, damage to the brain should block the passing of signals and not the keeping. This patient could talk and reason, so signals did pass, and yet almost nothing new was kept.

The question to put to such cases is whether access is lost, or content. Reports of an unexpected return of clearness in people with severe dementia, often near death, would speak for access. So far such cases have been [reported anecdotally](https://www.rand.org/pubs/external_publications/EP67925.html). What the experiments rule out is the strong form of the statement, that the brain holds nothing of memory at all. They do not rule out that *jeevan* keeps something as well. The [study of memory](../../Studies/Chitta-Brain-And-Memory/Chitta-Brain-And-Memory.md) in this collection takes up the same question.

### 24.4 An animal, a deluded human being and an AI agent

What sets a human being who has not yet awakened apart from an animal on one side and from an AI agent on the other? The three can be set side by side in the terms of the model.

| | An animal | A deluded human being | An AI agent |
|---|---|---|---|
| What it is | A body and a *jeevan*, joined | The same. The *jeevan* has the same make-up. | An assembly. No *jeevan* is joined to it. |
| What the body allows | Few acts, and senses that show what these need | Many acts, and the means to show all ten activities (MVD, p. 79) | What it has been built and connected to do |
| At work (MVD, p. 278; JV, p. 73) | One activity takes in, one gives out | One and a half take in, three give out | None of the ten. Signs come in and signs go out. |
| Conduct | Definite, by species | Not definite, since what leads keeps changing | Settled by its rules, what it has stored, and chance |
| What is kept | Held by the *jeevan* | Held by the *jeevan* | Written in its parts, where it can be read, copied and altered |
| Going further | Not in this body | Always possible (JV, p. 34) | It has no level that could rise. Better rules and stores change what it does. |

That an animal's body does not allow more is inferred from what is said of the human one. The last column is this book's reading, since the texts speak of machines and not of AI. The [technical note on AI](../../Studies/Artificial-Intelligence-And-Coexistence/Technical-Note-AI-And-The-122-Activities-Of-Jeevan.md) goes further into the comparison (§1 there).

From outside, the third can look much like the second. The model names the one difference that could be found. Everything that an AI agent does is accounted for by the present state of its parts, with chance. If the same turned out to be true of human beings, nothing seen from outside would tell the two apart (§24.2). One result holds for all three, because it speaks only of acts and views. Whoever is given more acts without a wider view can keep up fewer situations.

## 25. Opening more than one takes in

### 25.1 Blind and chosen

The two fields can be rested or tired, which makes four situations. From some of them the household can go on for ever, depending on how it chooses.

| How the field is chosen | Situations that can be kept up, out of four |
|---|---|
| Whatever comes to mind | 0 |
| Always the same field | 0 |
| By remembering truly which was sown last | 3 |
| By seeing the state of the soil, as the herd sees the grass | 3 |
| By seeing the soil, and giving back to a tired field before sowing it | 4 |

A situation that can be kept up for good is one in balance (§9.1). Two things hold in general (B.54). A new act that a body can do never takes a situation away from those who choose with a full view of what is there, and never adds one for those who do whatever comes to mind. Often the first gain and the second lose. And a view that shows more never keeps up less.

### 25.2 The valley

Freedom therefore cuts both ways, and three ways of opening have to be told apart.

- **By the rule of the species.** An animal has few acts, and its senses show what these acts need. Its conduct is definite. In the example it can keep up three situations out of four.
- **By leads that change.** "Through imaginativeness and freedom of action, human beings began to carry out activities different from those of animals: felling trees, breaking stone, and digging soil" (KD, p. 137). Many more changes are open to them, while the taking in has hardly grown: one and a half activities against three. People "encounter difficulties when they attempt to live according to species-conformity" (JV, p. 49). In the example this is the household that does whatever comes to mind, and it can keep up none.
- **By understanding.** The view has caught up with the acts. Conduct is definite again, and all four situations can be kept up.

The middle way is worse than either end. It lies in a valley between two heights. There is no going back to the first, because the body leaves the acts open. The only way out leads forward.

One might expect each level of *jeevan* to open more changes than the one below it. In a human body, however, the changes are open at every level, and this is just what freedom of action means. What grows with the level is the set of changes that can be opened *rightly*. A change belongs to it if the view of that level shows when it is right. Whatever a coarse view settles is still settled on a finer one (B.54), so these sets are nested (Appendix A).

*Mun* is enough to take in form. Property and essential nature need at least *vritti*, and *dharma* needs *chitta* and above (§28.2). The glossary supports the last step, since the direct seeing of *chitta* is of form, property, essential nature and *dharma* together (PS, p. 199). Only when all the faculties are at work does the whole unit come into view. Until then one opens changes on a part of what is there.

### 25.3 When awakening runs one way

The strain in a person's inner line counts how often the lead has changed of late (§28.1 and B.7). Suppose two things. A lead that brings strain is given up, and a lead that brings none is kept. Suppose also that, whenever a lead is given up, the one that never changes has some chance of being tried. Then everyone comes to it sooner or later and never leaves it again (B.55).

The texts give a reason for the first premise. Sensations pass, and that they pass serves "as an alarm, an inspiration, and a direction" for awakening (JV, p. 164). The other conditions matter as much.

- **The chance.** Without it the round of changing leads goes on for ever. The texts name two sources for it: "Exploration", and "Following, Emulation, Study" (MVD, p. 280). The second needs a tradition that already has what is to be found.
- **Patience.** Strain left by earlier leads takes a while to die away, one step for each follower in the line. Whoever judges the new lead sooner than that gives it up along with the rest. If *atma* leads, four follow, and with the body five.
- **Fair judgement.** In the model only the lead can strain the line. If events outside can do so too, one also has to be able to tell which strain comes from the lead.

According to the texts awakening does not go back: "Realisation is continuous; it does not break apart" (JV, p. 164). Under these premises that is no new axiom. It follows from how leads are given up and kept. For the first completion nothing of the kind is at hand, and that it is never lost remains a claim of its own (§9.5). Decline inside a cycle also stays possible, as the glossary has it (PS, pp. 91, 138).

## 26. *Jeevan* and the sciences

### 26.1 The closest relatives in physics

This part began with a question. The constitution of the *jeevan* atom does not change, its inner arrangement can be wholly or partly at work, and it influences matter without changing itself and without passing on energy in the ordinary sense. What corresponds to that in physics?

The texts support each part of the description, with two refinements. What never changes is the constitution, while the state does change: the complete atom undergoes "qualitative change without any quantitative change" (SB, p. 55). And signals run both ways (MVD, p. 200), although *jeevan* is "untouched by physicochemical activities" (JVD, p. 114). Read together, the passages say that signals reach *jeevan* and that no physical or chemical change alters its make-up. Physics has no objection of principle to that.

Each single feature has a relative in physics.

| Feature of *jeevan* | Nearest relative in physics | Where the likeness ends |
|---|---|---|
| A whole whose parts never leave it | The proton. Its quarks have [never been found free](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-free-quark-searches.pdf), and [no decay has been seen](https://arxiv.org/abs/2010.16098); its mean life by the most-searched route exceeds 10³⁴ years | It has mass, and inside a nucleus it can turn into a neutron |
| Strength that use does not diminish | The charge of the electron | The energy for any work comes from the field, and the electron is pushed back |
| Inner parts not yet at work | Hydrogen gas, whose molecules [hardly rotate below about 60 K](https://openstax.org/books/university-physics-volume-2/pages/2-3-heat-capacity-and-equipartition-of-energy) | Cooling switches the motion off again |
| Once awake, it stays awake | The [switches that carry a dividing cell](https://doi.org/10.1038/ncb0707-724) past the point of no return | It comes from feedback in a whole network of reactions, not from one thing completing itself, and it needs a supply of energy |
| Influence that supplies no energy | The magnetic force, which turns a moving charge and [does no work on it](https://ecampusontario.pressbooks.pub/fanshawecollegephysics/?p=1459) | The magnet is pushed back |
| Influence without a force | The Aharonov–Bohm effect: a [fully shielded magnet](https://www.hitachi.com/rd/research/materials/quantum/aharonov-bohm/index.html) shifts an electron's wave pattern although the electron meets no magnetic field | It shifts a pattern and selects nothing |
| A guide that is not acted on | The guiding wave in [Bohm's version](https://plato.stanford.edu/entries/qm-bohm/) of quantum mechanics | One interpretation among several, and the wave has no aim |
| Steering by recognising | Maxwell's demon, which measures and then acts; [built in the laboratory](https://arxiv.org/abs/1009.5287) in 2010 | It must pay for its memory (§26.2) |
| A setting that decides the outcome and stays as it was | The control in a controlled gate of a quantum computer | In other respects the control [is disturbed](https://en.wikipedia.org/wiki/Phase_kickback) |

**The closest object** is an [allosteric enzyme](https://math.nyu.edu/~peskin/modsim_lecture_notes/monod_wyman_changeaux_allosteric.pdf), a protein with several working sites that can be switched on. Its make-up is fixed while its sites may or may not be at work. It is not used up, and it [adds no energy](https://openstax.org/books/biology-2e/pages/6-5-enzymes) to the change that it brings about. An ordinary catalyst such as platinum shares the last two features but has no inner parts waiting to be switched on. The likeness ends in several places. The enzyme switches off as readily as on. It acts only by contact, it speeds up what could have happened without it, and it can be destroyed.

**The closest kind of system** is an arrangement and not an object: a controller of fixed make-up, some of whose functions are not yet enabled. In control engineering a [supervisor](https://en.wikipedia.org/wiki/Supervisory_control_theory) watches a process and permits or blocks its steps. It can prevent a step but cannot force one, and it supplies none of the energy. The body in the same way runs on food, while *jeevan* sends signals to the brain and awaits a response (MVD, p. 84). A computer chip whose circuit is complete when it is made, but some of whose blocks are enabled only later, shows how a fixed make-up and partial activity go together. The likeness stops at the way the blocks are enabled. In a chip a message from outside does it. In the texts no message can, because each person has to arrive at understanding (§23.5).

Influence of this kind involves no contradiction. In the joined list (§33.1) *jeevan* adds and removes nothing, and yet the whole goes on or runs down according to which of the waiting changes are opened. In physics the model of such a controller is Maxwell's demon, whose modern theory treats [information as a physical resource](https://arxiv.org/pdf/1111.5769).

### 26.2 Where physics objects, and where it is silent

Physics objects to one version of the claim. In ordinary quantum mechanics, a thing that always ends up just as it would have done alone, whatever state it began in, can pass nothing about its state to anything else (B.5). If physics applies to *jeevan* at all, then acting on the brain must disturb it in some respect. The disturbance need not touch the setting that does the guiding, as the last row of the table shows. The texts can be read in keeping with this, provided that "untouched" refers to the constitution of *jeevan*, since they also say that it receives signals and develops.

On energy there is less conflict than one might expect. The least cost of a yes-or-no decision, set by the demon's memory, is about 3 × 10⁻²¹ joule at body temperature. A million million such decisions a second would take about three billionths of a watt, while a body fed 2,000 kilocalories a day runs on about 100 watts. A controller could guide the body on almost nothing. For the same reason an energy balance cannot decide whether there is one. In a [classic series of measurements](https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Dietetics) on 15 people over more than 270 days, the energy given out matched the energy taken in to about one part in a thousand on average. That leaves room for a controller and rules out a source of power of any size. It bears on the statement that a human being "releases a greater measure of power than the fuel supplied to the body" (KD, p. 23). The Hindi has the plural *shaktiyan*, the word used just before for conscious powers, so physical energy may not be meant. If it is, the measurements contradict the statement.

On three points physics has nothing to offer in support. No wave to or from *jeevan* has been detected. Every known atom has weight. And no known atom becomes sentient by completing its make-up. The texts do not expect it to be otherwise. Mediative power "has not been measurable" (SB, p. 250), and of twelve points that include constitutional completeness and the two later transitions, none can be proved by instruments, though anyone can understand them and evidence them in conduct (AVD, p. 66).

The nearest scientific proposal is that of [Beck and Eccles](https://pmc.ncbi.nlm.nih.gov/articles/PMC50549/) (1992), in which the mind shifts the odds of single quantum events at nerve endings. It has no accepted evidence. By §24.2 a shift in the odds would not be enough by itself, because it could be put down as one more law of the brain. The odds would have to depend on something in the person's past that the brain does not hold.

### 26.3 The five strengths and the forces of physics

The texts pair the electromagnetic force with *mun*, the gravitational with *vritti*, the weak with *chitta*, the strong with *buddhi* and the mediative with *atma* (SB, pp. 84–85). By itself this is a list of names. It becomes a rule when three other statements are put beside it. The five strengths are present in insentient nature too, down to the atom (SB, p. 81). Matter is held by molecular bonds and by weight, and *jeevan* is free of both, but while deluded it is held by hope, thought and desire (KD, p. 106; AVD, p. 109; SB, p. 111). And release from these last three bonds "is the true form of awakening" (AVD, p. 109). Together they describe one fivefold strength in three stages. In matter it binds. In delusion it binds again. In awakening it leads without binding. The bonds of delusion are released from the outside inwards, those of hope and thought by justice and that of desire by *dharma* (MVD, p. 139).

| Pair | In matter | In deluded *jeevan* | In awakened *jeevan* | Support |
|---|---|---|---|---|
| Electromagnetic, *mun* | Joins atoms into molecules; carries all contact, the senses and the nerves | Likes and dislikes; the bond of hope | Chooses by relationship | Argued: here *jeevan* meets the body (MVD, pp. 83, 200) |
| Gravitational, *vritti* | The bond of weight; acts on all bodies alike and shows only between two | Weighs by pleasure, health and profit (MVD, p. 126); the bond of thought | Weighs by justice, *dharma* and truth | Argued: the strength of *vritti* is called *tulan*, weighing (PS, p. 85), and weight is a bond (KD, p. 103; PS, p. 138) |
| Weak, *chitta* | Changes one kind of particle into another | Pictures what it wants; the bond of desire | Contemplates what is | Suggestive |
| Strong, *buddhi* | Holds the nucleus together | Ego (MVD, pp. 205, 279) | Holds firmly to what is understood | Suggestive |
| Mediative, *atma* | Balance from the centre of the atom | Regulates unseen | Leads the whole line | Stated (SB, p. 84; AVD, p. 103) |

A strength was read above as a way of being reached (§22.1), and this supports the first pair a little further. *Mun* is reached through the senses, and at their endings all of these work by contact or by light, which are electromagnetic. The three bonds and the ego that is left after them are the four joints of the inner line that are still open (§27.2). The column of delusion is thus complete, and it has one scale with the grades of awakening.

The mediative strength is no fifth push beside the others. It keeps each part at a good distance (KD, p. 103) and is described as "normalising the generative & degenerative excesses" (AVD, p. 103). Nuclear physics offers a small likeness, since the force between two nucleons attracts at about a femtometre and [repels when they come much closer](https://en.wikipedia.org/wiki/Nuclear_force), which settles a distance between them. Strength and power also keep their places in the comparison: strength belongs to state, as pressure does, and power to motion, as flow does (SB, p. 256). And the texts, like physics, look for one force behind the several. For them it is "essentially magnetic force, signifying its being soaked in Omnipotence" (SB, p. 61).

Some things do not fit. The [strengths and ranges](https://openstax.org/books/college-physics-2e/pages/4-8-extended-topic-the-four-basic-forces-an-introduction) of the four known forces do not follow the order of the faculties. No fifth force has been measured. The texts give no reason for the weak and the strong pair, and the likenesses in those two rows were found with both columns in view, which makes them easy to find. A fair test would describe the four forces and the four outer faculties without naming them, and ask people to match the two lists. Chance alone gets all four right once in 24 times. Until that is done the pairing stands as a rule of reading, with two rows argued, one stated and two open.

### 26.4 What the other sciences say

| In the texts and the model | In the sciences | Relation |
|---|---|---|
| *Jeevan* takes in, keeps and gives out (KD, pp. 113, 145) | The [theory of machines with inner states](https://www.cs.cmu.edu/~cdm/resources/Moore1956-gedanken-experiments.pdf) | Same form, and the form of any computer too (§22.2) |
| *Jeevan* operates the body within the body's capability (KD, p. 141; SB, p. 92) | [Supervisory control](https://en.wikipedia.org/wiki/Supervisory_control_theory). Some events can be prevented and others cannot, and a supervisor that watches a process can hold back only the first sort. | Same form |
| Freedom of action needs understanding (KD, p. 137; JV, p. 49) | [Viability theory](https://en.wikipedia.org/wiki/Viability_theory) separates situations that can be kept up if something chooses from those that last whatever happens | Same form (§25.1) |
| *Jeevan* acts without supplying energy (§23.1) | Conservation laws [do not by themselves exclude](https://plato.stanford.edu/entries/mental-causation/) an influence of the mind | No conflict |
| Some changes of the body wait to be opened by *jeevan* | "Every physical effect has a sufficient physical cause" ([completeness of the physical](https://plato.stanford.edu/entries/mental-causation/)) | Conflict, if this holds without exception. The model needs exceptions only where something is opened. |
| The brain has no place for memory (MSM, p. 20) | The experiments of §24.3 | Conflict in this strong form |
| *Jeevan* is present as long as blood circulates (SB, p. 207), and it joins in the fourth or fifth month (JV, p. 94) | The heart of an embryo is active [about three weeks after fertilisation](https://en.wikipedia.org/wiki/Heart_development) | Conflict between the two statements. By the second, blood circulates for months before *jeevan* joins. |
| "The body cannot function at all without jeevan" (JV, p. 147) | A heart [taken out of the body](https://en.wikipedia.org/wiki/Langendorff_heart) can beat for hours. After brain death, organs [go on working](https://en.wikipedia.org/wiki/Brain_death) with a ventilator. | Conflict, if "at all" is meant strictly |
| Death is the absence in the body of the capacity to pass on and receive hope, thought, desire and resolve (PS, p. 155) | Brain death is the end of [the working of the whole brain](https://en.wikipedia.org/wiki/Brain_death) | Close. This definition fits the medical one better than the sign of the blood does. |
| Joining needs a developed brain (SB, p. 205) | [Box jellyfish](https://www.sci.news/biology/associative-learning-tripedalia-cystophora-12289.html) learn by association without a centralised brain. [Bumblebees](https://sciencedaily.com/releases/2017/02/170223142100.htm) learn from one another to move a ball for a reward. | Learning by itself is then no sign of *jeevan*. Where the line runs among animals is open (§37.5). |
| The complete atom is free of weight-bondage (MVD, p. 91; KD, p. 62) | All known matter has weight. The mass of a single proton stands for [1.5 × 10⁻¹⁰ joule](https://physics.nist.gov/cgi-bin/cuu/Value?mpc2). | Open. If weight vanished, this much energy for each proton would have to turn up. |

The model uses none of the statements marked as conflicts except one, that some changes of the body wait. The others can be mistaken without touching it. Only the one on memory has a price if it is given up altogether (§24.2).

### 26.5 What is left out here

This part treats *jeevan* as one whole and says little about the line inside it, which is taken up in Part VI. It says nothing about where *jeevan* is or how a signal crosses to it. The texts speak of a cloud form (SB, p. 80; MVD, p. 83) and of a wave (MVD, p. 84). A free *jeevan* has no signals and no openings in the model, since both need a body. What each person can find within is also left out, although the texts put most weight on it.

One finding would close the matter from outside. If the present state of the brain were shown to account for conduct as well as the whole past does, only the first case of §24.2 would be left. If it were shown that the past adds something, physiology would have to change.

# Part VI. The person

**What the texts say.** One line runs from things through the body and the five faculties to coexistence (MVD, p. 322). Where an outer faculty follows the next one in there is harmony between the two, and where it does not there is contradiction (MVD, pp. 275, 280). The four harmonies are happiness, peace, contentment and bliss (JV, p. 138). Just thoughts and the contemplation of *dharma* release the bonds of hope, thought and desire (MVD, p. 139). What is to be known is coexistence, *jeevan* and humane conduct (MVD, p. 260).

**What this part shows.**

- **Justice, *dharma* and truth each have two places in a person.** Each first shows where one faculty leads outwards, and is held only once that same faculty follows inwards. This is why justice seems to belong to *vritti*, *dharma* to *chitta* and truth to *buddhi*, and yet not directly (§27.3).
- **The bonds, the grades of awakening and the joints of the line are one scale.** A bond is a place where a faculty does not yet follow the next one in (§27.2).
- **Others can help with the first three joints, and nobody with the last** (§27.4).
- **Effort comes to rest when what leads no longer changes.** Until then no skill and no pleasure removes the strain (§28.1).
- **Whoever sees a part of a unit acts on a part.** A partial view is good enough exactly when no two units that look alike on it call for different treatment (§28.2).
- **Acting rightly takes two kinds of knowledge together,** of what the whole needs and of one's own place in it (§28.3).

> **What formalizing helped with.** It turned "not directly" into a rule with two places for each of justice, *dharma* and truth, and passages that seemed to disagree by one step now fit (§27.3). The bonds, the grades of awakening and the joints, which the texts treat on different pages, came out as one scale (§27.2). "Partial view" has become something that can be tested (§28.2). And it showed why knowledge of humane conduct needs the other two and cannot be replaced by either (§28.3).

## 27. The line inside a person

### 27.1 Five faculties and four joints

The texts draw one line between a person and the world: things, body, *mun*, *vritti*, *chitta*, *buddhi*, *atma*, coexistence (MVD, p. 322). Things are met from the outer end, and knowledge leads from the inner end. At each joint between neighbours either the outer one leads, which is delusion, or the inner one, which is awakening (MVD, p. 275). A joint is called *closed* when the inner one leads. The number of closed joints, counted from the outside, is the *level*, from 0 to 4.

The texts name four harmonies of neighbouring faculties: happiness of *mun* and *vritti*, peace of *vritti* and *chitta*, contentment of *chitta* and *buddhi*, and bliss of *buddhi* and *atma* (JV, p. 138; MSM, pp. 15–16). Four is just what five things in a line need. In a line everything fits together as soon as each member fits its neighbour. In a loop this fails, because each pair may agree while the whole does not close. The Hindi word for these harmonies is a musical one, *sangeetikaran* (MSM, p. 15), and music supplies the standard example. Twelve pure fifths, each perfectly in tune, [overshoot seven octaves](https://en.wikipedia.org/wiki/Pythagorean_comma) by about 1.4 per cent. A person's faculties form a line, while the relationships of a society form many loops. Agreement pair by pair is enough for the first and not for the second (§31.1).

### 27.2 How far in the lead sits

As long as a joint is open, the texts speak of a contradiction between the two faculties (MVD, p. 280). Four joints could be open or closed in 16 ways. If they close one after another from the outside inwards, only five of these remain, and the faculty at the inner end of the closed run leads everything outside it (B.56).

| Closed joints | Who leads in the end | In the texts | Bonds still there | What is held |
|---|---|---|---|---|
| None | *Mun*, after the senses | In the animal order "mun is regulated by the body" (MVD, p. 278). A human being in this state is attached to injustice (MVD, p. 160). | Hope, and in human beings thought, desire and ego too | Nothing yet |
| One | *Vritti* | Only sleep or dream (MVD, p. 279) | Thought, desire, ego | Nothing yet |
| Two | *Chitta* | Partially awakened | Desire, ego | Justice |
| Three | *Buddhi* | Half awakened | Ego | Justice and *dharma* |
| Four | *Atma* | Awakened | None | Justice, *dharma* and truth |

The table joins what the texts say in different places.

- **The grades.** One scale goes by what thought and behaviour agree with: justice, then justice and *dharma*, then these with truth realised (MVD, p. 160). The other goes by the faculty that drives the rest (MVD, pp. 278–279). The Hindi has the same three words for the grades of both.
- **The steps.** The first step of awakening is contemplation, which is the work of *chitta*, and because of it justice becomes accessible. The second step is enlightenment and resolve, which are the work of *buddhi* (AA, p. 19).
- **The bonds.** A bond is an open joint. In the bond of hope *mun* goes after what pleases the senses (AVD, p. 15). In that of thought *vritti* takes its own thoughts for the best, and in that of desire *chitta* takes its own pictures for contemplation (MVD, p. 139). Ego is *buddhi* turned away from *atma* (MVD, p. 205). Each time a faculty goes by itself, or by something outside, in place of the next one in. The texts also say what releases them. "Just thoughts lead to liberation from the hope-bondage and thought-bondage", and contemplation of *dharma* frees from the bond of desire (MVD, p. 139). Ego ends only with enlightenment of the self (MVD, p. 279).
- **The kinds of human being.** The humane human sees by justice first, the deific human by *dharma* and the divine human by truth (SB, p. 94). This is the same order. But the five kinds of human being cannot simply be laid over the five cases, because the deific and the divine are both called completely awakened (MVD, p. 88; compare AA, p. 23).

So justice goes with the first two joints, *dharma* with the third and truth with the fourth, by the grades and the steps as by the bonds. No waking grade answers to one closed joint, and this fits too, since justice releases the first two bonds together.

§26.3 followed the five strengths through three stages. In matter they bind, in delusion they bind again, and in awakening they lead without binding. The table shows the second stage passing into the third, one faculty at a time and from the outside inwards. The texts name no bond for *buddhi*, and what is left there is ego. Why each strength is paired with the force that it is remains as open as before.

The grade matters to others as well. Conduct can be counted on for as long as the one who leads does not change (B.7). "A deluded person remains generous for a while but becomes miser after some time" (MVD, p. 94). Only at the innermost end does the lead rest on what never changes.

### 27.3 Where justice, *dharma* and truth belong

Justice seems to belong to *vritti*, *dharma* to *chitta* and truth to *buddhi*, and yet not directly. What "not directly" means can be said exactly.

At first sight the passages disagree by one step. Just behaviour comes when *mun* follows *vritti* (MVD, p. 282), which is the first joint. But justice becomes clear in the light of contemplation, which is the work of *chitta* (PS, p. 88), and the grades give justice only to those in whom *chitta* leads. The disagreement goes away once *showing* and *being held* are told apart.

| | First shows where | Clear in the light of (PS, p. 88) | Is held once |
|---|---|---|---|
| Law | *Mun* leads the body, in work | Weighing (*vritti*) | *Mun* follows *vritti* |
| Justice | *Vritti* leads *mun*, in behaviour | Contemplation (*chitta*) | *Vritti* follows *chitta*, and its thoughts are just |
| *Dharma* | *Chitta* leads *vritti*, in thought | Enlightenment (*buddhi*) | *Chitta* follows *buddhi*, and contemplates *dharma* |
| Truth | *Buddhi* leads *chitta*, as a glimpse | Realisation (*atma*) | *Buddhi* follows *atma*, and its resolve is true |

(MVD, pp. 139, 282–284. In the first row only the light comes from the texts. The rest of that row continues the pattern of the others.)

Every row names one faculty twice, once leading and once following. *Vritti* is the faculty of justice in two ways. Justice shows where *vritti* leads outwards, and it is held only once *vritti* itself follows inwards. The same goes for *chitta* and *dharma*, and for *buddhi* and truth. The glossary has an entry for just this double movement, *jeevan vidya*. In it each faculty is given over to the next one in, and each inner faculty evaluates the one outside it (PS, p. 79). Someone in whom *vritti* leads *mun* can act justly today. Whether they will do so tomorrow depends on what leads *vritti*.

So the mapping at the head of this section is right, and in one sense it is even direct. The page on the bonds speaks of just *thoughts* and of *contemplation* of *dharma* (MVD, p. 139), and the page on the joints speaks of *resolve* in truth (MVD, p. 283). Thought is the work of *vritti*, contemplation that of *chitta*, and resolve that of *buddhi*. Justice, *dharma* and truth are thus qualities of the work of these three. "Not directly" has its reason as well. None of the three gives its work this quality by itself. It comes from the next one in.

Another passage gives the whole route. All three are weighed in *vritti*, seen in *chitta*, accepted in *buddhi* and realised in *atma*, and are then confirmed on the way out (AVD, p. 86). None of them is therefore quite secure until the innermost joint has closed, and in the end they are one realisation in three places: "justice is the manifestation of realisation in behaviour, dharma is the manifestation of realisation in thought, and coexistence is realisation in atma" (MVD, p. 156).

**The four joints in one table.**

| When this joint closes | This shows for the first time | This is held from then on | Felt as | Released |
|---|---|---|---|---|
| *Mun* follows *vritti* | Justice, in behaviour | Law, in work | Happiness | Nothing yet |
| *Vritti* follows *chitta* | *Dharma*, in thought | Justice | Peace | The bonds of hope and thought |
| *Chitta* follows *buddhi* | Truth, as a glimpse | *Dharma* | Contentment | The bond of desire |
| *Buddhi* follows *atma* | Nothing new | Truth | Bliss | Ego |

(MVD, pp. 139, 160, 278–279, 282–284; AA, p. 92; PS, p. 88.)

### 27.4 What others supply

The texts name a help for each joint. The influence "of orderliness is necessary for behaviour without crime. The influence of societal conduct is necessary for thoughts without injustice. The influence of study and sanskar is necessary for desires without attachment. And inward-regulation or concentration is necessary for buddhi without ignorance" (MVD, p. 284). The first three come from other people, and the last only from within. A society can therefore carry a person far, but not over the last step. §23.5 came to the same result: understanding can be made likely, and not certain.

The dependence runs the other way as well. The capacity for the holistic view rests on awakening, awakening on aspiration and conduct, these on education and study, these on orderliness, and orderliness "on the capacity for the holistic view and understanding" (KD, p. 15). A round of this kind keeps itself going and cannot start itself. In this it is like a lineage, in which every change that yields a member needs a member to begin with (B.23). Somebody has to come into it from outside. For this the texts name exploration (MVD, p. 280).

## 28. Rest, sight and knowledge

### 28.1 Why effort comes to rest

Discord between neighbouring faculties is felt as effort, and it gives the thirst for rest (MVD, p. 276, in the Hindi). The model gives this a simple form. Let each member of the line take up, one step later, the state of the one it follows. The strain in the line, meaning the number of neighbours that disagree, is then exactly the number of times that the leader has changed in the last few steps (B.7). As long as what leads keeps changing, no skill and no pleasure removes the strain. It is gone for good only if the leader stops changing.

The texts say this of the perspectives by which people judge. Those of pleasure, health and profit change, those of justice, *dharma* and truth do not, and "Frustration is mandatory and natural from the perspective that undergoes change" (MVD, p. 212). They also grade the results: "The resonance with the insentient nature is momentary and unstable, ideological resonance is long-lasting, and resonance with truth is ever-lasting" (MVD, p. 202). What never changes is existence itself, which "neither diminishes nor increases" (SB, p. 102). Effort therefore comes to rest in realisation and not before, with "restfulness becoming evident in all levels of jeevan" (MVD, p. 277).

### 28.2 Acting on a partial view

To see is to recognise form with the eyes and to understand property, essential nature and *dharma* (PS, p. 91). Most of seeing is therefore understanding, and it calls on every faculty.

| Side | Where it shows | Where it is grasped |
|---|---|---|
| Form | In a single unit at a single moment | *Mun*, through the senses |
| Property | Only between units, so it takes comparing | *Vritti* |
| Essential nature | In what the unit does for the whole | Weighed in *vritti*, seen in *chitta* |
| *Dharma* | Only across every change | Contemplated in *chitta*, accepted in *buddhi* |
| All four in every unit, as one coexistence | In the whole | *Atma* |

(MVD, p. 203, in the Hindi; MSM, pp. 243, 248; AA, p. 18.)

The place of property is inferred from its definition. Because the zones of §8.3 overlap (KD, p. 20), and because the subtle and the causal meet in *chitta* (MVD, p. 205), it is right to say that property and essential nature need *at least* *vritti*, and that *dharma* needs *chitta and above*.

People evaluate "only according to and from their level of awakening" (MVD, p. 203). To follow instructions it is enough to grasp the gross, to imitate one needs the subtle too, and to act independently one needs all three zones (KD, p. 21). Whatever has been decided "solely on the eyes" has in the end "generated countless problems" (KD, p. 133).

There is an exact test for when a partial view is good enough. A rule for treating every unit rightly can be made on it exactly when no two units that look alike on it call for different treatment (B.8). Two people of whom one returns what they use and the other does not are alike in form and in every property but one. Only the whole network shows which of the two keeps the rest going. Whoever sees form alone will treat them alike.

Each further side that comes into view leaves fewer pairs that look alike and are not. A partial view can also go wrong the other way round and treat like things as different, as when people are ranked by form although the *dharma* of all human beings is one (PS, p. 213).

The six perspectives by which people judge can be read against the same table (MVD, p. 66). Those of pleasure, health and profit stay with form and property. Only those of justice, *dharma* and truth reach essential nature and *dharma*.

### 28.3 What has to be known

Knowledge is threefold: of coexistence, of *jeevan*, and of humane conduct (MVD, p. 260; PS, p. 75). The third rests on the first two: "When these two are combined, humans, endowed with humaneness, are orderly within themselves and are also participants in the overall orderliness" (SB, p. 43; so also AVD, p. 210).

The model shows why neither of the two is enough alone. Take the example of §9.2 and let used goods pile up. Someone who knows only the whole knows that they have to be returned, and not whose part it is. Someone who knows only what they themselves can do does not know whether it is called for. The right act follows from the two together and from neither alone (Appendix C). What it is right to do depends on what the whole needs and on one's own place in it.

How knowing differs from being informed was the subject of §23.7. What makes conduct definite is knowledge in that sense, because information can be had while the lead goes on changing.

# Part VII. Society

**What the texts say.** In a relationship expectations are settled beforehand in the sense of completeness (MVD, p. 62). Ten people form a family, ten families send one each to the next council, and so on through ten tiers to the whole world (AA, pp. 27–28). A society in order has a mark at each size of living: resolution in oneself, prosperity in the family, fearlessness in undivided society and coexistence in the universal order (AA, p. 98).

**What this part shows.**

- **Two people can be just to each other in every situation exactly when each sees what both of them owe.** That both are content does not show it, since people can get used to whatever comes (§29.3).
- **Trust comes first as a grant and last as something known.** However long someone has acted rightly, the record alone gives no ground for counting on it for good. Once it is granted that conduct can be definite, the record does the rest (§29.4).
- **Talk can bring a tree of councils into agreement. Only something common to all closes every loop.** Tens within tens form such a tree, and one pass up and one pass down settle whatever can be settled at all. The relationships of a society also run in loops, and these need something that every person shares (§§30.3, 31.1).
- **Any mark that some people have and others lack makes camps.** One undivided society needs a mark that nobody lacks (§31.1).
- **The four marks follow in part from lasting alone.** If nobody is held by force, a society that lasts has a measure for its needs, something over, relations in which discontent has stopped, and use that is made good. That all this can be counted on for good needs, on two premises, human beings who have realised (§§31.4, 31.5).
- **Five things keep the goods of a society going,** and the goods alone do not bring trust (§31.3).
- **How many must understand depends on what for.** Balance with the rest of nature needs a part of the people, the councils a few in every ten, a tradition that keeps itself most of them, and justice in every relation nearly all (§32.3).
- **One question between the darshan and the sciences stays undecided:** whether lasting trust needs understanding, or whether watching and graduated penalties are enough (§32.4).

> **What formalizing helped with.** It showed how trust can come first and last (§29.4). It gave a reason for tens within tens, and for their limit (§§30.3, 31.1). It turned the four marks from a list into something that follows in part from lasting alone, and it named the two premises on which the rest depends (§§31.4, 31.5). And it answered "how many must understand?" with four numbers in place of one (§32.3).

## 29. Two people

### 29.1 The terms

| Term | In the texts | In the model |
|---|---|---|
| Relationship (*sambandh*) | A meeting in which expectations are settled beforehand in the sense of completeness (MVD, p. 62; PS, p. 207) | A right act of each towards the other, in every situation |
| Justice (*nyaya*) | The relationship is recognised, its values are fulfilled and evaluated, and both are satisfied (MVD, p. 311; PS, p. 103) | Both act rightly and both judge rightly |
| Fearlessness (*abhay*) | Trust in the present (PS, p. 21) | Each can count on the next act of the other |
| Family (*parivar*) | A limited number of people who recognise relationships, fulfil values and complement one another for resolution and prosperity (PS, p. 111; AA, p. 117) | The smallest unit in which every relation can be just at once |
| Council (*sabha*) | A family when it decides (JVD, p. 175; PS, p. 112) | Ten people who settle a matter together |
| Ten tiers | From the family to the world family council (AA, pp. 27–28) | Tens within tens, which form a tree |
| Undivided society (*akhand samaj*) | A human tradition free of the consciousness of separate communities (PS, p. 1) | One camp, in which every person counts as one's own |
| Universal order (*sarvabhaum vyavastha*) | An order accepted all over the earth, balanced and just (PS, p. 198) | Whatever concerns all is settled for all, and what is used is made again |
| Tradition (*parampara*) | Understanding shown in every generation (AA, p. 117) | Each generation brings the next to understanding |

### 29.2 What a relationship is

In an association "expectations are voluntary", and in a relationship they "are predetermined in the sense of completeness" (MVD, pp. 61–62; so also PS, p. 207). The model takes this as its premise: in every situation there is a right act of each towards the other. The situation includes what each is able to do. From an infant parents "simply hope for the infant's smile", and they expect more as the child grows (MVD, p. 246). Nor does it end with those one calls one's own. "Responsibility extends as far as a human being's contacts" (KD, p. 11).

The premise is a strong one, and no result here supports it. It says that what is owed is found and not made. It also takes for granted that what one owes to several people can all be done together. The [family study](../../Studies/Family-Relationships-And-Values/Family-Relationships-And-Values.md) names cases in which it cannot (§4.2.5 there).

### 29.3 When both are satisfied

Justice has four parts: the relationship is recognised, its values are fulfilled, they are evaluated, and both are satisfied (MVD, p. 311; PS, p. 103). In the [Axiology study](../../Studies/Axiology-Value-Theory/Axiology-Value-Theory.md) all four must hold together (Appendix A.2 there). In the model the first three come down to two things that each person does. They act, and they judge what the other does. Both depend on what they see.

**The condition.** Both can act rightly and judge rightly in every situation exactly when what each of them sees settles both right acts, their own and the other's (B.57). What comes is then always what was expected, and both are satisfied. To be just to a child one has to know what one owes to it, and also what it is able to give.

**Being content does not show it.** Let each person expect just what the other in fact does. Both are then content, whatever they do. In a small case with four situations there are 256 ways in which two people can act. In 225 of them neither acts rightly throughout, and both can still be content throughout. The texts have another word for this. Of the judgments of courts it is said that one "side consents to these judgments out of fear, while the other side consents out of temptation", and that mutual satisfaction was never reached there (JV, pp. 109–110). What the model finds here is consent. Satisfaction in the sense of the texts comes out of the other three parts and cannot stand in for them. When a thing "cannot be deemed just if both sides are not content" (JV, p. 98), this names a sign that is needed and not one that is enough. That is why evaluation is "necessary in all the relationships" (MVD, p. 237).

**When only one of the two understands.** "Humans evaluate only according to and from their level of awakening" (MVD, p. 203). Someone who understands can act rightly towards everybody at once and need not wait for anyone. But they may be judged wrongly, and then the relation is just on one side only. If a part of the people understand and people meet at random, relations that are just on both sides are as frequent as the square of that part. With half of the people it is 25 per cent of the relations, with 80 per cent of them 64, and with 94 per cent of them 88.

Where those who understand live together, every relation among them is just at once. A family is such a place, if all its members understand. This gives a reason for the order that the texts name: "Justice is first evidenced in a wise family, then in society, and finally across the whole Earth as universal orderliness" (JV, p. 53). Chance does not bring such families about. If half of the people understand and are spread at random, a family of ten has understanding in all its members once in a thousand times. Families have to come to it together.

### 29.4 Trust

The glossary has two words where English has one. *Abhay* is trust in the present, and *abhayata* is the assurance, given by that trust, of being able to live so in future too (PS, p. 21; compare SB, p. 227). In the model the first is to count on the other's next act, and the second to count on all the later ones. They lie further apart than it seems (B.58).

| Right acts so far | Chance that the next is right | Chance that all later ones are right | The same, if one chance in a hundred was granted beforehand |
|---|---|---|---|
| 10 | 0.917 | 0 | 0.100 |
| 100 | 0.990 | 0 | 0.505 |
| 1,000 | 0.999 | 0 | 0.910 |
| 10,000 | 0.9999 | 0 | 0.990 |

(Before the first act every chance of acting rightly is taken as equally likely. The other numbers depend on this, and the zeros do not.)

The zeros are the point. However long someone has acted rightly, the record by itself gives no ground for counting on it for good. A person who fails once in 10,000 times would most likely have left the same thousand right acts behind. It has first to be granted that conduct can be definite at all. Once that is granted, however cautiously, the record does the rest.

This joins two statements that seem to pull apart. Trust comes first. It is "at the core of recognising relationships" (MVD, p. 247), and generating it is "the first step towards awakening" (MVD, p. 292). And trust comes last. "After understanding, the conduct of human beings becomes definite" (JVD, p. 146), and conduct that is definite and stable "gives rise to trust" (JVD, p. 147). In the model it comes first as a grant and last as something known.

Trust is thus three things. It can be a *grant*, made before there is any record. It can rest on a *record*, and then the next right act becomes more and more likely. And it can be *knowledge* that someone's conduct is definite.

Who makes the grant? Every infant does. In infancy a child does nothing but trust, and where the tradition is awakened it keeps that trust (MSM, p. 47). Adults can find the ground for it in themselves. Those whose own conduct has become definite know that conduct can be so. This may be why trust in oneself stands at the head of the list (AA, p. 110), and why the wise, "being assured within themselves, are capable of acting in a trustworthy manner" (JVD, p. 147).

One wrong act takes the grant back, unless it was a mishap. To tell the one from the other takes the same view that judging rightly does (§29.3). Trust for good thus needs two things: conduct that is in fact definite, and the admission that it can be. §31.5 argues that only realised human beings have the first. The second is asked of everybody else.

### 29.5 What takes the place of trust

**Goods.** "Due to distrust, it becomes a compulsion to have one's rights material-centred" (JVD, p. 178). "The extent to which sentiments (values) are disregarded in a relationship, the material aspect gains prominence to that very extent" (MVD, p. 237). The model gives a reason. When the inner faculties no longer take part, essential nature and *dharma* drop out of view, and form and property are left (§28.2). What one then sees of the other is goods and deeds. These can be written down, and on the books a gift and a theft look alike (§20.3).

**Watching.** Conduct that is right only when it is seen has to be seen by someone. If all watch all, a ten needs 90 watchings and a village of a thousand needs 999,000. With one watcher for every ten people, one for every ten watchers, and so on up, a ninth as many watchers as people are needed. And whoever goes from watcher to watcher comes in the end to somebody whom nobody watches, or back to where they have been (B.59). Watching can hold conduct all the same. The theory of repeated games shows that patient people who go on meeting can hold one another to [almost any arrangement](https://en.wikipedia.org/wiki/Folk_theorem_%28game_theory%29). "Almost any" is the weak point, because nothing in the watching tells the right arrangement from the others.

**Living side by side.** A relation can go on without trust. The members of a deluded family know one another's flaws and "surely continue to live under the same roof" (JVD, p. 177). To last is not yet to trust. §31.4 takes this up.

## 30. The family and the tens

### 30.1 The family

A family is made of "a limited number of autonomous humans who recognise mutual relationships, fulfil values, evaluate, attain mutual satisfaction" and produce according to their need (AA, p. 117; so also PS, p. 111). It is the least pole of human society and order, and the whole order is the greatest (MSM, p. 70). The results so far give three reasons why living in order starts here.

- Every relation in it can be just at once, if all its members understand (§29.3).
- Its members see one another from all sides, as outsiders hardly can (JVD, p. 176). Judging rightly needs such a view.
- Work is not measured in it (AA, p. 119), so those who cannot work are provided for without any account (§20.2).

What is missing here is hard to make good later: "Any deficiency that remains in the family cannot be fulfilled elsewhere" (JVD, p. 176). But a family is not enough for itself. Evaluation and exchange need at least a village (AA, p. 66), and a tradition that is to last needs other families too (§32.1). Nor is a family a larger person. It has no *jeevan* of its own, and its order lies only in what its members see and do ([How Undivided Society Is Established](../../Studies/How-Undivided-Society-Is-Established/How-Undivided-Society-Is-Established.md), §2.1).

### 30.2 Ten tiers of ten

Ten people form a family, and the family elects one of the ten to the council of its family cluster. That council of ten elects one to the village council, and so on through ten tiers: family, family cluster, village, village cluster, village district, province, province cluster, region, continent and world (AA, pp. 27–28). At every tier each person "will evaluate only 10 persons" (AA, p. 126). Council and family are one group under two names. It is a council when it decides and a family when it acts (JVD, p. 175).

Full tiers would hold ten thousand million people in 1,111,111,111 councils. The [8.3 thousand million](https://en.wikipedia.org/wiki/World_population) of today would fill eight of the ten places at the top and part of a ninth. One text leaves the number of continents open (AA, p. 28). Another sees the shortfall and fills up the world council from lower ones (JVD, p. 224). If ten *understanding* people are meant in each family (AA, p. 117), with children besides, there are fewer families and the gap is wider. One person in ten takes part beyond the family. This is the "10 percent people in every village" of the texts (JVD, p. 139).

### 30.3 Why tens within tens can agree

Take a matter that concerns everybody, such as a common measure of value or the use of a river. Each ten can live with some settlements and not with others. A settlement for all has to be one that every ten can live with. Can it be found without bringing all people together in one place?

It can, because the councils form a tree. Two councils are joined by the one person who sits in both, and there is only one way from any council to any other. Let each ten tell its delegate what it can live with, taking into account what the tens below it can live with. This goes up tier by tier. At the top a choice is made among what is left. It comes down tier by tier, and each ten fills in its own part. One pass up and one pass down find a settlement for all whenever there is one (B.60). Each council meets twice, however many people there are.

There is also a condition under which a settlement always exists: each ten can settle its own affairs whatever its delegate has agreed to above. Agreement of ten people at a time then becomes agreement of all. The texts ask for this unanimity and for both directions. A decision is meaningful in the form of unanimity, and such unanimity "takes place only within the family" (JVD, p. 175), which is what every council is to be. Inspiration is to pass "from village family council to world family council, and from world family council to village family council" (JVD, p. 239).

In a ring this fails. Let three people sit in pairs on three committees. The first two committees need their two members to decide alike, and the third needs its two to decide differently. Each committee can settle its affairs whatever any one of its members has decided, and all three together cannot.

That marks the limit of the tens. The councils form a tree, and the relationships of the people do not. In a village "every family, with all the families of the village", is to recognise the others through some relationship (AA, p. 27), and kinship, friendship, work and trade cross the tens in every direction. Each crossing closes a loop. What the councils have agreed does not settle these loops. §31.1 says what does.

### 30.4 Settling things where they arise

Suppose that every council settles a fixed part of what reaches it and passes on the rest. Ten councils pass on to one. The load is then the same at every tier exactly when nine matters in ten are settled where they arise (B.61). If only eight in ten are, the world council has 512 times the load of a family. If half of them are, it has nearly two million times that load. If 19 in 20 are, hardly anything reaches it.

The texts count on the last case. Correction is to "begin from the family itself" (JVD, p. 184), a higher council takes up whatever "remains unresolved" in the tiers below it (JVD, p. 191), and security at the higher levels is expected to become unnecessary (AA, p. 29). They also say who can live so: "only a community of awakened humans is capable of living as family humans and world family humans" (AA, p. 119). In the model this sentence turns into something that can be counted, the part of their affairs that people settle among themselves. Where that part is small, no structure of tens makes up for it.

### 30.5 What the tens cannot do

**They cannot check a report.** In a tree there is no second way round, so a wrong report never shows as a contradiction (§19.3). A matter that crosses the whole passes through 18 delegates. If each of them hands it on truly nine times in ten, it arrives unharmed 15 times in a hundred. At 99 times in a hundred for each, it arrives 83 times in a hundred. The texts provide other ways round. All parts are to be in touch by telecommunications (JVD, p. 238), and the committees of every level with one another (AA, p. 67).

**They cannot make what is not there.** One in ten is chosen, nine times in a row, and this magnifies whatever the tens choose by (B.62).

- If ten people can see who among them lives with resolution, and choose that person, one such person in twenty is enough. After the first choice four in ten of those chosen are such people, and after the third nearly all are.
- If they cannot see it, the majority decides. Suppose that a ten follows promises unless most of its members live with resolution themselves. If 60 per cent of the people do, the councils fill up with such people. If 20 per cent do, the councils are emptied of them.
- If nobody does, no way of choosing brings such a person forth.

The texts ask for the first of these. The one chosen is "a person who lives in the family with resolution and with prosperity" (AA, p. 125), and the choice is made by the ten who live or work with them. It all turns on whether this can be seen.

**Nothing singles out ten.** Groups of five, ten or twenty need 15, 10 or 8 tiers for all people. What the results need is a group small enough for its members to know one another, to judge one another and to agree.

**Nothing at the top oversees the whole.** The world council is ten people who each live in a family.

## 31. One society

### 31.1 Camps and loops

**Marks.** Suppose that people count as their own whoever shares some mark with them, be it a belief, a language, a trade or a country. They then fall into as many camps as there are different marks, and there is one camp only if all have the same (B.63). The texts set the one against the many in just this way: 'human species is one, occupations are many', 'Earth is one, nation-states are many' (JVD, p. 144). A person's "true identity" is that of a human being, "alone and nothing else" (JVD, p. 149). Even understanding will not do as a mark. If those who understand counted only one another as their own, there would be two camps. They have to count those who do not yet understand as theirs from the start. The word for a friend allows for it: "One who has an absence of animosity is a friend" (MVD, p. 253).

**Friends and foes.** Suppose that friends of friends are friends. People then fall into camps, with friends inside and foes between them. Suppose also that foes of foes are friends. Then there are at most two camps. There is one only if nobody is a foe. A common enemy can thus join many camps into two and never into one, and "conflict is neither the sutra of society, nor its explanation" (JVD, p. 150). Nor can one camp become the whole by taking in all the others (MSM, p. 127). As long as the mark stays, the camps stay.

**Loops.** Let every two people who deal with each other have a way of translating between how the one sees things and how the other does. Now pass something from person to person round a loop and translate at every step. Does it come back as it was? In a tree there is no loop, and any translations will do. In a society there are loops everywhere. A thousand people who all deal with one another make 498,501 independent ones. All of them close exactly when every translation comes from one common thing, which each person sees in their own way (B.64).

The theorem covers three cases at once.

| What passes from one to the next | All loops close exactly when | What this does not show |
|---|---|---|
| A rate of exchange | All rates come from one measure of value (B.4) | That the measure is right. Any price list passes (§17.4). |
| Friend or foe | There are at most two camps | That there is only one. Two hostile camps pass as well. |
| A way of seeing | All see one common thing, each in their own way | That they see it as it is. An error that all share passes as well. |

**Talk can bring a tree into agreement. Only something common to all closes every loop.** Pair by pair the loops can hardly be closed. There are too many of them, and what mends one can break another. They close all at once if there is something that all have in common. This is the reason why universal orderliness is a goal of its own beside justice in each relationship. What is common has to be the same for everyone and has to stay the same. And since passing the test does not show that it is right, it has to be what really is. In the texts this is existence as coexistence, and the one *dharma* of all human beings (JVD, p. 144; PS, p. 213).

### 31.2 Five systems

Every council from the village up forms five committees (AA, pp. 28, 67), and their tasks are the five dimensions of living in order (JV, p. 110). The model reads them as answers to five ways in which a society runs down of itself.

| What runs down | What makes it good | What this needs from the others |
|---|---|---|
| Children begin without understanding | Education-*sanskar* | People who understand, and goods |
| Bodies tire and fall ill | Health-restraint | Goods |
| Goods are used up | Production-work | People who are rested, and fertile soil |
| Goods lie where they are not needed | Exchange-reserve | Goods that have been made, and relations in good repair |
| Relations go wrong | Justice-security | People who understand |

That there are these five comes from the texts. That each makes good one kind of loss is the model's reading. Read down the last column, the needs close into rounds. The texts say so of three of them, production, exchange and justice-security, which "are cyclical by a method complementary to one another", and they call the other two their source (AA, p. 27). Giving back to the soil is not a sixth system. It is asked of those who produce (JVD, p. 187).

### 31.3 What keeps the goods going

Five things keep the goods of a society going without end. Need has a measure, work covers it with something over, there is a store for bad years, what is used is made again, and exchange is even, so that no family is drained. The first four follow from limited work, finite matter and the coming of bad years (B.9; §18.7). The fifth keeps gains on one side from adding up until the other is ruined. In a simulation of four families, one season in ten fails, and margin and store are taken as one condition. Of the 16 ways in which the four conditions could be given or missing, only the one with all four was still going after 20,000 seasons (Appendix C).

The goods alone do not bring trust. One family can take from the others for ever, provided that it uses up what it gains. Ancient Egypt was [highly stratified](https://en.wikipedia.org/wiki/Ancient_Egypt) and lasted, with breaks, for [more than 3,000 years](https://courses.lumenlearning.com/atd-herkimer-arthistory1/chapter/ancient-egypt/). A society can last by its accounts and still not be just.

### 31.4 Lasting without force, and the four marks

The texts give each size of human living a mark of its own: "resolution in oneself, prosperity in the family, fearlessness in undivided society and coexistence in universal orderliness" (AA, p. 98). Fearlessness is trust in the present (§29.4). One passage says where each comes from. Prosperity comes from work in keeping with law, trust from behaviour in keeping with justice, resolution from an order in keeping with human *dharma*, and coexistence from the understanding of truth (MSM, p. 95). Each mark, together with the ones before it, is felt as one of the four harmonies (KD, p. 112), so that the line inside a person and the line of wider living are joined rung by rung.

![Two upright lines joined by four rungs: the faculties on the left, the sizes of human living on the right](ladder.svg)

*The line inside a person and the line of wider living. Each rung joins a feeling to the mark that comes with it, together with the marks below (KD, p. 112). Both lines begin in conduct and end in coexistence.*

How many of the four marks would a society show that did no more than last? Take one that goes on without end, on limited matter and limited work, through good years and bad, and in which nobody is held by force. Four things follow.

- **What is used is made again,** because the stock is finite (B.9).
- **Work covers need with something over, and there is a store.** Without a margin every store runs out in some run of bad years (B.40).
- **Need has a measure,** because work can bring in only so much (B.9).
- **In the relations that last, discontent has stopped.** If every discontent carries some chance that one side leaves, a relation in which it keeps coming back is left sooner or later (B.65).

The first three hold for any society that lasts, just or not. The fourth needs the freedom to leave. Where people cannot leave, nothing at all follows about their contentment, as the example of Egypt shows (§31.3). With that freedom even trust follows in part, which the accounts alone could not show. The texts agree on both sides: "Relationships without values lack continuity" (JV, p. 108), and in what is built on fear and temptation "the process of its disintegration begins immediately" (JV, p. 111).

What does not follow is that any of this can be counted on. A relation may have been free of discontent for a long time while nothing keeps it so (§29.4). A relation can also last with failures in it, if each is put right before anybody leaves. What is counted on is then that it will be put right, and this again is conduct that has to be definite. On the two premises of §31.5 only realised human beings have it.

| Mark | Lasting without force gives | Understanding adds | What else it takes |
|---|---|---|---|
| Resolution, in oneself | A measure for need | The measure is known, and the lead no longer changes | Study, or exploration |
| Prosperity, in the family | Something over, and a store | It is known to be something over, because the need is known | A day's work that makes enough (§33.1) |
| Trust, in society | Discontent has stopped in what lasts | It can be counted on for good | That people know one another, and grant that conduct can be definite (§29.4) |
| Coexistence, in the universal order | What is used is made again | It is made again by choice, and by enough people (§32.2) | That the least need of all people lies within what forms again |

The proposition that these four are the marks of societies that last is thus in part a result. That realisation is essential for them rests, as before, on two premises. And realisation is not enough alone, as the last column shows. Where everything that the table names is given, nothing in the model stands in the way of all four marks.

### 31.5 Why realisation is essential

Trust asks for conduct that others can count on for good (§29.4). By §28.1, conduct is steady for good only when what leads a person no longer changes. An unchanging belief would give steady conduct too. But a belief that differs from reality is itself delusion (PS, p. 138), and sooner or later events go against it. What leads must therefore be right as well as steady. The texts hold that realisation in coexistence is both, because what is realised never changes, and that no other lead is lasting (MVD, pp. 202, 212). Given these two premises, the conclusion follows: a society whose trust is to last needs realised human beings. The texts draw it themselves. The human goal "is evidenced only by the realisation-based method" (KD, p. 72; so also AVD, p. 171). The model supplies the steps between premises and conclusion. It does not prove the premises.

There is a rival answer. A [review of 91 studies](http://www.ecologyandsociety.org/vol15/iss4/art38/) of shared pastures, forests and fisheries finds monitoring and graduated penalties among the rules by which communities keep them going. On that view trust lasts because conduct is watched. The darshan's reply would be that penalties and rewards work on fear and temptation, which "are both indicative of delusion alone" (AA, p. 85). The two answers could be told apart by what happens to conduct once nobody is watching (§32.4).

## 32. From one generation to the next, and how many

### 32.1 From one generation to the next

"The magnificence of human tradition lies in the continuity of awakening" (MVD, p. 94). A body comes by lineage. A level of understanding is held by each *jeevan* and cannot be handed over (§23.4), so every generation has to come to it anew.

Suppose that each person who understands brings a certain number of the next generation to it, some more and some fewer, as chance has it. The numbers below are the model's own, and the texts give none.

- **A family alone loses it.** Sooner or later comes a generation in which nobody takes it up, and then there is nobody left to learn from (B.66). With four young people in every generation this takes some 9, 18 or 82 generations, if each who understands brings 1.2, 1.5 or 2 others to it on average.
- **A little teaching across families keeps it.** In a large society 15, 3 or 0.3 per cent of the teaching is enough. A hundred families that gave a tenth of their teaching to one another kept the tradition for a hundred generations every time. When each family kept to itself, all hundred had lost it in six cases out of seven.
- **A first beginning can fail.** Even if each brings two others, a tradition begun by one person is lost one time in five, and one begun by three less than once in a hundred. The texts say that it takes "at least one individual", and that it is "even more promising if such dedication is found in more than one person" (SB, p. 122).
- **Beginnings need company.** Some ways of living are taken up only when one sees them in more than one person. If two examples are needed, a thin start dies out, and those who understand do better gathered than spread. In a trial five hundred of them in five groups of a hundred held it. The same number spread over a hundred such groups all but lost it.

"Tradition is from at least the family" (AA, p. 98). In the model that is true of where a tradition can show. For it to last, a family needs other families. The texts ask for at least a village on another ground, evaluation and exchange (AA, p. 66), and the model adds this one.

Every child is counted here as a beginner. The texts let a *jeevan* bring along what it has accepted before (§24.2). If it does, a tradition is easier to keep than these numbers say.

Children come into a tradition by trusting, following and imitating (MSM, p. 83), so the conduct of the adults around them matters from the start. Every child is said to ask for justice from birth (MVD, p. 172; MSM, p. 95). An experiment in which [15-month-old infants](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0023223) looked longer at an unequal sharing of food than at an equal one points the same way, although it shows an expectation and not a demand.

### 32.2 Nature's share

Suppose that some people take without returning, and that others return more than they use. Nothing runs down if enough people are of the second kind. The part needed is the loss caused by one of the first, divided by that loss together with the surplus returned by one of the second (B.67).

The texts give an example with numbers. Every farmer is to store rainwater "to the extent of three to four times of their usage" (JVD, p. 187). If none of it were lost on the way, it would be enough for a quarter to a third of the farmers to do so. Some of it evaporates, as the passage says, so more are needed.

Two limits belong to this. Nobody can return more than forms again, so the least need of all people must lie within that. And the more the others take, the closer the part comes to everybody. Against need without measure nothing short of all is enough. A measure for need in everyone therefore counts for more than giving back by a few.

This sharpens the proposition that nature needs awakened societies once people have come (§34.3). The balance needs enough people who give back, and it needs the rest to have a limit. The texts go further: "without the human being being complementary with the human being, being complementary with the rest of nature does not come about at all" (KD, p. 93). The model finds one reason for this. What some restore, others can use up.

### 32.3 Four answers to "how many"

| For what | How many must understand | Where shown |
|---|---|---|
| Balance with the rest of nature | A part, which grows towards all as the others take more | §32.2 |
| Councils that work | A few in every ten for all the tiers, and one in twenty for the upper ones, if the ten can see who lives with resolution | §30.5 |
| A tradition that keeps itself | Enough that each brings more than one other. The part who understand then settles near 58, 80 or 94 per cent, if each brings 1.5, 2 or 3. | §32.1; Appendix C |
| Justice in every relation | All or nearly all, since such relations grow with the square of their part | §29.3 |

The texts speak of "all humans, or most humans" (AVD, p. 232). That fits the last two rows. They also expect undivided society to appear as "the number of people living by this method grows" (KD, p. 112). That fits all four, since each comes within reach at its own number. The rows are ordered by number. The order in the texts is another one, in which coexistence comes last, because there it means more than a balance of materials.

### 32.4 What the sciences of society say

| In the texts and the model | In the sciences | Relation |
|---|---|---|
| A record alone gives no ground for counting on someone for good (§29.4) | Statistics met the same difficulty in Laplace's rule. The cure, found in 1932, was to [give the general statement a chance beforehand](https://arxiv.org/abs/2307.09489). | Same theorem |
| Betrayal is to act otherwise than was expected (PS, p. 175) | Philosophers tell trust from mere reliance, because only [trust can be betrayed](https://plato.stanford.edu/entries/trust/) | Agrees |
| Camps, and no union through a common enemy (§31.1) | [Balance theory](https://en.wikipedia.org/wiki/Balance_theory) in social psychology, with theorems by Harary and Davis | Same theorems |
| All loops close when all see one common thing (§31.1) | [Gain graphs](https://en.wikipedia.org/wiki/Gain_graph), networks whose links are labelled by members of a group | Same theorem |
| Tens within tens settle a matter in one pass up and one down (§30.3) | Constraints that form a tree [can be met without going back on a choice](https://kti.mff.cuni.cz/~bartak/constraints/nosearch.html) | Same theorem |
| Matters are settled where they arise (JVD, p. 184; AA, p. 29) | [Subsidiarity](https://en.wikipedia.org/wiki/Subsidiarity) in law, and the nested bodies among [Ostrom's principles](https://en.wikipedia.org/wiki/Elinor_Ostrom) | Same form |
| Tens magnify what they choose by (§30.5) | [Condorcet's jury theorem](https://en.wikipedia.org/wiki/Condorcet%27s_jury_theorem). A group judges better than its members if each is right more often than not, and worse if not. | Same theorem, both ways |
| Ten people who know and judge one another (AA, pp. 28, 126) | [Dunbar's number](https://en.wikipedia.org/wiki/Dunbar%27s_number), about 150, for the relationships that one person can keep up. The estimates range widely. | No conflict. Ten lies far below it, and a village of a thousand above. |
| A tradition kept to itself dies out, and some beginnings need company (§32.1) | [Branching processes](https://en.wikipedia.org/wiki/Galton%E2%80%93Watson_process), and [complex contagion](https://en.wikipedia.org/wiki/Complex_contagion) for behaviour that has to be seen in several people | Same form |
| Grades of awakening (§27.2) | [Kohlberg's stages](https://en.wikipedia.org/wiki/Lawrence_Kohlberg%27s_stages_of_moral_development) of moral judgement run from avoiding punishment to acting because it is right | Alike in direction. He grades by the reasons given, the texts by the faculty that leads. |
| Five systems that make good five losses (§31.2) | [Malinowski](https://en.wikipedia.org/wiki/Bronis%C5%82aw_Malinowski) explained institutions by the needs they serve | Same form, with the same gap. That something is needed does not explain how it comes about. |
| Fear and temptation, on which penalties and rewards work, are "both indicative of delusion alone" (AA, p. 85) | When day-care centres [fined parents](https://rady.ucsd.edu/_files/faculty-research/uri-gneezy/fine.pdf) for coming late, more came late, and this did not stop when the fine was dropped | Agrees on one point. A penalty can turn what is owed into something that is bought. |
| The same | A [review of 91 studies](http://www.ecologyandsociety.org/vol15/iss4/art38/) finds monitoring and graduated penalties among the rules by which communities keep shared pastures and forests going | Undecided (see below) |
| Trust for good needs realised human beings (§31.4) | In Norway and Sweden more than 60 per cent say that [most people can be trusted](https://ourworldindata.org/trust), and in Colombia, Brazil and Peru fewer than 10 per cent | Open. There can be wide trust without any claim to realisation. Whether it would outlast a change of fortunes, the figures do not say. |
| "All wars throughout history have been fought solely for material gains" (MVD, p. 237) | Of 1,763 wars in one encyclopedia, 121 are [classed as religious](https://en.wikipedia.org/wiki/Religious_war) | Conflict, as it stands. In the model too any mark makes camps, and not goods alone. |

**The undecided question.** On one view trust lasts because conduct is watched and breaches are penalised. On the other it lasts because conduct has become definite. The two are closer than they look, since the texts keep watch too. All the families of a village are to be evaluated once or twice a year (JVD, p. 184), and mistakes and crimes are to be remedied "by a reformative process" (AA, p. 127). They differ in what the watching is for. On the first view it deters. On the second it lets people judge rightly and put things right. What would tell them apart is conduct when nobody watches, and what becomes of a community once the watching stops.

### 32.5 What is left out here, and what could be tested

Parts VI and VII say nothing about what is studied and how people come to see. They do not take the nine established and nine expressed values one by one. They leave out law, state and constitution, the way from today's societies to one of tens, and people who mean harm. Their networks are small and made for the purpose. The calculations show that statements fit together or do not, and they do not show that people behave so.

Four things could be looked at in real groups.

- **Conduct when nobody watches.** This bears on the undecided question of §32.4.
- **The part of their affairs that people settle where they arise.** Below nine in ten, the load on higher bodies should grow from tier to tier (§30.4).
- **How well tens choose.** Those who live and work with a person should tell better than chance who lives with resolution. If they cannot, the design of the tiers loses its ground (§30.5).
- **Trust that lasts through changes of leaders, fortunes and beliefs,** although the members are not realised in the sense of the texts. One such society would refute the conclusion of §31.5.

# Part VIII. The whole

**What the texts say.** "Each unit is orderliness with its ness and participates in overall orderliness" (SB, p. 13). This earth came to its seasonal balance of itself, before animals and human beings (AA, p. 55; SB, p. 16). Once human beings are there, it is with their awakening alone that the balance of the earth is kept (AA, p. 85; MSM, p. 238). In all this "there simply is no small or big" (KD, p. 104).

**What this part shows.**

- **Joined into one list, the parts of the model balance.** Nature's round goes on without people. With people it closes only through what people choose to do, and only if a day's work makes more than two days' upkeep (§§33.1, 33.3).
- **The count alone protects nobody.** Without care for health the list still balances, by using people up and replacing them. That no one is only a means has to be laid down beside the balance (§33.3).
- **One test of order can be put at every level,** to a person, a family, a council, a people and the earth (§34.1).
- **Supply runs up, and the lead runs out from within.** Soil feeds plants, bodies and work. What is realised within leads through the faculties to acts. The two meet in the person (§34.2).
- **Does nature need awakened societies?** To form stable structures, no. To stay stable once people have come, yes. To be complete, yes. The strong form of the statement follows from two premises (§34.3).

> **What formalizing helped with.** "Orderliness in oneself and participation in the overall orderliness" became one test that can be put to a person, a village or the earth (§34.1). The yield that a people needs in order to keep both itself and its soil came out as a number (§33.3). And the proposal that nature needs awakened societies was split into three questions with different answers, and its strong form was traced to two premises (§34.3).

## 33. The parts joined

### 33.1 One list

Each part kept a list of changes of its own. Here is a small list that joins them, with one change of every sort.

| No. | Change | What happens |
|---|---|---|
| 1 | Growth | Fertile soil becomes plant |
| 2, 3 | Withering and rotting | Plants become used matter, and used matter becomes fertile soil |
| 4 | Living | Animals live on plants |
| 5 | Breeding | Plants and a free *jeevan* become a young animal |
| 6 | Dying | The animal's body goes back to matter, and its *jeevan* is free |
| 7 | Production | Rested people make goods from plants, and are tired |
| 8 | Exchange | Goods in store reach those who need them, through relations in good repair |
| 9 | Health | A tired person uses a good and is rested |
| 10 | Giving back | Rested people return used goods to the soil, and are tired |
| 11 | Justice | Someone who understands puts a relation right |
| 12 | Birth | A free *jeevan* has a new body, and a child is there |
| 13 | Education | Someone who understands brings a child to understanding |
| 14 | Tiring | People tire of themselves |
| 15 | Children's needs | Children use goods |
| 16 | Death | A person's body goes back to matter, and the *jeevan* is free |
| 17 | Falling out | A relation goes wrong |

Changes 1 to 6 are nature's, and people open 7 to 13. The last four happen of themselves. Completion stands outside the list. It never returns, so it belongs to no round (§9.5). Adults who do not understand are left out here, and §32.2 deals with them.

### 33.2 What the parts give one another

The seventeen changes fall to the earlier parts as follows. Matter and life (Part III) has growth, withering and rotting. Exchange and value (Part IV) has making, exchange, giving back, and health, which is the use of goods by those who are tired. *Jeevan* (Part V) has the living, breeding and dying of animals, and birth and death. Society (Part VII) has justice, education, tiring, children's needs and falling out.

Each part gives what another takes. The table shows one way in which the whole goes round, if a day's work makes four days' upkeep.

| What passes between the parts | Matter and life | Exchange | *Jeevan* | Society | Together |
|---|---|---|---|---|---|
| Fertile soil | −4 | +4 | | | 0 |
| Plants | +9 | −6 | −3 | | 0 |
| Used matter that nature takes up | −5 | | +5 | | 0 |
| Goods at hand | | +3½ | −1 | −2½ | 0 |
| Used goods where people live | | −1½ | | +1½ | 0 |
| Children | | | +1 | −1 | 0 |
| Tired people | | | −1 | +1 | 0 |

### 33.3 When the whole goes round

**Nature's six go round without people,** with animals or without them. Of the four parts, only matter and life goes round by itself. Once there are people, the whole goes round only through changes that people open.

**The whole balances exactly when a day's work makes more than two days' upkeep** (B.68). Upkeep is what it takes to rest one person after a day's work. Every good that is used has to be made, and after use it has to be given back. Each of the two takes work, and work takes upkeep. The list counts them as equally laborious, and that is where the number two comes from. In exchange there was something over if the goods that renew a day's work hold less than a day's labour (B.38). This is the same condition with the labour of giving back included. Between one and two days' upkeep a people can keep itself going and cannot keep its soil as well. By its own accounts it does well until the soil gives out.

**Six of the seven cannot be missed.** Left out one at a time, production, exchange, giving back, justice, birth and education each break the balance. Health does not. Without it the list still balances, because everyone who tires dies and is replaced. A count keeps kinds and not persons, and it cannot tell a society that restores its people from one that uses them up. That no one is only a means turns out to be a condition of its own, which no balance yields. In the texts it rests on what each unit is: "In this there simply is no small or big" (KD, p. 104).

**Births take up what deaths set free.** If every birth needed a newly completed atom, each would take matter out of the round for good (§21.3).

## 34. One whole, at every level

### 34.1 Order at every level

What results looks like one living whole, with units in order inside larger units in order. The texts have a word for this. A thing is *angabhut*, a limb, of the larger thing it belongs to, and the word is used at every size: of the work of particles in an atom (SB, p. 58), of things on the earth (KD, pp. 103–104), of a person in a family and a family in undivided society (MVD, p. 194), and of the earth in its solar system (SB, p. 105). The published English usually gives "integral part" (MVD, p. 195; SB, p. 106). The earth itself "is one composition" (KD, p. 128) and "is undivided in itself" (SB, p. 242).

The model can say exactly what this means. Let a whole consist of units, each with some kinds that are its own and some that it shares with others. The whole is in order exactly when two things hold. Every unit is in order in itself, given its supply, and what the units take from the shared kinds is covered by what they give (B.11). These are the two halves of the statement in §8.2, orderliness in itself and participation in the overall orderliness. Neither half is enough alone. The second asks nothing about the inside of a unit except what it can give and take. The same test can therefore be applied one level up, and again above that, in whatever order the units are joined (B.12). In this sense the whole works at every level, and nothing has to oversee all of it at once. Biology has a near relative of the idea in [autopoiesis](https://en.wikipedia.org/wiki/Autopoiesis), by which a living cell is a system that makes and maintains its own parts.

The table puts the test at every level that this book has treated.

| Unit | In order in itself when | Takes part in the larger when |
|---|---|---|
| A person | Each faculty follows the one within (§27.2) | They act rightly towards others and judge them rightly (§29.3) |
| A family | All its relations are just, and its work covers its need with something over | It gives by exchange and by help what others lack, and sends one of its ten |
| A council at any tier | It can settle its affairs whatever its delegate has agreed to (§30.3) | It settles most of what reaches it and passes on the rest (§30.4) |
| Human society | All count as one's own, and each generation comes to understand (§§31.1, 32.1) | It gives back what it uses (§32.2) |
| The earth with its four orders | The joined list balances (§33.1) | It works in its solar system (SB, p. 106), which lies beyond this model |

One passage of the texts goes through the same levels. "The individual's complementarity being linked into the family, and the family's complementarity being linked for the individual, is cyclicality" (AA, p. 15). It then says the same of family and village, and of the four orders with one another.

### 34.2 Supply and lead

![Above, the lead runs from existence through atma, buddhi, chitta, vritti and mun to the body, with justice, dharma and truth marked where each first shows and where each is held. In the middle, a person stands inside a family of ten, ten families, a village and all people, and opens production, exchange, health, giving back, justice, birth and education. Below, supply runs from fertile soil to plants, animals and goods and up to the people, and used goods go back to the soil.](person-and-society.svg)

*The whole in one picture. The lead (gold) runs from what never changes into acts, and supply (blue) runs up from the soil. They meet in the person. The numbers are those of the list in §33.1.*

Two things run through the whole. **Supply runs up:** soil feeds plants, plants feed bodies, and bodies do work and make goods. **The lead runs out from within:** existence is realised in *atma*, *atma* leads *buddhi*, and so on through *mun* to the body and its acts. The two meet in the person. Whatever people open is opened there, since a council opens nothing except through its members. The texts name the two ends between which the order hangs, "the purpose of all humans and the purpose of every jeevan". Because these are the same, "the warp and weft of the whole of orderliness" becomes clear between them (AA, p. 111).

In this sense the whole works from top to bottom and at every level. The lead is no push. It settles which of the open changes are taken (§23.1). Nor does anyone have to oversee it. If the lead in each person rests on the same thing, what they open fits together without being arranged from outside. That is the result on loops once more (§31.1).

### 34.3 Does nature itself need awakened societies?

It can be proposed that nature itself needs awakened societies in order to form stable structures. The proposal has three senses, and the texts do not answer them alike.

- **To form stable structures: no.** "This earth, of itself, attained the orderliness of seasonal balance" (AA, p. 55), and the balance came first, "which is why the animal world and humans could thrive on it" (SB, p. 16). In the model, too, the first three orders keep themselves going without people.
- **To stay stable once people have come: yes.** Only after human beings appeared was anything done against the earth, and it was done through delusion (KD, p. 128). "It is the human being alone who, with awakening, is able to maintain the balance of the earth" (AA, p. 85; so also MSM, p. 238). One awakened person is not enough for this, because "without the human being being complementary with the human being, being complementary with the rest of nature does not come about at all" (KD, p. 93). How many are needed depends on how much the others take (§32.2).
- **To be complete: yes.** "The ultimate goal of the universe is restfulness, and its evidence is awakened human tradition only" (MVD, p. 68). The glossary defines the grandeur of nature as balance in all four orders (PS, p. 130). The model adds one thing. A round with an open way out is left sooner or later, and only a state with no way out can last (B.10).

The strong form can then be derived from two premises. The first is that nature in its own course brings forth human beings (SB, p. 183, in the Hindi; JVD, p. 118). The second is that only awakened people keep the balance once they are there. It follows that every lasting whole that contains the first three orders also contains awakened people, and a search through all the sets of a small network confirms it (Appendix C). That these people must live as an awakened society comes from the passage on being complementary quoted above (KD, p. 93). Without the first premise it fails, because material, plants and animals would go on by themselves. Nature needs awakened societies, then, because its own course leads to human beings. A still stronger reading would require some loss in the first three orders that only human beings can make good. No passage was found that names one (see SB, p. 108; KD, pp. 92–93).

The sciences bear on this in three ways. Life has been on Earth for [at least 3.5 billion years](https://en.wikipedia.org/wiki/Earliest_known_life_forms) and came through [five great extinctions](https://en.wikipedia.org/wiki/Extinction_event) without people, which agrees with the first answer. That human beings were bound to come is the darshan's claim, and biology does not share it. And the Sun is growing brighter, so that plants are expected to [die out](https://en.wikipedia.org/wiki/Future_of_Earth) in some 600 million to a billion years. "Lasting" can only mean for as long as the Earth can carry life.

### 34.4 What is different about the human part

The course that the darshan describes, from the atom through plant, animal and human being to an undivided society, comes out in the model as one round of rounds. The whole looks like an organism, and it differs from one in four ways.

1. **It has to be understood.** Up to the animals, order forms without anyone's understanding it. Seven changes wait for people to open them, and education is among those that cannot be missed. Human beings have to understand the order before they can keep it, so the last stage can fail as the earlier ones cannot.
2. **No one in it is only a means.** The balance does not see to this. People have to. Kant gave [two marks](https://plato.stanford.edu/entries/kant-aesthetics/) of a living thing: its parts are possible only through their relation to the whole, and they bring one another about. The darshan affirms the second mark and only a weaker form of the first. Each composition is a complete unit, and what it has through the earth is its grandeur (KD, p. 128).
3. **It is never finished.** Children begin anew, people tire, relations go wrong. What is stable is a round that is kept up, and not a state that has been reached.
4. **Existence as a whole is not an organism.** An organism lives by exchange with what surrounds it, and nothing surrounds existence. Nor is the ground a part of it.

This is also where the model is furthest from anything that can be measured. The networks were made for the purpose. They show that the darshan's statements fit together. They do not show that the world obeys them.

# Part IX. Taking stock

## 35. The sciences

Each part compares itself with the sciences nearest to it: chemistry and biology (§14.2), economics (§20.6), physics and the study of the brain (chapter 26), and the study of societies (§32.4). This chapter adds what belongs to no single part, and it puts all the conflicts in one place.

### 35.1 Kinds of correspondence

"Correspondence" can mean quite different relations, and they carry different weight.

| In the texts | In the sciences | Relation |
|---|---|---|
| Exchange free of profit and loss (MVD, p. 269) | No gain round a loop: voltage in a circuit, [chains of currencies](https://plus.maths.org/content/its-economy-stupid), [rates at chemical equilibrium](https://en.wikipedia.org/wiki/Detailed_balance) | Same form |
| "As one side gains, another decreases" (KD, p. 109) | [Double-entry accounts](https://arxiv.org/abs/1407.1898) | Same form |
| Uniform space (JV, p. 31) | The laws of physics are the same in every place | Shared symmetry, without a shared law |
| The nucleus has at least as many particles as the orbits (KD, p. 56) | In every neutral atom, protons and neutrons together at least equal the electrons in number | Agrees |
| The Sun's matter is in atoms with the fewest particles (SB, p. 252) | [About 98 per cent](https://openstax.org/books/astronomy-2e/pages/15-1-the-structure-and-composition-of-the-sun) of the Sun's mass is hydrogen and helium, the two lightest elements | Agrees |
| A lasting order is free of exploitation and gives back what it uses (KD, pp. 73, 93) | [A model of societies](https://www.sesync.org/research/human-and-nature-dynamics-handy-modeling-inequality-and-use-resources-collapse-or) in which either overuse or inequality alone can bring collapse | Agrees, as far as a model can show it |
| Hungry atoms need particles, overfull atoms shed them, and the complete atom needs neither (JV, p. 37) | Light nuclei release energy by joining and heavy ones by splitting; those of [mass near 56 to 62](https://en.wikipedia.org/wiki/Nickel-62) are bound most tightly | Analogy. No nucleus is beyond change, and none becomes sentient. |
| The complete atom is free of molecular bondage (AVD, p. 119) | Helium and neon, with full outer shells, form [no stable compounds](https://courses.lumenlearning.com/suny-chem-atoms-first/chapter/occurrence-preparation-and-properties-of-the-noble-gases/) under ordinary conditions | Analogy. They keep their weight. |
| A disturbed unit returns to natural motion (MSM, p. 126) | A living body that keeps its warmth; a swing that comes to rest | Analogy. The disturbance passes into the surroundings. |
| Each order has its own way of being carried on (SB, p. 236; AVD, p. 189) | [Major transitions](https://en.wikipedia.org/wiki/The_Major_Transitions_in_Evolution) in evolution, several of which brought a new way of passing things on | Analogy |
| Awakening is continuous once reached (MSM, pp. 131, 189) | [Threshold concepts](https://www.ee.ucl.ac.uk/~mflanaga/thresholds.html) in education research, which are hard to unlearn once grasped | Analogy |
| The earth is one composition (KD, p. 128) | The [Gaia hypothesis](https://en.wikipedia.org/wiki/Gaia_hypothesis), that living things and their surroundings together keep the Earth fit for life | Similar picture. Many scientists consider the hypothesis weakly supported. |
| Development runs one way (SB, p. 92) | The second law of thermodynamics | No match. The second law leads isolated systems to evenness, and development leads to completion. |
| Constitutional completeness, and *jeevan* itself (MVD, p. 91) | Nothing known | Open |

### 35.2 The conflicts in one place

| Statement | What is known | More in |
|---|---|---|
| The Sun burns by the explosion of overfull atoms (SB, p. 259) | [Neutrinos from the Sun](https://arxiv.org/abs/2006.15115) show light nuclei joining. The statement is also hard to square with SB, p. 252. | |
| There are 120 kinds of atom, 60 of them hungry and the rest overfull (JVD, p. 162), and overfull atoms are radioactive (SB, p. 259) | 118 elements are known. [Eighty have stable forms](https://en.wikipedia.org/wiki/List_of_elements_by_stability_of_isotopes), almost without a break up to lead, element 82. | |
| Light, as the imaging of units on one another, is not a form of "motion or pressure" (SB, p. 252) | Sunlight pushes. A Japanese [solar sail](https://global.jaxa.jp/press/2010/07/20100709_ikaros_e.html) was driven by it in 2010. There is a conflict if light in the ordinary sense is meant. | |
| Gravitation "remains bounded up to the atmosphere of this earth" (KD, p. 104) | The Earth's gravitation holds the Moon, far beyond the air, and follows the inverse-square law there [to within 3 parts in 10¹¹](https://arxiv.org/pdf/0804.1127). There is a conflict if *vatavaran* means the air (Appendix D). | |
| Water first formed on the earth by cosmic rays alone (JV, p. 117), and atoms of all types form on every planet (SB, p. 142) | Asteroids are thought to have brought most of the water, and stars to have made most of the heavier elements | §14.2 |
| The forests that became coal lived on carbon monoxide (KD, p. 78) | Plants take in carbon dioxide | §14.2 |
| Worms, insects, leeches and scorpions arise without parents (KD, pp. 59, 136; MSM, p. 19; SB, p. 184) | Living things [come from living things](https://openstax.org/books/microbiology/pages/3-1-spontaneous-generation). Scorpions, moreover, do not lay eggs, as the passage says they do, but [bear live young](https://www.scielo.br/j/jvatitd/a/9sVN3CvLQ9XM9PbXyJyhXCz). | §14.2 |
| The brain has no place for memory (MSM, p. 20) | Memory is lost when parts of the brain are | §24.3 |
| *Jeevan* is present as long as blood circulates (SB, p. 207), and the body cannot function at all without it (JV, p. 147) | The heart beats for months before the time at which *jeevan* is said to join, and it can beat outside the body | §26.4 |
| Barter came first, and money after it (AA, p. 4) | No society is known to have lived by barter before it had money | §20.6 |
| All wars were fought solely for material gains (MVD, p. 237) | Some were fought over religion | §32.4 |

Two statements are out of date: that the Moon has no water (AA, p. 31), and that paper currency stands for gold (AA, pp. 6, 52). One depends on what is meant by *power*: that a human being gives out more of it than the body's fuel supplies (KD, p. 23; §26.2).

**The conflicts do not spread.** The model uses none of these statements, so each can be mistaken without touching the rest. They are best treated as separate statements of fact, open to correction. Only the one on memory has a price if it is given up altogether, since nothing would then be left that could show *jeevan* from outside (§24.2). The model does use one claim that goes against a common view in the philosophy of science. This is that some changes of the body wait until they are opened, so that not every physical event has a sufficient physical cause.

### 35.3 A caution about numbers

Numbers that look alike are not evidence. In an atom the electron shells hold 2, 8, 18 and 32, and the four orbits of *jeevan* carry 2, 8, 18 and 32 pairs of activities. The first are places for electrons and the second are kinds of activity, as the State-Dynamic Model already warns (Appendix B.2 there). For the same reason the 61 pairs of activities should not be matched with the nuclear masses of 56 to 62.

## 36. What holds, what needs a premise, what does not fit

"Holds" means here that a statement comes out true in the model, and not that it is true of the world. "Fits" says less, namely that the model has a place for it. The premises come first, because much of the rest leans on them.

### 36.1 The premises in one place

| Premise | What rests on it | Where |
|---|---|---|
| Every change balances, and matter is limited | That there are rounds, and that what is used must be made again | §§8.1, 9.5 |
| Completeness, once reached, is never lost | That *jeevan* persists, and that the later planes lie beyond the first | §9.5 |
| What nature gives has no price | That labour is the one measure of exchange | §17.1 |
| Some changes of the body wait until they are opened | That *jeevan* can act at all without giving a push | §23.1 |
| It is always possible to stay as one is | That understanding cannot be forced | §23.5 |
| No condition of *jeevan* is a dead end | That everyone can awaken | §23.5 |
| A lead that brings strain is given up, one that brings none is kept, and the one that never changes has a chance of being tried | That awakening runs one way | §25.3 |
| In every situation there is a right act of each towards the other | Everything said of justice between people | §29.2 |
| Nobody is held by force | That discontent stops in the relations that last | §31.4 |
| What is realised in coexistence is right and never changes, and no other lead lasts | That a society of lasting trust needs realised human beings | §31.5 |
| Nature in its own course brings forth human beings, and only awakened ones keep the balance | That nature needs awakened societies | §34.3 |

None of these is supported by anything in this book. The texts affirm most of them, and a few are the model's own reading. Whoever doubts a result should look here first.

### 36.2 The base

| Statement | In the model |
|---|---|
| Nothing is created or destroyed (SB, p. 113) | A premise, written into every change (§8.1). The physics of the nucleus asks for two counts in place of one (§14.2). |
| There is one ground, the same everywhere, which does not change (MVD, pp. 34, 75) | Built in as a constant. No result here tests it. |
| Nature goes round and comes back to its starting point (AA, p. 15) | Follows, if matter is limited and every change can always happen again (§9.5) |
| Units are countless (MVD, p. 34), and the progression towards completeness is eternally present (SB, p. 52) | The second needs the first, because completion has no return (§9.5) |
| The number of its particles fixes the kind of an atom (SB, pp. 58, 182) | Does not fit as one number. It holds with two, one for the nucleus and one for the orbits (MVD, p. 42; §9.5). |
| Once a disturbed unit is back in its natural motion, the disturbance has left no trace (MSM, p. 126) | Built in. A form in which every step can be undone could not contain it (B.1). |
| Effort, motion and result each come from the other two (MVD, p. 105) | Holds as a relation in which any two settle the third (§8.3). In the making of goods all three can be counted (§17.2). |
| Law is regulation, and regulation is balance (MVD, p. 174) | Fits. Of the three conditions balance is the strongest and contains the other two (§14.1). |
| "Law itself is justice" (MVD, p. 221) | Fits as one round in two halves, from law to truth. As three separate pairs, only this one is stated outright (§9.3). |

### 36.3 Matter and life

| Statement | In the model |
|---|---|
| The material order has the *dharma* of existence (KD, p. 95) | Fits. The number of particles is the one thing that every change keeps (§11.1). |
| The biological order has the *dharma* of growth as well, from one seed to many (KD, p. 95) | Fits. The method is copied, and only a carrier can make a carrier (§11.2). |
| Compounds form in definite proportions (MVD, p. 42; MSM, p. 13) | Follows, if no ingredients can stand in for others that contain the same atoms (§11.5) |
| The decomposing of what is made of cells is the first evidence of cyclicity (MSM, p. 17) | Holds. Without it the first cycle does not close (§12.1). |
| The material order is carried on by result and the biological by seed (MVD, p. 217; SB, p. 236) | Holds, with an exact difference. Matter can always be remade, and a lineage cannot (§12.5). |
| What is missing on this earth will be on some other planet (JV, p. 126) | Goes beyond the model. It needs first cells to go on arising somewhere, for ever (§12.5). |
| "Regulation contains law" (SB, p. 276) | Holds if law is the definite conduct of each unit. It fails if law means that a set makes nothing outside itself (§14.1). |
| Each of the two orders is complementary to the other (KD, p. 96) | Holds, but not in the same way. Life always needs matter. Matter needs life to give back only where life can arise (§14.1). |
| Since plants appeared, fertility has kept increasing (AA, p. 34) | Holds up to a ceiling, and not where too much is carried off (§§13.3, 14.2) |

### 36.4 Exchange and value

| Statement | In the model |
|---|---|
| After exchange the remuneration is as much as before (AA, p. 76) | Holds (§16.1) |
| For every profit somewhere there is a loss somewhere else (AVD, p. 275) | Holds in any one measure (§16.3) |
| Profit was never going to reach everyone (AA, p. 52) | Holds (§16.3) |
| Profit mentalities are exploitation-based (AA, p. 120) | Holds in the sense that a day's pay then buys less than a day's labour (§18.1) |
| Profit has no definite measure (SB, p. 234) | Holds (§18.1) |
| The pace of work is the basis of measurement (AA, p. 119) | Holds. Days times pace give the amount made (§17.2). |
| Evaluation can be made only of labour (AA, p. 112) | Follows, if nature is beyond price (PS, p. 189) and each making gives one product (§17.1) |
| Prosperity in all families (PS, p. 192) | Possible for all at once, if each family's days exceed the value of its need (§18.5) |
| One family can be prosperous only if others are (AA, p. 62) | Nearly. The others must cover their needs, and in the long run have something over (§18.5). |
| Object value remains constant (JV, pp. 123, 137) | Holds for usefulness, not for the labour in a good (§17.3) |
| Values change in currency alone (AA, p. 53) | Holds for cement and gold in the figures given, not for rice (§19.2) |
| The common value lies at the middle of the harvests (AA, p. 66) | Holds for the mean only. A rule for the land's share is missing (§19.1). |
| There is neither profit nor loss in the use of labour (AA, p. 76) | Holds for all growers together, not for each one (§19.1) |
| Exchange between nations by object value and labour value (MVD, p. 269) | Holds with one value for each product, not a day for a day (§18.6) |
| Barter before money, and paper currency for gold (AA, pp. 4, 6) | The first is not supported by what is known, and the second is no longer so. Nothing here rests on them (§20.6). |

### 36.5 *Jeevan*

| Statement | In the model |
|---|---|
| Completion comes by taking in and giving up particles (SB, p. 58), and at once (MVD, p. 91) | Both hold together if the number is reached step by step and the arrangement in one step (§21.4) |
| The complete atom never goes back (KD, p. 63; SB, p. 92) | A premise. It does not follow from anything else (§9.5). |
| Strengths and powers are inexhaustible (JV, p. 40; PS, p. 31) | Holds, because the make-up is the same on both sides of every change (§23.2) |
| *Jeevan* operates the body, and not the reverse (KD, p. 141) | Holds as a matter of form. That anything in the body waits for it is the strongest premise (§23.1). |
| Physical and chemical pressure has no effect on the complete atom (AVD, p. 248) | Holds for the make-up. The condition changes by what is received (§23.2). |
| *Jeevan* is the same in a newborn and an adult (JV, p. 14) | Fits. The body limits what shows (§23.3). |
| Understanding cannot be forced (JV, p. 39) | Holds, if it is always possible to stay as one is (§23.5) |
| All have equal potential to understand (JV, p. 34) | A premise, that no condition is a dead end (§23.5) |
| Only human beings lack definite conduct until they understand (JV, pp. 48–49) | Fits. Much is open to them, and little of it is taken in (§25.2). |
| Realisation is continuous (JV, p. 164) | Follows from two premises about leads (§25.3) |
| The brain has no place for memory (MSM, p. 20) | Conflicts with experiment in its strong form, and cannot be dropped altogether without losing all evidence from outside (§§24.2, 24.3) |
| *Jeevan* is present as long as blood circulates (SB, p. 207) | Does not fit with its joining in the fourth or fifth month, since the heart beats long before (§26.4) |
| The body cannot function at all without *jeevan* (JV, p. 147) | Does not fit, taken strictly (§26.4) |

### 36.6 The person and society

| Statement | In the model |
|---|---|
| Justice becomes clear in the light of contemplation, *dharma* in that of understanding, truth in that of realisation (PS, p. 88) | Fits what is said of the joints, the grades, the steps and the bonds, once showing and being held are told apart (§§27.2, 27.3) |
| In a relationship expectations are settled beforehand (MVD, p. 62) | A premise. Nothing here supports it (§29.2). |
| It cannot be deemed just if both sides are not content (JV, p. 98) | Holds in this direction only. People can be content without justice, and the texts call that consent (§29.3). |
| Justice is first evidenced in a wise family (JV, p. 53) | Follows from the count of relations (§29.3) |
| Trust is at the core of recognising relationships (MVD, p. 247), and it follows from definite conduct (JVD, p. 147) | Both hold, the first as a grant and the second as knowledge (§29.4) |
| Decisions are to be unanimous (JVD, p. 175) | Can reach all people through the tens, if each ten can settle its affairs whatever its delegate has agreed to (§30.3) |
| Ten in every family and council (JVD, p. 134; AA, p. 117) | Nothing in the model singles out ten, and today's numbers do not fill the tiers (§§30.2, 30.5) |
| All communities cannot dissolve into one of them (MSM, p. 127) | Holds (§31.1) |
| Universal orderliness is a goal beside justice in each relationship | Follows. Loops need something common to all (§31.1). |
| Resolution, prosperity, trust and coexistence are the marks of an order that lasts (AA, p. 98) | In part a result, if nobody is held by force. That they can be counted on rests on two premises (§31.4). |
| Tradition is from at least the family (AA, p. 98) | Holds for showing it. To keep it a family needs others (§32.1). |
| All humans, or most humans (AVD, p. 232) | Holds for justice in every relation and for a tradition that keeps itself. Balance with nature needs fewer (§32.3). |
| All wars were fought solely for material gains (MVD, p. 237) | Does not fit (§§31.1, 32.4) |
| Once every family is wise, "there remains no possibility of wrongs and crimes" (JVD, p. 184) | Does not fit, taken strictly, because children begin anew. The passage itself goes on to provide for correction. |
| Fear and temptation, and with them penalties and rewards, belong to delusion alone (AA, p. 85) | Undecided (§32.4) |

### 36.7 The whole

| Statement | In the model |
|---|---|
| "Each unit is orderliness with its ness and participates in overall orderliness" (SB, p. 13) | Holds as a test. A whole is in order exactly when both halves are met, and the test can be put again one level up (§34.1). |
| "In this there simply is no small or big" (KD, p. 104) | A condition of its own. No balance yields it (§33.3). |
| Without human beings being complementary with one another, being complementary with the rest of nature does not come about (KD, p. 93) | Has one reason in the model: what some restore, others can use up (§32.2) |
| Only human beings, with awakening, can keep the balance of the earth (AA, p. 85) | A premise. Together with a second one it yields that nature needs awakened societies (§34.3). |
| The goal of the universe is rest, and its evidence is awakened human tradition (MVD, p. 68) | A statement about an end, which the model cannot test. It shows only that a round with an open way out is left sooner or later (§34.3). |

## 37. Thirty-seven questions for the texts

Formalizing shows where the texts leave a matter open or seem to say different things. Thirty-seven questions have come out of it. They are put here to anyone who knows the texts, above all in the Hindi.

### 37.1 Where to begin

Most depends on six of them.

| Question | What depends on it | No. |
|---|---|---|
| Do cells still arise from matter? (SB, p. 123; KD, p. 136) | Whether a lineage that has ended can ever return | 8 |
| Whose is the extra harvest of better land? | The rule for wheat has no answer to it, and so evaluation by labour is not complete | 13 |
| What in memory belongs to the brain? | The conflict with experiment, and what could show *jeevan* from outside | 23 |
| Is any condition a dead end? | That all can awaken, and that awakening runs one way | 28 |
| Do the two scales of awakening name the same grades, and do the bonds go with them? | The one scale of §27.2, on which the account of the person rests | 30 |
| Can a relationship end? | That discontent stops in relations that last, which needs people to be free to leave | 36 |

### 37.2 On the base

**1. How does an atom arrive at completeness?** The nucleus has at least as many particles as the orbits (KD, p. 56). The *jeevan* atom has one particle at its centre (AVD, p. 118) and four occupied orbits (MVD, p. 78), so it must be an exception to the rule. No atom that keeps the rule is one particle away from it. Either the rule has further exceptions, or completion rearranges many particles at once. Its description as instant favours the second (MVD, p. 91; MSM, p. 118; §21.4).

**2. Which completeness opens which plane?** Constitutional completeness opens the second (AVD, p. 140). For the rest the glossary is clearest. The second cycle runs from the animal order towards the deluded human being and back (PS, p. 138). The third runs from the discerning human being (*bhrantabhrant*) towards the deific one, who is free of delusion, and back (PS, p. 91). The discerning human being comes after realisation (PS, p. 138), so the third cycle lies wholly beyond realisation. The step into it must then be activity completeness, and the step out of it, to the divine plane and release (PS, p. 105), conduct completeness. The Ontology study reads the two in the same way (§1.12.2 there). One passage differs. It places deific and divine humans in a single plane, that of complete awakening (AA, p. 23), and both are called completely awakened elsewhere too (MVD, p. 88).

**3. When does decline stop being possible?** *Jeevan* is said to move towards awakening or decline according to its *sanskar* (MVD, p. 289), and the glossary has decline inside both of the later cycles. Yet the later passages are called *sankraman* (AVD, p. 66), which by definition has no return (JVD, p. 114). The natural reading is that decline stays inside a cycle and never crosses back over a completed step, and the glossary comes close to saying so (PS, p. 203). What declines inside the third cycle would then be motive and conduct and not knowledge, for the discerning human being still lives for wealth and progeny (MVD, p. 198). This last point is an inference.

**4. Why is the weak force paired with *chitta* and the strong with *buddhi*?** The texts give no reason (SB, p. 85). A reason would turn the pairing of §26.3 from a rule of reading into a claim that can be tested.

**5. Are the numbers 60 and 61 connected?** There are said to be 60 hungry kinds of atom (JVD, p. 162), and *jeevan* has 60 pairs of activities in its orbits and one at its centre (AVD, p. 91). If the complete atom had as many particles as it has pairs, it would have 61, with 60 numbers below it. No text says so. An atom is also said to need at least two particles (MSM, p. 12), which would leave 59 numbers and not 60.

**6. What does *power* mean** where the body is said to give out more than its fuel supplies (KD, p. 23)? The answer decides whether there is a conflict with measurement.

**7. Do the first three orders lose anything that only human beings can make good?** If so, nature needs awakened societies for its own sake. If not, it needs them because its course leads to human beings (§34.3).

### 37.3 On matter and life

**8. Do cells still arise from matter?** Everything that was to emerge from chemical substances on this earth is said to have emerged already (SB, p. 123). Another passage says that the forming of the two elements is seen today, and speaks in the present tense of *prana-sutras* being formed from them (KD, p. 136). The first suggests that elevation has stopped here. The second suggests that it goes on, unless it means only what happens inside living cells. Together with the next question it decides whether a lost lineage can ever return (§12.5).

**9. What brings about a change of method, and where does it happen?** It is placed in the cells of plants (KD, p. 59) and in the *prana-sutras* once a first kind of composition is enriched (KD, p. 136). The model needs to know whether a method can also change back.

**10. Are the particles of the nucleus and of the orbits of one sort?** The list treats them as one. Physics has at least three (§14.2).

**11. What are the nourishment-element and the composition-element?** If they can be named, the worked example can use them in place of glucose and glycine.

**12. Where does the rest go?** A part of the material order's substance is said to change into the biological order and the *greater part* of the biological order's substance to change back (MSM, p. 17). The remainder may be what animals and human beings live on. That is a guess, and they are not on this list.

### 37.4 On exchange and value

**13. Whose is the extra harvest of better land?** By the texts' own principle it is nobody's monopoly (PS, p. 189), but no passage says what becomes of it. The natural accessibility of raw materials is among the things by which the production committee is to be judged (AA, p. 146), and values are to be set with an eye to the productivity of the object (AA, p. 145). The sum by which objects are valued also names natural abundance "being at hand" (AA, p. 119). Any of these may be the place for a rule.

**14. Who bears the difference when work gets easier?** Claims entered in days outrun the goods in the store (§19.2). They could be written down with the goods, shared among all, or written in goods from the start.

**15. Does the product have one value, or does each maker's own time count?** The model takes the first (§17.2). The nearest passage speaks of the object, the time, the technique and the dexterity together (AA, p. 119).

**16. Is the "middle point" the mean?** The model needs it to be (§19.1). A reader of the Hindi can say whether anything in the passage speaks against it.

**17. How do skill, proficiency, speed, time and means combine, and how does a trained day count?** §17.2 has only a proposal.

**18. How is the work divided among goods that are made together?** (§17.3)

**19. What if usefulness and labour disagree?** Two goods may hold the same labour while one is far more useful. The model takes usefulness as a yes or no. The texts may mean more than that.

**20. Is an uneven exchange that both want an exchange or a gift?** One passage speaks of exchange (MVD, p. 67), and gift has a definition of its own (PS, p. 213). The model splits such an exchange into an even one and a gift.

**21. How far out does the rule of the family reach?** Inside the family goods go by need. If the world is in the end one family (the texts speak of "world family humans": AA, p. 119), it has to be asked whether exchange by labour remains between families or gives way to the family's own rule.

### 37.5 On *jeevan*

**22. How many particles does the complete atom have, and how are they arranged?** The width of the step depends on it (§21.4).

**23. What in memory belongs to the brain?** A statement that the brain keeps a part would remove the conflict with experiment, and what is left to *jeevan* would become the thing to look for (§24.2).

**24. Does the circulation of the blood need *jeevan*?** The two signs of death can come apart (SB, p. 207; PS, p. 155), and one of them has to decide.

**25. Which animals have a *jeevan*?** A developed brain is required (SB, p. 205), and an animal of this order is one that imitates human instructions (PS, p. 80). Insects and moths are listed with birds among those that come from eggs (PS, p. 4). It is not said whether they belong to this order.

**26. Does *atma* take up the signals of existence before awakening too?** The definition does not limit it to the awakened (PS, p. 142). If it does, something else must hold back their effect.

**27. Does an awakened *jeevan* have to learn again in a new body?** The level is held (§23.4), but a new body lets little through at first (§23.3).

**28. Is any condition a dead end?** (§23.5)

**29. What becomes of the weight?** Is the complete atom without weight, or only not held by it? (§26.4)

### 37.6 On the person and society

**30. Do the two scales of awakening name the same grades, and do the bonds go with them?** One scale goes by conduct (MVD, p. 160) and one by the faculty that drives (MVD, pp. 278–279). The words agree, and so do the first two steps (AA, p. 19) and what releases the bonds (MVD, p. 139). The kinds of human being (SB, pp. 93–94) give the same order but not the same steps. No passage was found that says it outright.

**31. Are the ten of a family adults who understand, with children besides?** (AA, p. 117; JVD, p. 134.) The number of tiers depends on it.

**32. What does a ten do when its delegate has agreed to something that it cannot live with?** The pass up is there to prevent this. No passage was found on what follows if it happens.

**33. How are delegates chosen as long as a ten cannot see who lives with resolution?** (§30.5)

**34. Who settles a dispute between people whose tens meet only far up?** By the tree it would have to travel there. The texts want things settled near home.

**35. Does anything single out the number ten?**

**36. Can a relationship end?** Once recognised, relationships "are expected to be fulfilled for the lifetime" (MVD, p. 247). The result on contentment needs people to be free to leave (§31.4), and the family study calls the silence of the texts on this the most serious gap in the account (§4.2.4 there).

**37. Does evaluation ever come to an end?** Each is to evaluate each, everywhere. It is not said whether this falls away once all have shown that they understand.

## 38. How it fits the studies in this collection

**The [State-Dynamic Model](../../Studies/A-State-Dynamic-Model-Of-Coexistence/A-State-Dynamic-Model-Of-Coexistence.md).** The model does not replace it. That study describes types, conditions and events. The list of changes would sit beneath it as a small core in which claims about rounds, returns and balance can be proved or refuted. The study already has three of the changes of Part III as kinds of event: structural closure, disintegration and pranic reproduction (Appendix A.6 there). The list gives them amounts and joins them into one cycle. The [note on physical dynamics](../../Studies/A-State-Dynamic-Model-Of-Coexistence/Technical-Note-Physical-Dynamics-And-Unit-Activity.md) beside it asks for the exchanges, reactions and transport of the pranic order (§9 there). The first two are supplied here in their simplest form, and transport is not. The study also describes the loop from the body to *jeevan*, back to the body, and from the consequences to later evaluation (§6.4 there), and it asks for a more precise account of the link and for observations that could tell it from other explanations (§12.5 there). §§23.1, 23.3 and 24.2 are a first answer. It asks how arrangements go on when people change, how councils communicate, and how a dialogue reaches a decision (§12.7 there). For this see §§30.3 to 30.5 and 32.1. Its call for explicit correspondences with the sciences (§12.8 there) is taken up in chapter 35.

**The [Ontology study](../../Studies/The-Ontology-of-Coexistence/The-Ontology-of-Coexistence.md)** says that the planes below the divine are also called cycles, and it places the discerning human being within the third (§1.12.2 there), as the glossary does. The model has the same planes (§21.5).

**The [Epistemology study](../../Studies/The-Epistemology-of-Coexistence/The-Epistemology-of-Coexistence.md)** asks for an observation that would tell *jeevan* from its absence, and it says that the texts do not yet answer the objection from the closure of physics (§7.3 there). The model says what kind of observation it would have to be (§24.2). It does not answer the objection either. It says where closure would have to fail, at the openings and nowhere else, and that conservation need not fail at all (§23.1). The study could also use the account of partial views (§28.2) and of knowledge and information (§23.7).

**The [Axiology study](../../Studies/Axiology-Value-Theory/Axiology-Value-Theory.md)** states harmony and justice as conditions, and justice as four that must all hold (Appendix A there). The book adds why four harmonies are enough within a person (§27.1), why agreement in every pair is not enough within a society (§31.1), which part of justice an account can show (§20.4), and why the fourth condition, that both are satisfied, cannot stand in for the others (§29.3).

**[Prosperity Economics and Right Use](../../Studies/Prosperity-Economics-And-Right-Use/Prosperity-Economics-And-Right-Use.md)** reads the same passages as Part IV (§§3.4, 3.6, 3.7 and 3.14 there), and nothing here disagrees with it. It lists as a weakness that the middle point may do for wheat, while goods made in several stages need accounting methods that the texts do not develop (§9.1 there), and it points to input–output tables for this (§§4.10, 8.5 there). §17.1 and B.32 carry that out, with the wear of tools counted as past labour. The study also asks how values are to be set when skills, tools and land differ (§9.7 there), and wants differences due to nature kept apart from differences in effort (§8.5 there). §19.1 shows how large the first can be in a small case, and that the rule for wheat does not separate them by itself. How skill counts stays open (§17.2).

**[How Undivided Society Is Established](../../Studies/How-Undivided-Society-Is-Established/How-Undivided-Society-Is-Established.md)** takes undivided society and universal orderliness as two sides of one achievement, recognition and functioning (§1.1 there). In the model these are the shared mark of §31.1 and the working tens of chapter 30. The study leaves open when a village or a world society has shown enough (§7.5 there), and §32.3 answers with four numbers in place of one. It also asks for safeguards against hidden domination and mistaken claims of understanding, and §30.5 shows where the tens have none of their own.

**The study of [self-sustaining organisations](../../Studies/How-To-Form-Self-Sustaining-Organizations/How-To-Form-Self-Sustaining-Organizations.md)** notes that the design has no theory of members who act in bad faith. Neither has this book, although it shows what they can do to a ten that cannot see them (§30.5).

**The study of [artificial intelligence](../../Studies/Artificial-Intelligence-And-Coexistence/Artificial-Intelligence-And-Coexistence.md)** has yet to name a public test for the difference between a person and an artefact (§5.1 there). §24.4 says what such a test would have to find.

## Appendix A. Symbols

The symbols say in short form what Parts II to VIII say in words. They are this book's own and are attributed to no text. A few letters do different duty in different parts. Thus $\ell$ is the row of working days in A.3 and the level of a person in A.4 and A.5, $v_r$ is the net effect of a change and $v$ without an index the row of labour values, and $\pi$ is a list of prices in A.3 and a chance in A.5.

### A.1 The base

- **Ground.** A constant $\mathbb S$, outside every collection defined below. The State-Dynamic Model uses the same symbol.
- **Kinds.** A set $K$ with a map $o:K\to\lbrace\text{material},\text{biological},\text{animal},\text{knowledge}\rbrace$. An atomic kind is a pair $(c,p)$: $c$ particles in the nucleus and $p$ in the orbits.
- **Situations.** Vectors $x\in\mathbb N^{K}$. The entry $x_k$ is the number of units of kind $k$, never negative.
- **Changes.** A set $R$. Each change $r$ is a pair $a_r\to b_r$ with $a_r,b_r\in\mathbb N^{K}$. It can happen in $x$ when $x\ge a_r$, and it gives $x+v_r$, where $v_r=b_r-a_r$ is its net effect.
- **Conservation.** A count $m:K\to\mathbb N$ of particles with $m\cdot v_r=0$ for every $r$.
- **Courses.** A course from $x$ to $y$ is a finite run of changes, each of them possible when its turn comes, that begins in $x$ and ends in $y$.
- **Planes.** Write $k\to l$ when some change uses up $k$ and makes $l$, that is, $a_r(k)>b_r(k)$ and $b_r(l)>a_r(l)$. Write $k\leadsto l$ when a chain of such arrows leads from $k$ to $l$. A plane is a class of kinds each of which leads to all the others, and $\leadsto$ puts the planes in order. Once *jeevan* joins and leaves bodies, the arrow has to follow the particles: $k\to l$ when some change puts particles of a $k$ into an $l$, with body and *jeevan* counted as two linked units. Otherwise all planes fall into one (B.47).
- **Regulation.** For each kind $k$, a set of states $\Sigma_k$ with a natural state $n_k$, a range $D_k\subseteq\Sigma_k$ within which regulation works, and a map $\rho_k:D_k\to D_k$ with $\rho_k(s)=n_k$. Hence $\rho_k\circ\rho_k=\rho_k$.
- **Law, regulation and balance of a set $S\subseteq K$.** Law: every change that can happen within $S$ yields only members of $S$. Regulation: every member of $S$ that some of these changes uses up is made by another of them. Balance: there are rates $w_r>0$ for all these changes such that $\sum_r w_r\thinspace(b_r-a_r)\ge 0$ for every member of $S$. Balance contains regulation, because a member that is used up at a positive rate and made by no change would run down. $S$ is in order when it has law and balance. Where every unit has particles and every change keeps their number, balance contains law as well, and is then the same as order (B.24).
- **Offers.** Within a whole, some kinds belong to one unit alone and the others are shared. An offer of the unit is what it yields and takes of the shared kinds when it works at positive rates that leave none of its own kinds diminished.
- **Lasting statements.** Let $P$ be a set of conditions, and let $p\le q$ mean that $p$ can lead to $q$. A lasting statement is a set $U\subseteq P$ such that $p\in U$ and $p\le q$ imply $q\in U$. Its *not* is $\neg U=\lbrace p:\ q\notin U\ \text{for every}\ q\ge p\rbrace$.
- **A line of followers.** Members $0,1,\dots,n$, from the leader outwards, with states $z_i(t)$ and $z_i(t+1)=z_{i-1}(t)$ for $i\ge1$. The strain at step $t$ is the number of $i\ge1$ with $z_i(t)\ne z_{i-1}(t)$.
- **Views.** A view is a map $V$ from units, or from situations, to what is seen of them. A right treatment is a map $T$ from the same units or situations to acts. $V$ *settles* $T$ when $V(u)=V(u')$ always implies $T(u)=T(u')$.

### A.2 Matter and life

The kinds are as follows. Every one of them has at least one particle, $m(k)\ge1$. A lone particle is $e$. An atom is a pair $(c,p)$ with $1\le p\le c$ and $m=c+p$, and $(c,p)^{\ast}$ is the same atom excited. $\mathrm{Nou}$ and $\mathrm{Com}$ are the two elements, $\mathrm{Cell}$ is the first cell, $\mathrm{Seed_\sigma}$ and $\mathrm{Plant_\sigma}$ carry the method $\sigma$, and $\mathrm{Res}$ is the residue. In the example $\mathrm{Nou}=\mathrm{C_6H_{12}O_6}$ and $\mathrm{Com}=\mathrm{C_2H_5NO_2}$, so that $\mathrm{Cell}$, $\mathrm{Seed_\sigma}$ and $\mathrm{Res}$ are each $\mathrm{C_8H_{17}NO_8}$.

| No. | In general | In the example |
|---|---|---|
| 1 | $2e\to(1,1)$ | $(1,1)$ is hydrogen |
| 2 | $(c,p)+e\to(c+1,p)$, or $(c,p+1)$ if $p<c$ | |
| 3 | $(c,p)\to(c,p)^{\ast}$ | |
| 4 | $(c,p)^{\ast}\to(c-1,p)+e$ if $p<c$, or $(c,p-1)+e$ if $p>1$ | |
| 5 | $(c,p)^{\ast}\to(c,p)$ | |
| 6 | $(1,1)^{\ast}\to2e$ | |
| 7 | $n_1A_1+\dots+n_jA_j\to M$ | $2\thinspace\mathrm H\to\mathrm{H_2}$, and so for every molecule and compound |
| 8 | $M\to n_1A_1+\dots+n_jA_j$ | The same reversed, and for $\mathrm{Res}$ as well |
| 9, 10 | $n_1Q_1+\dots+n_jQ_j\rightleftharpoons q\thinspace C$ | $2\mathrm{H_2}+\mathrm{O_2}\rightleftharpoons2\mathrm{H_2O}$; $\mathrm C+\mathrm{O_2}\rightleftharpoons\mathrm{CO_2}$; $\mathrm{CO_2}+\mathrm{H_2O}\rightleftharpoons\mathrm{H_2CO_3}$; $\mathrm{N_2}+3\mathrm{H_2}\rightleftharpoons2\mathrm{NH_3}$ |
| 11 | Acids and alkalis $\rightleftharpoons$ $\mathrm{Nou}$, $\mathrm{Com}$ | $6\mathrm{H_2CO_3}\rightleftharpoons\mathrm{Nou}+6\mathrm{O_2}$; $4\mathrm{H_2CO_3}+2\mathrm{NH_3}\rightleftharpoons2\mathrm{Com}+2\mathrm{H_2O}+3\mathrm{O_2}$ |
| 12 | $\mathrm{Nou}+\mathrm{Com}\to\mathrm{Cell}$ | |
| 13 | $\mathrm{Cell}+\mathrm{Nou}+\mathrm{Com}\to2\thinspace\mathrm{Cell}$ | |
| 14 | $\mathrm{Seed_\sigma}+\text{food}\to\mathrm{Plant_\sigma}$ | $\mathrm{Seed_\sigma}+2\mathrm{Nou}+2\mathrm{Com}\to\mathrm{Plant_\sigma}$ |
| 15 | $\mathrm{Plant_\sigma}\to q\thinspace\mathrm{Seed_\sigma}+\text{residue}$, $q\ge2$ | $\mathrm{Plant_\sigma}\to2\thinspace\mathrm{Seed_\sigma}+\mathrm{Res}$ |
| 16 | A carrier of $\sigma$ $\to$ a carrier of $\sigma'$ | $\mathrm{Cell}\to\mathrm{Seed_1}\to\mathrm{Seed_2}$ |
| 17 | In a living unit: airs, water, alkali $\to$ $\mathrm{Nou}$, $\mathrm{Com}$ | $6\mathrm{CO_2}+6\mathrm{H_2O}\to\mathrm{Nou}+6\mathrm{O_2}$; $4\mathrm{CO_2}+2\mathrm{H_2O}+2\mathrm{NH_3}\to2\mathrm{Com}+3\mathrm{O_2}$ |
| 18 | In a living unit: food and oxygen $\to$ carbon dioxide and water | $\mathrm{Nou}+6\mathrm{O_2}\to6\mathrm{CO_2}+6\mathrm{H_2O}$ |
| 19 | A living unit $\to$ residue | $\mathrm{Cell}\to\mathrm{Res}$; $\mathrm{Seed_\sigma}\to\mathrm{Res}$; $\mathrm{Plant_\sigma}\to3\thinspace\mathrm{Res}$ |
| 20 | Residue and oxygen $\to$ airs, water, alkali | $2\mathrm{Res}+15\mathrm{O_2}\to16\mathrm{CO_2}+2\mathrm{NH_3}+14\mathrm{H_2O}$ |
| 21 | Residue $\to$ coal and the rest | $2\mathrm{Res}\to15\mathrm C+\mathrm{CO_2}+2\mathrm{NH_3}+14\mathrm{H_2O}$ |

With atoms of up to 16 particles at the centre and 8 in orbit, the example has 216 kinds and 609 changes. From the molecules upwards it has 16 kinds and 36 changes. In changes 17 and 18 the living unit is on both sides, so it must be present and is not used up. A living unit has the make-up of what went into it, and "the return" means changes 19 to 21 together with the taking apart of the residue in 8.

### A.3 Exchange and value

There are $k$ goods and $n$ families, and $j=0$ stands for the reserve. $G_{a,i}$ is one unit of good $a$ held by $i$. $N_z$ is a unit of the material $z$ of nature, and $U_a$ is a used unit of $a$. $P_i$ is a person of family $i$ who is rested, and $P_i^{\ast}$ is the same person after a day's work. $P_i[\mu]$ is a person who has the method $\mu$.

Making one unit of good $b$ uses up $A_{ab}\ge0$ of each good $a$ and $E_{zb}\ge0$ of each material $z$, and takes $\ell_b>0$ days. $A$ and $E$ are tables with one column for each good, and $\ell$ is a row. The labour values are a row $v$ with

$$v=vA+\ell .$$

Prices with a mark-up $r_b\ge0$ on the cost of good $b$, when a day's work is paid 1, are a row $\pi$ with $\pi=(\pi A+\ell)D$, where $D$ is the diagonal table with entries $1+r_b$. What $i$ holds is a column $h_i$, its need for a year is $d_i$, and it works $L_i$ days. The rate $q_{ab}>0$ is the amount of $b$ given for one unit of $a$, and a measure of value is a function $v>0$ with $q_{ab}=v_a/v_b$ (B.4).

| No. | Change | In symbols |
|---|---|---|
| 1 | Making | $\sum_aA_{ab}G_{a,i}+\sum_zE_{zb}N_z+\ell_bP_i[\mu]\to G_{b,i}+\ell_bP_i^{\ast}[\mu]+\text{scrap}$ |
| 2 | Exchange | $\sum_as_aG_{a,i}+\sum_at_aG_{a,j}\to\sum_at_aG_{a,i}+\sum_as_aG_{a,j}$, with $v\cdot s=v\cdot t$ |
| 3 | Through the reserve | The same with $j=0$ |
| 4 | Use | $\sum_ac_aG_{a,i}+P_i^{\ast}\to P_i+\sum_ac_aU_a$ |
| 5 | Return | $U_a\to$ the materials $N_z$ that went into it |
| 6 | Gift | $\sum_as_aG_{a,i}\to\sum_as_aG_{a,j}$, where $i$ is willing |
| 7 | Taking | As 2 with $v\cdot s>v\cdot t$, where $i$ is helpless or does not know |
| 8 | Teaching | $P_i[\mu]+P_j\to P_i^{\ast}[\mu]+P_j^{\ast}[\mu]$ |

Scrap is counted with the used goods. Give $G_{a,i}$ the number $v_a$, $P_i$ the number 1, and everything else 0. Changes 1, 2, 3, 5, 6 and 7 keep the sum of these numbers. Change 4 alters it by $1-v\cdot c$, and 8 lowers it by 2. This is the sense in which labour value is carried.

The premises are these. Each making gives one product (used in B.32 to B.36). Goods can be divided (B.29, B.30). One method, or an average of several, is in use for each good (B.32, B.33). Nature's materials have no entry in the account of value (B.32). Years are independent and alike (B.40 only).

### A.4 *Jeevan*

- ***Jeevan*.** $Q$ is a finite set of conditions, the same for every *jeevan*, with a first one $q_0$. $J_q$ is a free *jeevan* in the condition $q$, and $\hat J_q$ a joined one. All have the same make-up, $m(J_q)=m(\hat J_q)=n^\ast$. No text gives the number $n^\ast$. Apart from completion, no change alters the number of *jeevans*. The conditions can be sorted by the level $\ell$ of A.5.
- **Bodies.** $B$ is a formed body with an enriched brain, $\hat B$ the living body and $\bar B$ its remains. A living being is a linked pair of one $\hat B$ and one $\hat J_q$.
- **What a body lets through and can do.** $S_B$ is the set of signals that $B$ passes on, and $\sigma_B(x)\in S_B$ is the signal in the situation $x$. $A_B$ are its changes that go by themselves and $O_B$ those that wait. All are changes of the list and balance in $m$.
- **Receiving.** $\delta(q,s)\subseteq Q$ is the set of conditions that can come next in the condition $q$ on the signal $s$. It always contains $q$.
- **Opening.** $\gamma(q,s)\subseteq O_B$ is the set of waiting changes that are opened in the condition $q$ on the signal $s$.
- **Rightly opened.** A view $V$ is a map from situations to what is seen of them. $\mathrm{Right}(V)$ is the set of those $u\in O_B$ for which $V(x)$ settles whether $u$ is right in $x$. What can be opened rightly grows with the level.

| No. | Change | In symbols |
|---|---|---|
| 1 | Completion | $(c,p)^\ast+z\thinspace e\to J_{q_0}+z'\thinspace e$, with $c+p+z=n^\ast+z'$ |
| 2 | Joining | $B+J_q\to\hat B+\hat J_q$ |
| 3 | Receiving | $\hat J_q\to\hat J_{q'}$, with $q'\in\delta(q,\sigma_B(x))$ |
| 4 | Opening | $\hat J_q+a_u\to\hat J_q+b_u$, with $u\in\gamma(q,\sigma_B(x))$ |
| 5 | Parting | $\hat B+\hat J_q\to\bar B+J_q$ |
| 6, 7 | The two later completions | Cases of 3 in which no chain of changes leads from $q'$ back to $q$ |

The premises are these. No change alters $n^\ast$ or gives matter for a *jeevan* (used in B.45 and B.47). $O_B$ is not empty, so that some changes of a body wait for something that is not on the list of its parts (B.48, B.53). It is always possible to stay as one is (B.50). A lead is given up or kept as stated in B.55. That no condition is a dead end (§23.5) is used in no proof.

### A.5 The person and society

- **The line.** The faculties are numbered 0 to 4 from *mun* to *atma*. Joint $i$ lies between the faculties $i-1$ and $i$ and is closed when faculty $i$ leads. The level $\ell$ is the number of closed joints in the unbroken run that begins at joint 1. Justice, *dharma* and truth have the numbers 1, 2 and 3.
- **Two people.** $T_i(x)$ is the right act of $i$ towards $j$ in the situation $x$, and $T_j(x)$ that of $j$ towards $i$. $V_i$ is what $i$ sees. A rule $f_i$ on $V_i$ says how $i$ acts, and a rule $e_i$ on $V_i$ says what $i$ expects from $j$.
- **A record.** $\theta$ is the chance that an act is right, $F$ its spread before the first act, and $\pi$ the chance granted to $\theta=1$.
- **Translations.** A group $G$ and, for every two people $i,j$ who deal with each other, a member $g_{ij}$ of $G$ with $g_{ji}=g_{ij}^{-1}$.
- **Councils.** A tree with one council at the top. Every other council $c$ shares one member, its delegate, with the council above it. Person $p$ agrees to a value $y_p$, and $A_c$ is the set of joint values that $c$ can live with.
- **Accounts of a society.** Family $i$ holds $h_i(t)\ge0$ in season $t$, and $h_i(t+1)=h_i(t)+w_i(t)-c_i(t)+g_i(t)$. Here $w_i(t)\le\bar w_i$ is what its work brings in, $c_i(t)$ is what it uses, and $g_i(t)$ is what it gains from the others, with $\sum_i g_i(t)=0$. The total stock of material $N$ is finite.
- **Learners, signs and knowers.** Three further kinds. Study: learner, knower and sign give two knowers and the sign. Exploration: a learner gives a knower.

The premises are these. In every situation there is a right act of each towards each other, and what one owes to several people can be done together (B.57). Conduct that is definite has a chance above zero, however small (B.58). The councils share no members except the delegates (B.60). Whoever is not content leaves with a chance that does not sink to zero (B.65). That only realised human beings have conduct that is definite for good (§31.5) is used in no proof.

### A.6 The joined list

The kinds are fertile soil $\mathsf F$, plants $\mathsf P$, used matter $\mathsf W$ that nature takes up by itself, animals $\mathsf A$, free *jeevans* $\mathsf J$, children $\mathsf C$, people who understand, rested $\mathsf H$ or tired $\mathsf T$, goods in store $\mathsf S$ and at hand $\mathsf G$, used goods where people live $\mathsf w$, and relations in good repair $\mathsf R$ or gone wrong $\mathsf r$. The first three, goods and used goods count as one particle each, a *jeevan* as $n^\ast$, a child as $n^\ast+1$, an animal or a grown person as $n^\ast+2$, and a relation as none. A day's work makes or gives back $y$ units.

| No. | Change | In symbols |
|---|---|---|
| 1 | Growth | $\mathsf P+\mathsf F\to2\mathsf P$ |
| 2, 3 | Withering and rotting | $\mathsf P\to\mathsf W$ and $\mathsf W\to\mathsf F$ |
| 4 | Living | $\mathsf A+\mathsf P\to\mathsf A+\mathsf W$ |
| 5 | Breeding | $\mathsf A+2\mathsf P+\mathsf J\to2\mathsf A$ |
| 6 | Dying | $\mathsf A\to2\mathsf W+\mathsf J$ |
| 7 | Production | $\mathsf H+y\thinspace\mathsf P\to\mathsf T+y\thinspace\mathsf S$ |
| 8 | Exchange | $\mathsf H+\mathsf S+\mathsf R\to\mathsf H+\mathsf G+\mathsf R$ |
| 9 | Health | $\mathsf T+\mathsf G\to\mathsf H+\mathsf w$ |
| 10 | Giving back | $\mathsf H+y\thinspace\mathsf w\to\mathsf T+y\thinspace\mathsf F$ |
| 11 | Justice | $\mathsf H+\mathsf r\to\mathsf H+\mathsf R$ |
| 12 | Birth | $\mathsf H+\mathsf G+\mathsf J\to\mathsf H+\mathsf C$ |
| 13 | Education | $\mathsf H+\mathsf C+\mathsf G\to2\mathsf H$ |
| 14 | Tiring | $\mathsf H\to\mathsf T$ |
| 15 | Children's needs | $\mathsf C+\mathsf G\to\mathsf C+\mathsf w$ |
| 16 | Death | $\mathsf T\to2\mathsf W+\mathsf J$ |
| 17 | Falling out | $\mathsf R\to\mathsf r$ |

Withering, the living and dying of animals, and changes 14 to 17 happen at some rate above zero, whatever people do (B.68).

## Appendix B. Proofs

The proofs are grouped by part, and those on the base come first because the others lean on them. Each uses only what is said in it, in an earlier one or in Appendix A.

### On the base

**B.1 Regulation forgets.** Let $x\ne y$ be two disturbed states of a unit, and let regulation lead both to the natural state: $\rho(x)=\rho(y)=n$. If some step $\sigma$ undid it, then $x=\sigma(\rho(x))=\sigma(n)=\sigma(\rho(y))=y$. So nothing undoes regulation. It is also finished the first time, since $\rho(\rho(x))=\rho(n)=n=\rho(x)$. In a group only the step that does nothing has this property.

**B.2 Courses.** The empty run is a course from $x$ to $x$. A course from $x$ to $y$ and one from $y$ to $z$, put end to end, are a course from $x$ to $z$. Situations and courses therefore form a category. If $x\ge a_r$, then $x+u\ge a_r$ as well, so a course from $x$ to $y$ also leads from $x+u$ to $y+u$, whatever else is present. Two courses can thus go on side by side. A count that every change keeps is the same at both ends of a course. Call $y-x$ the net effect of the course. The sum of two net effects is again one, by running the courses side by side. If every step has a way back, so has every course, and with each net effect its opposite is one too. The net effects then form a group. The situation with no units in it adds nothing to any other. It is still a situation, and not the ground.

**B.3 Finite and unending means a round.** Suppose that only finitely many situations can occur, and that from every one of them each change on the list can still happen at some later time. Start anywhere and go on until every change has happened at least once. Call the situation reached $x_1$. Repeat to get $x_2$, $x_3$ and so on. There are finitely many situations, so $x_i=x_j$ for some $i<j$. The run from $x_i$ to $x_j$ uses every change and ends where it began.

**B.4 No gain round any loop.** Let $q_{ab}$ be rates with $q_{ba}=1/q_{ab}$. If $q_{ab}=v(a)/v(b)$, the product of the rates round any loop is 1. Conversely, suppose every such product is 1. In each connected market choose a good $a_0$, and let $v(a)$ be the product of the rates along any path from $a$ to $a_0$. Two paths between the same goods form a loop, so $v(a)$ does not depend on the path, and $q_{ab}=v(a)/v(b)$. Another choice of $a_0$ multiplies $v$ by one constant, which is why the measure is fixed only up to scale.

**B.5 No influence without some disturbance, in ordinary quantum mechanics.** Let a thing $A$ meet a thing $B$ through a linear evolution $U$, and suppose that $A$ always ends as it would have done alone: $U(a\otimes b)=Va\otimes\varphi(a,b)$ for all states $a$ and $b$, with $V$ linear and invertible. Take independent $a_1$ and $a_2$. By linearity, $V(a_1+a_2)\otimes\varphi(a_1+a_2,b)=Va_1\otimes\varphi(a_1,b)+Va_2\otimes\varphi(a_2,b)$. Since $Va_1$ and $Va_2$ are independent, $\varphi(a_1,b)=\varphi(a_1+a_2,b)=\varphi(a_2,b)$. What happens to $B$ is therefore the same whatever state $A$ was in, so nothing about the state of $A$ reaches $B$.

**B.6 Lasting statements.** *Six answers on five levels.* If the conditions are $0<1<\dots<4$, a lasting statement that holds at all holds from some first level onwards. There are five such statements, and one that never holds. *Planes.* Two conditions $p$ and $q$ lead to each other exactly when the same lasting statements hold in both. If $p\le q\le p$, every lasting $U$ contains both or neither. Conversely, $\lbrace r:p\le r\rbrace$ is lasting and holds in $p$. If it holds in $q$, then $p\le q$, and the same with $p$ and $q$ exchanged. *Yes or no.* $U$ and $\neg U$ together cover all conditions, for every lasting $U$, exactly when every step has a way back. Suppose that every step has one, and that $p\notin U$. If some $q\ge p$ were in $U$, then $q\le p$ would put $p$ in $U$. So $p\in\neg U$. Conversely, let $p\le q$ without a way back, and take $U=\lbrace r:q\le r\rbrace$. Then $p$ is not in $U$, and it is not in $\neg U$ either, because $q\ge p$ is in $U$. This is "not yet". *Never ruled out.* By the definition, $\neg\neg U$ holds in $p$ exactly when from every $q\ge p$ some condition in $U$ can still be reached. On the five levels this is so for every statement but the one that never holds.

**B.7 Strain counts the changes of the leader.** From $z_i(t+1)=z_{i-1}(t)$ it follows that $z_i(t)=z_0(t-i)$ once $t\ge i$. So for $t\ge n$ the neighbours $i-1$ and $i$ disagree exactly when $z_0(t-i+1)\ne z_0(t-i)$. The strain is therefore the number of changes that the leader made in the last $n$ steps. If the leader changes at $p$ of all steps on average, the average strain is $np$. The strain is zero from some step onwards if and only if the leader stops changing.

**B.8 Treating every unit rightly on a partial view.** Say that $V$ *settles* $T$ when $V(u)=V(u')$ always implies $T(u)=T(u')$. A rule on the view $V$ is a map $f$ with $T(u)=f(V(u))$ for every unit $u$. Such a rule exists exactly when $V$ settles $T$. If there is a rule and $V(u)=V(u')$, then $T(u)=f(V(u))=f(V(u'))=T(u')$. Conversely, let $V$ settle $T$. For each thing $s$ that is seen, all units with $V(u)=s$ have one right treatment. Let $f(s)$ be that one. If a second view shows all that $V$ shows and more, it settles whatever $V$ settles.

**B.9 Accounts without end.** Add the accounts of all families over $t$ seasons. The exchanges cancel, so total use is at most the first holdings plus $t\sum_i\bar w_i$. Average use can therefore not exceed what work can bring in, and need has to have a measure. A family whose gains from the others average to nothing must in the same way cover its use by its own work. What has been used cannot have come from more than the stock $N$ and what was returned, so total use is at most $N$ plus the total returned, and the average rate of return must be at least the average rate of use. Nothing here requires the $g_i(t)$ to average to nothing. A family may gain for ever if it uses up what it gains and the others can bear the loss.

**B.10 A cycle with an open way out is left.** Suppose that from every place in a cycle the way out can be reached within $M$ moves with a chance of at least $\varepsilon>0$. The chance of being still inside after $kM$ moves is at most $(1-\varepsilon)^k$, which tends to zero.

**B.11 Order at every level.** Let a whole consist of units $u$. Some kinds belong to one unit and are altered by its changes only, and the others are shared. Let $C_u$ be the set of positive rates for the changes of $u$ that leave none of its own kinds diminished, and let $O_u$ be the set of net amounts of the shared kinds that it yields at such rates, a negative amount being a taking. Then there are positive rates for the whole that leave nothing diminished exactly when every $C_u$ is non-empty and an offer can be chosen from each $O_u$ so that together they leave no shared kind diminished. To choose rates for the whole is to choose rates for each unit. The condition on a unit's own kinds is the one that defines $C_u$, because no other unit alters them. The condition on a shared kind concerns only the sum of the offers.

**B.12 Joining in any order, and reaching.** *Joining.* The offers of a joined unit are the sums of its members' offers that leave undiminished whatever only its members share. When several units are joined step by step, each shared kind is tested once, as soon as all who share it are inside, and the test concerns only the sum of their offers. At the end the same sums have passed the same tests, whatever the order. So the order makes no difference, and the test of B.11 can be applied level by level. *Reaching.* Let one part have the changes $a\to s$ and $t\to b$, and another the change $s\to t$. From $a$ the first part reaches $s$ and no further. The second then reaches $t$. In the other order the second can do nothing with $a$. Neither way leads to $b$. Joined, the two parts reach it in three steps.

**B.13 Views that agree pair by pair.** Let each member have a set of possible states. For each link let it be laid down which states of its two members fit together, so that every state of either fits at least one state of the other. *Without a loop,* choose any state for one member and go outwards along the links. Each new member is linked to exactly one that has been settled already, and some state of it fits. So any state of any member is part of a choice that fits throughout. *With a loop* this can fail. Give each member two states. Let every link of the loop but one ask for equal states, and the last for unequal ones. Each link by itself can always be met. Going round once along the equal links brings back the state one started with, and the last link rejects it.

### On matter and life

**B.14 Finitely many arrangements.** Every unit has at least one particle. A situation with $N$ particles therefore has at most $N$ units, each of at most $N$ particles. A given number of particles can be divided into atoms and joined in finitely many ways. If only finitely many methods fit any one make-up, which is assumed here, there are finitely many such kinds and so finitely many situations.

**B.15 Nothing else is kept.** Let $f$ be a count on kinds with $f\cdot v_r=0$ for every change. Change 1 gives $f(1,1)=2f(e)$. By change 2 each further particle adds $f(e)$, and every atom $(c,p)$ is reached from $(1,1)$ by filling the centre first and the orbits after, so $f(c,p)=(c+p)f(e)$. Change 3 gives the excited atom the same value. By 7, 9 and 11 every molecule and compound has the sum of the values of its atoms. By 12, 14, 16 and 19 the first cell, the plants, the carriers of new methods and the residue have the value of what they are made from. So $f=f(e)\thinspace m$. Without changes 1 to 6 the same argument starts from the atoms: $f$ is settled by its values on the sorts of atom, and what is kept is the number of atoms of each sort and nothing else.

**B.16 If every change could be undone.** Allow negative amounts, and let two situations count as the same when they differ by changes that are done or undone, that is, set each $v_r$ equal to zero. The steps of B.15 show that every kind $k$ is then the same as $m(k)\thinspace e$. Since $m\cdot v_r=0$, situations with different numbers of particles stay apart. So a situation is known by its number of particles and by nothing else. Two units with the same number count as the same, whether or not they are alive and whatever method they carry.

**B.17 One proportion.** Let $u_1,\dots,u_j$ be the make-ups of the ingredients, each a vector that counts atoms by sort, and let $u\ne0$ be that of the compound. A way of making it is a set of whole numbers $(n_1,\dots,n_j;q)$ with $\sum_in_iu_i=q\thinspace u$. With negative entries allowed, the sum and the difference of two ways are ways too. Suppose that no $u_i$ is a combination of the others, fractions and negative amounts allowed. Then $q=0$ forces every $n_i=0$, so two ways with the same $q$ are equal, and the ways are matched one to one with the values that $q$ takes. These are whole numbers that contain the sum and the difference of any two of them, and so they are the multiples of one number. So all ways are multiples of one smallest way, and the proportion is the same in all of them. Conversely, let $\sum_iw_iu_i=0$ with some $w_i\ne0$, and suppose that some way uses every ingredient. Adding $(w;0)$ to a large enough multiple of that way gives a way with positive entries in another proportion.

**B.18 Mixture and compound.** If $x\ge a_r$ then $x+y\ge a_r$ for every $y$, so a change open in one part of a mixture is open in the whole. If $x=a_r$, and nothing that goes into $r$ also comes out of it, then after $r$ no unit of the ingredients is left, and every change that needs one of them is closed.

**B.19 One plane.** Write $k\to l$ when some change uses up $k$ and makes $l$. Downwards: every living kind leads to $\mathrm{Res}$ (19); $\mathrm{Res}$, molecules and compounds lead to atoms (8); each atom leads to its excited state (3), and this leads to $e$ (4, or 6 for the smallest). Upwards: $e$ leads to $(1,1)$ (1) and through it to every atom (2); atoms lead to every molecule and compound (7), hence to $\mathrm{Nou}$ and $\mathrm{Com}$; these lead to $\mathrm{Cell}$ (12 or 13) and to every plant (14); plants lead to their seeds and to $\mathrm{Res}$ (15). So every kind leads to $e$ and $e$ to every kind. Now strike out the return, and let $L(x)$ be the number of particles bound in living units and residue. Changes 12, 13 and 14 raise $L$, and the others leave it as it was. No change uses up a living kind or residue and makes a kind of matter, so none of these leads back to matter.

**B.20 A round through every change.** With the return, each change lies in some round. Changes 1 to 6 lie in the rounds 2, 3, 4 and 3, 5 and 1, 3, 6. The pairs 7 and 8, 9 and 10, and the two directions of 11 undo each other. Change 14 lies in the turn of §12.2, together with 15, 17, 19 and 20. Changes 12 and 13 close through 19, 20, 9 and 11, by which the two elements are made again. Change 16 closes through the death of the new carrier and the making of another cell. Change 18 undoes the first form of 17. Change 21 followed by the burning of coal in 9 has the same net effect as 20. Adding all these rounds together gives one that uses every change. Without the return there is no such round, because $L$ rises whenever 12, 13 or 14 happens and never falls.

**B.21 A round or a falling quantity.** Let $v_1,\dots,v_n$ be the net effects of finitely many changes. Exactly one of the following holds. Either (a) $\sum_rw_rv_r=0$ for some numbers $w_r\ge0$, not all zero, or (b) there is a quantity $\varphi$, a number for each kind, with $\varphi\cdot v_r<0$ for every $r$. Both cannot hold, since then $0=\varphi\cdot\sum_rw_rv_r=\sum_rw_r(\varphi\cdot v_r)<0$. Suppose (a) fails. Then zero is not among the weighted averages of the $v_r$. These form a closed and bounded set that contains the line between any two of its points, and it has a point $u\ne0$ nearest to zero. Every $v$ in the set satisfies $u\cdot v\ge u\cdot u>0$, because otherwise a small move from $u$ towards $v$ would come nearer to zero. So $\varphi=-u$ falls in every change. If the $v_r$ are whole-number vectors, the numbers $w_r$ in (a) can be taken whole as well.

**B.22 Matter can always be remade.** Let two situations consist of lone particles, atoms, molecules and compounds, and let each have $N$ particles in all. From the first, take every molecule and compound apart (8). Then take each atom apart one particle at a time by 3 and 4: from the centre while $p<c$, from the orbits when $p=c>1$, until it is $(1,1)$, and break that up by 3 and 6. What is left is $N$ lone particles. The second situation is reached from these by 1 and 2 for each of its atoms, by 3 for the excited ones, and by 7 for its molecules and compounds. If there are two sorts of particle, the same proof holds for situations that agree in both numbers.

**B.23 What can run empty.** Call a set $Z$ of kinds self-made when every change that yields a member of $Z$ needs a member of $Z$ to begin.

1. Once no unit of a self-made set is present, none ever will be. A change that can then happen needs no member of $Z$, so it yields none.
2. If 12 and 16 are struck out, the carriers of one method form a self-made set, because 13, 14 and 15 are the only changes that make them, and each needs one. By 19 every carrier can die, so the set can run empty.
3. Let changes 1 to 6 be struck out, and let $Z$ be self-made and contain an atom, molecule or compound. Then it contains some sort of atom $A$, because molecules and compounds are made from atoms by 7. Every molecule, every compound and the residue, if it contains $A$, yields $A$ by 8 and is therefore in $Z$. A living kind that contains $A$ yields residue that contains $A$ by 19, and so it is in $Z$ as well. Thus $Z$ holds every kind in which $A$ occurs. The number of atoms $A$ is kept, so $Z$ cannot run empty once there is any $A$. With changes 1 to 6 allowed, matter can be remade by B.22.
4. If 12 and 16 are both on the list, every self-made set contains an atom, molecule or compound, so by 3 none can run empty. For suppose that $Z$ contained none. If it contained the residue, it would contain a living kind by 19. If it contained a living kind, then 14, 15 and 16 would trace that carrier back to earlier ones and at last to the first cell, since the food that goes into 14 is not in $Z$. But 12 yields the first cell from the two elements alone, so one of them would have to be in $Z$.
5. If 12 is struck out and 16 is not, the same tracing back shows that a self-made set which can run empty contains the first cell.
6. If 16 is struck out and 12 is not, the carriers of a later method can run empty as in 2. The first cell cannot, because 12 makes it from the two elements alone.

**B.24 Balance.** Let the list be finite and let $S$ be a set of kinds in balance: there are rates $w_r>0$ for all changes that can happen within $S$, and no member of $S$ runs down. Let $y=\sum_rw_rv_r$. For a kind outside $S$ the entry of $y$ is not negative, because no change within $S$ uses it. For a kind in $S$ it is not negative by balance. But $m\cdot y=\sum_rw_r(m\cdot v_r)=0$ and every $m(k)$ is positive, so $y=0$. Hence nothing outside $S$ is made, which is law, and whatever is used up is made again, which is regulation. The changes within $S$ together form a round.

Now strike out the return. In a round $L$ must end where it began, so by B.19 none of the changes 12, 13 and 14 happens within $S$. If $S$ held a plant, 15 would be open and use it up, and only 14 could make it again. If $S$ held the first cell, 16 would be open and use it up, and only 12 or 13 could make it again. The same holds for a seed whose method can still change. A seed whose method cannot change takes part in growth alone, which is excluded. So no living unit in $S$ takes part in any change.

**B.25 The end of a lineage.** Let there be $x$ carriers, at most $N$, with births at rate $\lambda_x$, where $\lambda_N=0$, and deaths at rate $\mu_x>0$. From every $x$ there is a chance of at least some fixed size that the next $x$ events are all deaths, so by B.10 the lineage ends with certainty. Let $T_x$ be the average time until then and $D_x=T_x-T_{x-1}$. From $(\lambda_x+\mu_x)T_x=1+\lambda_xT_{x+1}+\mu_xT_{x-1}$ it follows that $\mu_xD_x=1+\lambda_xD_{x+1}$, with $\mu_ND_N=1$. This gives every $D_x$ from the top down, and $T_x=D_1+\dots+D_x$. The table in §13.1 has $\mu_x=x$, $\lambda_x=2x(1-x/N)$ and starts at $x=N/2$.

**B.26 The living share.** Let $l$ be the living share and $N-l$ the free food, with growth $g\thinspace l\thinspace(N-l)$ and decay $d\thinspace l$. Then $l$ changes at the rate $l\thinspace(g(N-l)-d)$. If $N>d/g$, this is positive below $N-d/g$ and negative above it, so $l$ settles there from every start above zero, and free food settles at $d/g$ whatever the stock. If $N\le d/g$, it is negative for all $l>0$, and $l$ falls to zero. For two methods on one food, $(\ln l_1)/g_1-(\ln l_2)/g_2$ changes at the constant rate $d_2/g_2-d_1/g_1$. If this rate is positive, then, since $l_1$ never exceeds $N$, $\ln l_2$ falls without limit and $l_2$ goes to zero.

**B.27 One-way exchange stops.** Let $\bar n$ be the size at which an atom is neither hungry nor overfull, and let $\delta=\sum_i|n_i-\bar n|$ over all atoms. If a particle passes from an atom above $\bar n$ to one below it, $\delta$ falls by 2. So at most $\delta/2$ such exchanges can happen.

### On exchange and value

**B.28 What even exchange keeps.** Let $f(a,i)$ be a count on goods and holders that no even exchange alters. If $i$ gives $s$ and gets $t$, the count changes by $\sum_a(t_a-s_a)\bigl(f(a,i)-f(a,j)\bigr)$. This is nothing for all $s,t\ge0$ with $v\cdot s=v\cdot t$, so $f(\cdot,i)-f(\cdot,j)$ is at right angles to every column that $v$ is at right angles to, and is therefore a multiple of $v$. Taking $j=1$ gives $f(a,i)=g(a)+c_iv_a$ with $c_1=0$. The first part counts the amounts of the goods, the second the values that the families hold. There are $k+n-1$ independent counts of this kind, since the total value is counted by both parts.

**B.29 What it can reach.** Write $x_{ai}=v_ah_{ai}$ for the value of good $a$ held by $i$. Even exchanges keep the sum of every row and of every column of this table. As long as there is something in the first row outside the first cell, say in column $j$, and something in the first column outside the first cell, say in row $a$, move $\theta=\min(x_{1j},x_{a1})$: add it to the cells $(1,1)$ and $(a,j)$ and take it from $(1,j)$ and $(a,1)$. This is an even exchange between families $1$ and $j$. It empties one of the two cells and fills no other cell of the first row or column again. After fewer than $k+n$ such moves the first row or the first column has nothing outside the first cell. Strike it out and go on with the smaller table. The table reached at the end depends only on the sums. Each move can be undone by an even exchange, so any two tables with the same sums can be turned into each other. The net effects are the tables with all row sums and column sums equal to nothing, and these have $(k-1)(n-1)$ independent directions.

**B.30 Every need can be met.** Let $\sum_id_i\le\sum_ih_i$ good by good, and $v\cdot d_i\le v\cdot h_i$ for every family. What is over, $\sum_i(h_i-d_i)$, has the value $\sum_i(v\cdot h_i-v\cdot d_i)$. By the corner rule of B.29 there is a table that shares it out so that family $i$ gets the value $v\cdot h_i-v\cdot d_i$. Give each family $d_i$ and its part of what is over. This sharing has the same amounts and the same family values as the first, so by B.29 even exchanges lead to it.

**B.31 Gains cancel.** Let $u$ be any measure of value, a row of numbers. If $i$ gives $s$ and gets $t$, it gains $u\cdot(t-s)$ and the other side gains $u\cdot(s-t)$. The two add up to nothing, and so do the gains of all families over any run of exchanges.

**B.32 The measure from making.** Three statements are equivalent: (i) $v=vA+\ell$ has a solution with no negative entry; (ii) there is a plan $y\ge0$ with $y-Ay>0$ in every good, so that the village can replace what it uses up and have some of every good over; (iii) the powers $A^p$ tend to 0. From (i), $v\ge\ell>0$ and $vA=v-\ell\le\theta v$ for some $\theta<1$, so $vA^p\le\theta^pv$ and (iii) follows. From (iii), $\sum_pA^p$ converges, and $y=\sum_pA^p\mathbf 1$ gives $y-Ay=\mathbf 1$, which is (ii). From (ii), $y>0$ and $Ay\le\theta y$ for some $\theta<1$, so (iii) follows. From (iii), $v=\sum_p\ell A^p$ solves (i), and putting $v=vA+\ell$ into itself again and again shows that it is the only solution. The terms of the sum are the days now, the days in what was used up, the days in what that used up, and so on. For any plan $y$, $v\cdot(y-Ay)=(v-vA)\cdot y=\ell\cdot y$: what is over after replacement is worth the days worked.
*Nature's price.* Look for numbers $v$ for the goods, $\lambda$ for a day and $\nu_z$ for each material such that every making keeps the total: $v=vA+\lambda\ell+\nu E$. For every choice of $\lambda$ and of the $\nu_z$ there is exactly one $v$. Making therefore keeps one measure for labour and one more for each material that has a price. With $\nu=0$ only multiples of the labour value are left.
*Goods made together.* If one making gives two goods, it yields one equation for two values, so that only their sum is fixed. If there are two such makings, the equations may fix both values and give one of them a negative number.

**B.33 Whose day counts.** Let a day of family $i$ count $c_i$. If $i$ and $j$ make good $b$ with the same goods used up, in $\ell_b^i$ and $\ell_b^j$ days, one value for $b$ requires $c_i\ell_b^i=c_j\ell_b^j$. Equal times give equal weights. Chains of shared goods carry this along, so there is one free scale for each group of makers that such chains join. If $i$ and $j$ share two goods, the two equations agree only if $\ell_b^i/\ell_b^j$ is the same for both. If each family's own day is to count 1 as well, the shared goods must take both the same time.

**B.34 Two tests.** Let $p$ be any row of positive prices and let the rate be $p_a/p_b$. Round a loop $a\to b\to\dots\to a$ the rates multiply to 1, whatever $p$ is. Now take $\ell_b$ days spent on one unit of $b$. After replacing what was used up they bring in $p_b-(pA)_b$. A day brings in the same amount $w$ in every good exactly when $p-pA=w\ell$, that is, when $p=wv$. If the one who works is paid less than $w$ for the day, the rest goes to someone else, and no rate shows it.

**B.35 Mark-ups.** Putting $\pi=(\pi A+\ell)D$ into itself gives $\pi=\sum_p\ell D(AD)^p$, where such prices exist at all. Since $D$ has no diagonal entry below 1, $\pi\ge\sum_p\ell A^p=v$. So $\pi_b=(1+r_b)\bigl((\pi A)_b+\ell_b\bigr)\ge(1+r_b)v_b$, and a day's pay buys $v_b/\pi_b\le1/(1+r_b)$ of a day's labour. When every mark-up is above zero, equality holds only for goods that use up no made good. With one mark-up $r$ for all, $\pi=\sum_p(1+r)^{p+1}\ell A^p$, so a day that was worked $p$ makings back is charged $p+1$ times. All goods are raised in one proportion, $\pi=\gamma v$, only if $vA$ is a multiple of $\ell$, which says that every good holds past and present labour in the same proportion. By B.32, applied to $(1+r)A$, a consistent list exists exactly as long as the powers of $(1+r)A$ tend to 0. In the worked village these powers behave like those of $(1+r)/10$, so every $r$ below 9 will do.

**B.36 Which method wins.** Let good $b$ have a new method with $vA'_b+\ell'_b<v_b$, where $A'_b$ is its column of goods used up, and let $A'$, $\ell'$ be the tables with this method in place of the old one. Then $v\ge vA'+\ell'$. Putting this into itself gives $v\ge\sum_p\ell'A'^p=v'$, and $v'_b=v'A'_b+\ell'_b\le vA'_b+\ell'_b<v_b$. No value rises and one falls, so no choice of methods ever comes back. There are finitely many choices, and the search ends. Suppose that it can end at $v^\circ$ and at $w^\circ$. At $v^\circ$ no method is cheaper, and in particular none of those used at $w^\circ$, so $v^\circ\le v^\circ A_w+\ell_w$ and therefore $v^\circ\le w^\circ$. The same holds the other way round, so the two are equal. The need of the village appears nowhere in this. The result is the simplest case of Samuelson's theorem in the paper by Bergstrom.

**B.37 Even only on average.** Let the holdings $h_i(t)\ge0$ have the fixed sum $V$. At each meeting two families stake an amount that passes either way with equal chance. Each $h_i$ is then a fair game that stays between 0 and $V$, and such a game converges with probability 1. If the stake is always at least a fixed share of the smaller holding, and every two families go on meeting, the smaller of $h_i$ and $h_j$ must tend to 0 for every pair. At most one holding is then left, and it is $V$. Since the average of $h_i(t)$ never changes, family $i$ is the one with the chance $h_i(0)/V$.

**B.38 Something over.** To have $d$ left after replacement the village has to make $y=\sum_pA^pd$, and this takes $\ell\cdot y=v\cdot d$ days. It can cover the need $d$ in $L$ days exactly when $v\cdot d\le L$, with something over when the sign is $<$. For the family, $L_i-v\cdot d_i$ contains nothing of any other family but the common values. Now let $c$ be the column of goods that renew one day's work. One round of making and living uses up $A+c\thinspace\ell$ for each unit made. By the reasoning of B.32 it leaves something over of every good exactly when the powers of $A+c\thinspace\ell$ tend to 0. If $v\cdot c<1$, then $v(A+c\thinspace\ell)=v-\ell+(v\cdot c)\thinspace\ell\le\theta v$ for some $\theta<1$, and they do. If $v\cdot c\ge1$, then $v(A+c\thinspace\ell)\ge v$, and they do not.

**B.39 Benefit without profit.** Family 1 makes two goods in $\alpha_1$ and $\beta_1$ days, family 2 in $\alpha_2$ and $\beta_2$. Family 1 gives $x$ of the first good for $y$ of the second. It saves $\beta_1y-\alpha_1x$ days, and family 2 saves $\alpha_2x-\beta_2y$. *A day for a day* means $\alpha_1x=\beta_2y$, and both then save exactly when $\beta_2<\beta_1$ and $\alpha_1<\alpha_2$. *At common values* $v_1x=v_2y$, both save exactly when $\alpha_1/\beta_1<v_1/v_2<\alpha_2/\beta_2$. If $v_1=w_1\alpha_1+w_2\alpha_2$ and $v_2=w_1\beta_1+w_2\beta_2$ with the same positive weights, $v_1/v_2$ lies strictly between $\alpha_1/\beta_1$ and $\alpha_2/\beta_2$ whenever these differ, so one direction of exchange always helps both. The same holds for the rule for wheat, when the families divide their days between the two goods alike. With equal weights the difference of the two savings is $(\beta_1+\beta_2)y-(\alpha_1+\alpha_2)x=2(v_2y-v_1x)=0$, so they are equal.

**B.40 Margin and store.** Let the results of the years, $X_1,X_2,\dots$, be independent and alike, bounded, and negative with some chance, and let the store be $u+X_1+\dots+X_t$. *No margin.* Let the average of $X$ be at most 0. Stop the store when it first falls below nothing. What results does not rise on average and is bounded below, so it converges with probability 1. A store that never ran out would have to converge without stopping, but its yearly steps do not tend to 0. So it runs out with probability 1. *With a margin.* Let the average of $X$ be above 0. The average of $e^{-sX}$, as a function of $s$, is 1 at $s=0$, falls at first, is convex, and grows without bound because $X$ is sometimes negative. There is therefore exactly one $\kappa>0$ at which it is 1 again. Then $e^{-\kappa(X_1+\dots+X_t)}$ is a fair game that starts at 1. When the store first falls below nothing, this game stands above $e^{\kappa u}$. Since the average of the game at that moment is at most 1, the chance that this ever happens is at most $e^{-\kappa u}$. *A common store.* For several families with independent results the average of $e^{-\kappa(X+X'+\dots)}$ is also 1, with the same $\kappa$, so the bound for a common store $u$ is the same. If all families have the same result every year, $\kappa$ is divided by their number. In the example of §18.7 the result is $+62.2$ days with chance 0.9 and $-160$ with chance 0.1, $\kappa$ is 0.0104, and $e^{-\kappa u}$ falls to 0.01 at $u=442$.

**B.41 The middle point.** Let grower $i$ work $L_i$ days and harvest $Q_i$. At the value $v$ the grower is credited with $vQ_i$. The differences $vQ_i-L_i$ add up to nothing exactly when $v=\sum L_i/\sum Q_i$. If all work the same number of days, this is that number divided by the mean harvest. Any other middle $M$ credits all together with $\bar Q/M$ times the days worked, where $\bar Q$ is the mean. The mean of the days per sack is never below the days per mean sack, and is above it unless all harvests are equal. If a harvest is the sum of a part due to the field and a part due to the grower, and every grower works every field once, the field parts add up to the same for all.

**B.42 When work gets easier.** That no value rises is B.36. If the store holds $H$ and its claims were entered at $v$, they exceed the goods by $(v-v')\cdot H\ge0$ after the revision. For the second stage of §19.4, let $p$ be the prices in currency and $w$ a day's pay. The rates $(p_a/w)/(p_b/w)$ and $p_a/p_b$ are the same.

**B.43 The earth's account.** To have $d$ left over, the village makes $y=\sum_pA^pd$ and draws $Ey=\epsilon d$ from the earth, where $\epsilon=\sum_pEA^p$. The entry $\epsilon_{za}$ is the material $z$ behind one unit of good $a$, just as $v_a$ is the labour behind it. The condition that $\epsilon_z\cdot d$ is at most what forms again contains neither $\ell$ nor $L$, and $v\cdot d\le L$ does not contain $E$.

**B.44 What the books cannot tell apart.** Let $V$ be the view that shows, for every passage of goods, only the changes in the two holdings. A gift and a taking of the same goods have the same $V$. A rule on the books is a map $f$ applied to $V$, and so it treats the two alike. The right treatment $T$ differs, so no $f$ gives $T=f(V)$. In the terms of B.8, $V$ does not settle $T$.

### On *jeevan*

**B.45 What is kept.** Give every kind a number $f$ in such a way that no change alters the total. For particles, atoms, molecules, cells and plants, $f$ is a multiple $\lambda m$ of the particle count (B.15). Bodies are made from these and fall back into them, so the same holds for $B$ and $\bar B$. Put $f(\hat B)=\lambda m(B)+\beta$. Joining gives $f(\hat J_q)=f(J_q)-\beta$, with one $\beta$ for all bodies that the same *jeevan* can join. Changes of condition make $f(J_q)=\mu$ the same for all $q$ that they connect. So $f$ has three free numbers: $\lambda$ for particles of matter, $\mu$ for *jeevans*, and $\beta$ for living bodies less joined *jeevans*. Completion adds $\mu=\lambda n^\ast$ and leaves two. The number of *jeevans* rises by one at completion and is altered by no other change. Each completion takes $n^\ast$ particles out of matter, so a stock of $M$ allows at most $M/n^\ast$ of them.

**B.46 The width of the step.** Let the atom $(c,p)$ keep the rule $1\le p\le c$, and let the complete atom be $(1,o)$. At least $c-1$ particles leave the centre. If $t\le c-1$ of them go into orbit, another $|o-p-t|$ have to come in or leave, so $c-1+|o-p-t|$ particles change place. Since $p+t\le2c-1$, there are two cases. If $2c-1\le o$, the sum is at least $c-1+o-(2c-1)=o-c\ge(o-1)/2$. If $2c-1>o$, it is at least $c-1>(o-1)/2$. The least whole number that this allows is $\lceil(o-1)/2\rceil$. For odd $o$ it is reached from $c=p=(o+1)/2$, with no particle coming in or leaving. For even $o$ it is reached from $c=p=o/2$, which is one particle short, from $c=o/2+1$, $p=o/2$, which has the right number, and from $c=p=o/2+1$, which has one too many. For $o\ge4$ it is at least 2.

**B.47 Planes.** Let $k\to l$ mean that some change puts particles of a unit of kind $k$ into a unit of kind $l$. In changes 2 to 7 body and *jeevan* stay two units and no particle passes between them, so from a kind $J$ arrows lead only to kinds $J$. Completion gives an arrow from matter to $J_{q_0}$. No kind of matter or body therefore shares a plane with a *jeevan*. Matter, plants and bodies all lead to one another through the remains, and form one plane. Among the $J$ the arrows are the changes of condition, so the planes are the classes of conditions that lead to one another. With the steps of the glossary, animal to deluded and back, deluded to discerning, discerning to deific and back, deific to divine, there are three. Now let $k\to l$ mean only that a change uses up $k$ and makes $l$. Then $\hat J_q\to\bar B$ by parting, $\bar B$ leads to matter, and matter to $J_{q_0}$, from which every condition can be reached. All planes fall into one.

**B.48 Striking out *jeevan*.** In a course of changes from 3, 4 and $A_B$, change 3 alters no kind but the $J$, and change 4 has $\hat J_q$ on both sides. Strike out every change 3, and $\hat J_q$ from every change 4. What is left is a course of changes from $A_B$ and $O_B$. Each can take place when its turn comes, because the other units are the same, and every quantity that the changes of the list balance is balanced. Conversely, let $u_1,\dots,u_T$ be any course of waiting changes that the list allows. Take the conditions $0,1,\dots,T$, let every signal lead from $t$ to $t+1$, and let $u_{t+1}$ be opened in the condition $t$. This *jeevan* brings the course about.

**B.49 What a body lets show.** Let $S_B\subseteq S_{B'}$ and $O_B\subseteq O_{B'}$, with the same rules for receiving and opening. Two conditions can be told apart in $B$ if after some list of signals from $S_B$ they open some $u\in O_B$ differently. The same list and the same $u$ are available in $B'$.

**B.50 What can be forced.** Let someone who always knows the condition choose the signals, and let $F$ be the set of conditions from which the goal $g$ is then reached whatever the learner does. $F$ is the least set that contains $g$ and every $q$ for which some $s$ has $\delta(q,s)\subseteq F$. If each $\delta(q,s)$ has a single member, $F$ consists of all conditions from which $g$ can be reached at all. If $q\in\delta(q,s)$ always, a condition $q\neq g$ could enter $F$ only if it were in $F$ already, so $F=\lbrace g\rbrace$.

**B.51 A signal that never changes.** Let one part of the signal always have the value $s^\ast$. The next conditions are $\delta(q,(s,s^\ast))$, which depend on $q$ and $s$ alone, and the same holds for opening. A *jeevan* with the rules $\delta^\ast(q,s)=\delta(q,(s,s^\ast))$ and $\gamma^\ast(q,s)=\gamma(q,(s,s^\ast))$ that receives $s$ alone therefore runs the same course. A signal with one possible value has probability 1, and its information is $-\log1=0$.

**B.52 How many conditions.** Let a conduct be given, that is, for every list of signals what is opened after it. Call two lists alike if they are followed by the same openings, whatever signals come later. In any machine with this conduct, two lists that lead to the same condition are alike, so it has at least as many conditions as there are classes of like lists. The classes themselves form a machine with this conduct, if adding a signal to a list leads from its class to the class of the longer list. The least number is therefore the number of classes. Only signals and openings enter the argument, so nothing in the conduct shows where the conditions are kept.

**B.53 What can be found from outside.** Let $x$ be the whole state of body and surroundings, and let $p(x'\mid x,q)$ be the chance that $x'$ comes next when the condition is $q$. *(i)* Suppose that for every $x$ this chance is the same for all conditions that can go with $x$. Then the chance of $x'$, given the whole past, depends on $x$ alone. A body with that law and no *jeevan* gives the same courses. This covers three things: a condition that always stays the first one, $q_0$, a condition that is also written in $x$, and openings that alter no chances. *(ii)* Suppose that the condition follows from the signals received, and that some $x$ can go with two conditions $q$ and $r$ for which the chances differ. Each of the two arises at the end of some past. These two pasts end in the same $x$ and are followed by different chances. *(iii)* If the condition is drawn afresh at every step with chances $\pi(q)$, the chance of $x'$ is $\sum_q\pi(q)\thinspace p(x'\mid x,q)$, which again depends on $x$ alone.

**B.54 Blind and chosen.** Let $G$ be the good situations and $U$ the acts that are open. For a subset $W$ of $G$ and an act $u$, say that $u$ holds $W$ at $x$ if every situation that can follow $x$ under $u$ is in $W$. Let $W^\circ(U)$ be the largest $W$ that all acts in $U$ hold at each of its members, $W(U)$ the largest that some act in $U$ holds at each of its members, and $W_f$ the largest that the rule $f$ holds, where $f$ picks an act of $U$ for each view $V(x)$. Such largest sets exist, because the union of two sets with the property has it too. Then $W^\circ(U)\subseteq W_f\subseteq W(U)$, since the act that $f$ picks is one of $U$. If $U\subseteq U'$, then $W^\circ(U')\subseteq W^\circ(U)$ and $W(U)\subseteq W(U')$. If $V$ can be read off from a finer view $V'$, every rule on $V$ is also a rule on $V'$, so the best on $V'$ keeps at least as much. On the full view some rule keeps all of $W(U)$, namely one that always picks an act which holds it. For the last statement of §25.2, let $V=g(V')$. If $f(V(x))$ says whether $u$ is right in $x$, then $f(g(V'(x)))$ says it too, so $\mathrm{Right}(V)\subseteq\mathrm{Right}(V')$.

**B.55 The lead that never changes.** Let $n$ members follow the leader. By B.7 the strain at any moment is the number of changes of the lead in the last $n$ steps. Let a lead be judged as soon as it has led for $n$ steps and at every step after that. It is given up if there is strain, and kept if there is none. A lead that goes on changing brings strain sooner or later and is given up. For the lead that never changes, the last change lies at its start, and this has left the last $n$ steps when the lead is first judged. There is no strain then or later, so it is kept for good. If at each giving up it is the next to be tried with a chance of at least $\varepsilon>0$, the chance that it has not been tried after $k$ leads is at most $(1-\varepsilon)^k$, which tends to 0. If leads are judged earlier, the change at the start is still among the last $n$ steps, and the lead that never changes is given up like the others.

### On the person, society and the whole

**B.56 Who leads.** By the definition of $\ell$ each of the faculties $0,\dots,\ell-1$ follows the next one in, and faculty $\ell$ follows none further in. By B.7 the state of *mun* repeats that of faculty $\ell$ after $\ell$ steps, so conduct is steady from some time on exactly when faculty $\ell$ stops changing. If the joints close one after another from the outside, the possible patterns are $\ell=0,1,2,3,4$. Value $j$ first shows at joint $j$, where faculty $j$ leads (MVD, pp. 282–284), and it is clear in the light of faculty $j+1$ (PS, p. 88). The grades give it to those with $\ell\ge j+1$ (MVD, pp. 160, 278–279), that is, once joint $j+1$ is closed as well, where faculty $j$ follows. Now count the bonds of hope, thought and desire and ego as the open joints 1 to 4. Justice releases the first two, *dharma* the third, and enlightenment of the self the fourth (MVD, pp. 139, 279). For value $j$ this again closes the joints up to $j+1$. So all these passages give faculty $j$ the same two roles.

**B.57 Two people.** Person $i$ acts and judges rightly in every situation when $f_i(V_i(x))=T_i(x)$ and $e_i(V_i(x))=T_j(x)$ for all $x$. By B.8, with situations in place of units, such rules exist exactly when $V_i$ settles both $T_i$ and $T_j$. The same holds for $j$. If both do so, then $f_j(V_j(x))=T_j(x)=e_i(V_i(x))$, so what comes is what was expected, on both sides. Conversely, let the two act in any ways whatever, and let each expect what the other does. Then both are content in every situation, whatever $T_i$ and $T_j$ are. If a part $s$ of the people see enough and two of them meet at random, both see enough with chance $s^2$, and ten people drawn at random all do with chance $s^{10}$.

**B.58 A record of right acts.** Let each act be right with the same chance $\theta$. *(i)* Suppose that $F$ gives no weight to $\theta=1$. For $\theta<1$ the chance that the next $N$ acts are all right is $\theta^N$, which tends to 0. So the chance that all later acts are right is 0 after any record. The next act is right with chance $\int\theta^{n+1}dF/\int\theta^n\thinspace dF$ after $n$ right ones. For the even spread this is $(n+1)/(n+2)$, and for the next $N$ acts together it is $(n+1)/(n+N+1)$. *(ii)* Let a chance $\pi>0$ be granted to $\theta=1$, and let the rest go to $F$. After $n$ right acts the chance of $\theta=1$ is $\pi/\bigl(\pi+(1-\pi)\int\theta^n\thinspace dF\bigr)$. The integral tends to 0, so this tends to 1. For the even spread the integral is $1/(n+1)$. A single wrong act makes the chance of $\theta=1$ zero.

**B.59 Watchers.** Let each person be watched by one other or by nobody. Go from a person to their watcher, and on from there. There are finitely many people, so the walk either stops at someone unwatched or comes back to someone already passed. If all watch all, there are $n(n-1)$ watchings. One watcher for every ten people, one for every ten of these, and so on, make $n\thinspace(\frac1{10}+\frac1{100}+\dots)=\frac n9$ at most.

**B.60 One pass up, one pass down.** Let every $y_p$ have finitely many possible values. Going up, let $P_c$ be the set of those values of the delegate of $c$ that occur in some joint value from $A_c$ in which every member who is the delegate of a council $c'$ below has a value in $P_{c'}$. Then $v\in P_c$ exactly when $c$ and all councils below it can be settled together with the delegate at $v$. This is clear for the lowest councils. If it holds for the councils just below $c$, it holds for $c$, because the parts below different members have nobody in common. So a settlement for all exists exactly when the top council has a joint value in which each member who is the delegate of a council $c'$ has a value in $P_{c'}$. Going down, each council fills in values that go with that of its delegate, and there are such values by what was just shown. If every $A_c$ contains, for each value of its delegate, some joint value with it, then every $P_c$ contains all values, and a settlement exists as soon as the top council has one for itself. *A ring.* Let the pairs $\lbrace1,2\rbrace$, $\lbrace2,3\rbrace$ and $\lbrace3,1\rbrace$ form three groups with two values to choose from. Let the first two groups allow only equal values and the third only different ones. Each group can be settled for either value of either member, and no choice settles all three.

**B.61 The load.** Let $q$ be the load of a family, and let every council settle a part $r$ of what reaches it. A council then has $10(1-r)$ times the load of a council of the tier below, so the load at tier $k$ is $q\thinspace[10(1-r)]^{k-1}$. It is the same at every tier exactly when $r=\frac9{10}$. Matters that first arise at a higher tier are left out.

**B.62 Choice by tens.** Let $p$ be the part of those who live with resolution, and let the tens be drawn at random. If a ten chooses such a person whenever it has one, their part among the chosen is $1-(1-p)^{10}$. For $0<p<1$ this is larger than $p$, and repeated choosing takes every $p>0$ to 1. If a ten does so only when they are the majority, with an even chance when they are half, their part among the chosen is $\sum_{k\ge6}\binom{10}k p^k(1-p)^{10-k}+\frac12\binom{10}5p^5(1-p)^5$. This is also the chance that at least five of nine people drawn at random are such people. Its slope is $9\binom84p^4(1-p)^4$, which rises up to $p=\frac12$ and falls after it. Since the curve passes through 0, $\frac12$ and 1 at these same values of $p$, it runs below the diagonal before $\frac12$ and above it afterwards. Repeated choosing therefore takes every $p$ below $\frac12$ to 0 and every $p$ above it to 1. Both maps take 0 to 0.

**B.63 Camps.** *(i)* To have the same mark is an equivalence. The people therefore fall into as many camps as marks occur, and into one exactly when all have the same. *(ii)* Let any two people be friends or foes. If friends of friends are friends, then to be friends or the same person is an equivalence, with friends inside each class and foes between the classes. If foes of foes are friends as well, there cannot be three classes, since one member from each would be three people of whom every two are foes. There is one class exactly when nobody is a foe.

**B.64 Loops.** Suppose that there are members $s_i$ of $G$ with $g_{ij}=s_is_j^{-1}$. Round any loop $i_1,i_2,\dots,i_k,i_1$ the product is $s_{i_1}s_{i_2}^{-1}\thinspace s_{i_2}s_{i_3}^{-1}\cdots s_{i_k}s_{i_1}^{-1}=1$. Conversely, let the product round every loop be 1. In each connected part pick a person 0, and let $s_i$ be the product of the translations along a path from $i$ to 0. Two such paths make up a loop, so $s_i$ does not depend on the path. To go from $i$ to $j$ and on to 0 is one such path, so $s_i=g_{ij}s_j$. Here $s_i$ is the way in which $i$ sees what all have in common. The $s_i$ are fixed up to one common change $s_i\mapsto s_ig$, so the test does not show what the common thing is. In a tree there are no loops, and every choice of translations passes. With the positive numbers for $G$ this is B.4. With $G=\lbrace1,-1\rbrace$ for friend and foe, the two values of $s_i$ are two camps. If all of $n$ people deal with one another, there are $\frac12n(n-1)$ pairs. A tree takes up $n-1$ of them, and each of the remaining $\frac12(n-1)(n-2)$ closes a loop of its own.

**B.65 Relations that may be left.** Suppose that whenever one side is not content the relation is left with a chance of at least $\varepsilon>0$. After $k$ such times it is still there with a chance of at most $(1-\varepsilon)^k$. The chance that it lasts for good while discontent comes back again and again is therefore 0. This is B.10 for a single relation.

**B.66 From one generation to the next.** Let a family have $n$ young people in every generation. If $k$ of one generation understand, let each member of the next come to it with chance $1-e^{-\mu k/n}$, independently of the others, where $\mu$ is the number that each would bring on average if nobody were reached twice. From any $k$, nobody in the next generation comes to it with chance $e^{-\mu k}\ge e^{-\mu n}$. By B.10 this happens sooner or later, and then $k$ stays 0. *Across families.* Let a part $c$ of the teaching go to other families in a large society, and let $M$ be the average number of people who ever understand in a family that begins with one, when its own teaching is $(1-c)\mu$. One beginning then causes $c\thinspace\mu\thinspace M$ new ones, and the tradition can keep itself up exactly when this is more than 1. *Where all teach all.* A part $\sigma$ who understand is followed by $1-e^{-\mu\sigma}$. Above 0 this has a resting point exactly when $\mu>1$, namely 0.58, 0.80 and 0.94 for $\mu=1.5$, 2 and 3. A tradition begun by $k$ people is lost with chance $q^k$, where $q$ is the smallest solution of $q=e^{-\mu(1-q)}$. *Two examples.* If two are needed, $\sigma$ is followed by $1-e^{-\mu\sigma}(1+\mu\sigma)$. This is less than $\frac12\mu^2\sigma^2$, hence less than $\sigma$ once $\sigma$ is small enough, so a thin start dies out.

**B.67 Nature's share.** Let a part $s$ of the people each return $g$ more than they use, and let each of the others use $d$ and return nothing. Nothing runs down exactly when $sg\ge(1-s)d$, that is, when $s\ge d/(d+g)$. As $d$ grows without limit, this tends to 1.

**B.68 The joined list.** Balance asks for rates at which no kind is diminished (A.1). Weighted by the particles in a unit of each kind, the net amounts of all kinds add up to 0. If none is negative, all are 0 for the kinds that have particles. The net amounts of $\mathsf R$ and $\mathsf r$ add up to 0 as well, so they are also 0. Let $d$, $t$ and $u$ be the rates of deaths, of tiring and of children's needs, all above 0, and let $h$ be the rate of health. There are then as many births and as many educations as deaths. Goods are used by health, births, educations and children, so production has the rate $(h+2d+u)/y$. Used goods come from health and children, so giving back has the rate $(h+u)/y$. Rested people come from health and education and go into production, giving back and tiring:
$$h+d=\frac{h+2d+u}y+\frac{h+u}y+t,\quad\text{that is,}\quad h\Bigl(1-\frac2y\Bigr)=\frac{2(u+d)}y+t-d.$$
If $y\le2$, the left side is at most 0 and the right side at least $u+t>0$, so there is no balance. If $y>2$, take any $u,d>0$ and $t\ge d$. Then $h>0$, and all other rates follow, with breeding equal to dying, rotting taking up all the used matter that nature gets, and growth all the soil that rotting and giving back make. One good renews a day's work and takes $1/y$ of a day to make and $1/y$ to give back, so in the terms of B.38 $v\cdot c=2/y$. If the accounts of the soil are left aside and nothing is given back, the same reckoning yields $y>1$. *Left out one at a time.* In balance production, giving back, birth and education have the rates above, which are not 0, exchange has $h+2d+u$, and justice has that of falling out. Without health, $h=0$ and $d\thinspace(1-\frac2y)=t+\frac{2u}y$, which can be met for $y>2$. The rate of deaths is then that of production, giving back and tiring together, so everyone who tires dies.

## Appendix C. Checks by program

Five small programs test what can be tested by machine, 242 checks in all, and every one of them passes. Small cases were searched exhaustively and larger ones sampled at random. A check on small cases supports a general statement but does not prove it; the proofs are in Appendix B. The sizes and rates in the worked examples are made up, because the texts give none.

The programs need Python with numpy, scipy, networkx and sympy. [run-all.py](checks/run-all.py) runs the five side by side in less than half a minute. The PDF of this book is printed by [make-pdf.py](make-pdf.py), which uses the tools that the repository has for its studies.

### C.1 The base

[base.py](checks/base.py): 74 checks, about twenty seconds.

| Checks in the script | What was tested | Used in |
|---|---|---|
| 1, 1b, 2, 14, 14b | Groups tried on three things and on the 122 activities; the rule for effort, motion and result | §3.2 |
| 3, 15 | Which parts of a small process could be undone; resets on two, three and four states | §3.2, B.1 |
| 4, 5, 6 | All directed networks on four points; 624 random networks with a finite stock | §9.5, B.3 |
| 7, 7b, 7c, 7d | Atoms that gain and lose particles one at a time | §9.5 |
| 8, 8b, 8c, 8d, 9 | Exchange rates in random trading networks; five things in a line and three in a loop | §§17.4, 27.1, B.4 |
| 10, 11, 16 | A small network of the four orders, without and with a return, and with a part that only decides | §§9.2, 23.1 |
| 12 | The same network with and without a return from completeness | §9.5 |
| 13 | What a correspondence between two models carries over | §7 |
| 17 | A controlled gate | §26.1, B.5 |
| 18 | Balanced and driven rings | §12.4 |
| 19 | Arrival at completeness under the three statements about the nucleus and orbits | §§21.4, 37.2 |
| 2b | The shell sizes 2, 8, 18, 32 | §35.3 |
| 20, 20b, 20c | Strain in a line of five followers, for every course of the leader over two and three states and for random courses | §28.1, B.7 |
| 21, 21b, 21c | Four joints that close in order; matching them to the four sizes of living: self, family, society, nature | §27.1 |
| 22, 22b, 22c | Every view and every right treatment of up to five units | §28.2, B.8 |
| 23, 24 | Two people alike in all but one change; law, regulation and balance in the small network | §§9.1, 9.2, 28.2 |
| 25, 27, 27b, 27c, 27d | Right action from knowledge of the whole and of oneself; what names, signs and lists of cases leave open | §§23.7, 28.3 |
| 26 | A pull and a push that settle one distance | §26.3 |
| 28, 28b, 28c, 28d | A network in which people are born without knowledge, with signs, study and exploration | §§23.7, 31.5 |
| 29, 29b | Knowledge passed on from person to person, by formula and by simulation | §§32.1, 32.3 |
| 30, 30b, 30c | A society of four families over 20,000 seasons, in all 16 combinations of four conditions | §31.3, B.9 |
| 31 | Building in stages, by formula and by simulation | §9.4 |
| 32, 32b, 32c, 33 | Which lasting wholes contain knowers; how long a unit stays in a cycle with a way out | §§34.3, 9.5, B.10 |
| 34, 34b | 1,200 random wholes of three levels, tested directly and level by level | §34.1, B.11 |
| 35 | 400 random lists: courses end to end, and beside other things | §5.2, B.2 |
| 36, 37 | 500 random wholes of three units, joined in each of the three orders; what is reached to and fro | §5.2, B.12 |
| 38, 38b | The six answers on five levels; all 389 orders of leading-to on up to four conditions | §§5.3, 5.4, B.6 |
| 39 | All 74 patterns of links among two, three and four members with two states each | §5.3, B.13 |
| 40, 40b | Which sets of the four parts can go on by themselves, for several yields of a day's work; the table of what passes between the parts | §§33.3, 33.2 |
| 41, 41b, 41c, 41d, 41e | The garden: its round, what happens without rotting, what cannot come back, what can last, and what can be said of one measure of matter for good | §§4.1, 5.5 |

### C.2 Matter and life

[matter-and-life.py](checks/matter-and-life.py): 46 checks, a few seconds. They test the worked example of glucose, glycine and the rest.

| Checks in the script | What was tested | Used in |
|---|---|---|
| 1, 1b, 1c | Particles and atoms balance in every change, and nothing else is kept | §11.1, B.15 |
| 2, 2b | What is left when every change can be undone | §11.4, B.16 |
| 3, 3b, 3c | Proportions for water, with and without a second form of oxygen, and for 400 random sets of ingredients | §11.5, B.17 |
| 4, 4b | What stays open in 3,000 random mixtures and what closes in a compound | §11.5, B.18 |
| 5, 5b, 5c, 5d | The planes with the return, without it, and with only part of it | §12.1, B.19, B.20 |
| 6, 6b | The turn of §12.2, step by step, and a second one through water, acid and alkali | §12.2 |
| 7, 7b | A round or a falling quantity, in 1,500 random lists. In the turn of §12.2, leaving out any one change makes a falling quantity possible. | §12.4, B.21 |
| 8, 8b | All 670 arrangements of 2 to 9 particles, and arrangements of 8 particles with a living kind added | §12.5, B.22 |
| 9, 9b, 9c, 9d, 9e | Every self-made set of kinds, with elevation and change of method open or shut, in all four cases | §12.5, B.23 |
| 10, 10b, 10c, 10d, 10e | Law, regulation and balance in the four cases of the table, and nothing piling up where nothing runs down | §14.1, B.24 |
| 10f, 10g, 10h, 10i, 10j | All 65,535 sets of kinds: which are in balance, which are in order, and which contain anything living | §14.1, B.24 |
| 11, 11b | The average life of a lineage, by the formula, by solving the equations and by simulation | §13.1, B.25 |
| 12, 12b, 12c | The settled living share for four stocks; two methods on one food and on two | §13.2, B.26 |
| 13, 13b | Fertility without loss, with a small loss and with a large one | §13.3 |
| 14 | Exchange from overfull to hungry atoms only, in 2,000 random groups | §10.2, B.27 |
| 15, 15b, 16 | The two numbers of charged and neutral atoms, and of the four atoms used; the count in which a neutron is two particles | §§10.1, 14.2 |

### C.3 Exchange and value

[exchange-and-value.py](checks/exchange-and-value.py): 58 checks, about five seconds.

| Checks in the script | What was tested | Used in |
|---|---|---|
| 1, 1b, 1c | The labour values of the worked village, the same by adding up the layers of past work, and the worth of what is left over | §17.1, B.32 |
| 2, 2b | Values exist exactly when the village can replace what it uses up; one more measure for each material with a price | §17.1, B.32 |
| 3, 3b | One value for one product and the weight of each family's day | §17.2, B.33 |
| 4 | Even exchange keeps the amounts and each family's value, and nothing else | §16.1, B.28 |
| 5, 5b, 5c | Every sharing can be reached; whole pieces; every need can be met | §16.2, B.29, B.30 |
| 6 | Gains add up to nothing | §16.3, B.31 |
| 7, 7b | Every price list passes the loop test; the day's-work test | §17.4, B.34 |
| 8, 8b, 8c, 8d, 8e, 8f | What a mark-up does | §18.1, B.35 |
| 9, 9b | Which method wins, without profit and with it | §18.2, B.36 |
| 10, 10b, 10c | Exchange that is even only on average; growth without work | §18.3, B.37 |
| 11, 11b, 11c | The least work for a need; when something is over; the trades of a hundred families | §§18.4, 18.5, 20.2, B.38 |
| 12, 12b, 12c, 12d, 12e, 12f | When both sides save work; Ricardo's figures | §18.6, B.39 |
| 13, 13b, 13c, 13d | Margin and store | §18.7, B.40 |
| 14, 14b, 14c, 14d | The rule for wheat, and the land | §19.1, B.41 |
| 15, 15b, 15c | When work gets easier | §19.2, B.42 |
| 16, 16b, 16c, 16d | The reserve, its own work, its currency, and the market next door | §§19.3, 19.4, B.42 |
| 17, 17b | The earth's account, and an ore that runs out | §20.1, B.43 |
| 18 | A gift and a taking in the books | §20.3, B.44 |
| 19 | A good handed on, and a method taught | §15.4 |
| 20, 20b | Over- and under-valuing; the prices of cement, gold and rice | §§19.2, 20.4 |
| 21, 21b, 21c | Goods made together; a trained day | §§17.2, 17.3, B.32 |

### C.4 *Jeevan*

[completion-and-jeevan.py](checks/completion-and-jeevan.py): 29 checks, about fifteen seconds. The sizes of the bodies and of the complete atom are made up.

| Checks in the script | What was tested | Used in |
|---|---|---|
| 1, 1b, 1c | What is kept without completion and with it; 300 random courses | §21.3, B.45 |
| 2, 2b, 2c | The width of the step, for 4 to 60 particles in orbit, and the atoms nearest to completeness | §21.4, B.46 |
| 3, 3b | Four planes when particles are followed, one when they are not | §21.5, B.47 |
| 4, 4b | *Jeevan* struck out of random courses; every course opened by some *jeevan* | §23.1, B.48 |
| 5 | A body that passes on more and can do more | §23.3, B.49 |
| 6, 6b, 6c, 6d, 6e | When the past counts beyond the present state, worked out exactly for 400 random units and several special sorts | §24.2, B.53 |
| 7, 7b | The two fields, and the number of conditions they need | §§24.1, 25.1, B.52 |
| 7c, 7d, 7e | More acts, finer views, and what is opened rightly | §§25.1, 25.2, B.54 |
| 8, 8b, 8c | Leads given up and kept, with enough patience, with too little, and without the chance | §25.3, B.55 |
| 9 | What can be forced | §23.5, B.50 |
| 10, 10b | The count of the ten activities | §22.1 |
| 11, 11b | The matter of the Earth, and the weight of a proton | §§21.3, 26 |

### C.5 The person, society and the whole

[person-and-society.py](checks/person-and-society.py): 35 checks, a few seconds. The joined list and the numbers of young people are this book's own.

| Checks in the script | What was tested | Used in |
|---|---|---|
| 1, 1b, 1c | Who leads in each of the 16 patterns of the joints; the lights, the joints, the grades and the bonds against one another | §§27.2, 27.3, B.56 |
| 2, 2b, 2c | Two people, for every view and every pair of right acts over four situations; how relations that are just grow; contentment without justice | §29.3, B.57 |
| 3, 3b | A record with and without a grant | §29.4, B.58 |
| 3c | Watchers | §29.5, B.59 |
| 4, 4b | All 1,024 patterns of friend and foe among five people; camps by marks | §31.1, B.63 |
| 4c, 4d | Translations from a group of six round the loops of four people, 7,776 choices; the number of loops | §31.1, B.64 |
| 5 | The size of ten tiers of ten | §30.2 |
| 5b, 5c | 400 random trees of councils, each against every possible settlement; three groups in a ring | §30.3, B.60 |
| 5d | The load from tier to tier | §30.4, B.61 |
| 5e, 5f, 5g | Reports through 18 delegates; choice by tens under three rules; groups of other sizes | §30.5, B.62 |
| 6, 6b, 6c, 6f | The joined list: its particles, nature alone, and the yield that people and the whole need | §33.1, B.68 |
| 6d, 6e | Each change left out in turn; deaths with and without health | §33.1, B.68 |
| 7 | Relations that may be left, followed for 3,000 seasons | §31.4, B.65 |
| 8, 8b, 8c | A tradition in one family, across families, and in a hundred families | §32.1, B.66 |
| 8d, 8e, 8f, 8g | The part who understand in a large society; how thin a start may be; gathered and spread beginnings | §§32.1, 32.3, B.66 |
| 9 | Nature's share | §32.2, B.67 |

## Appendix D. Points of translation

These came to light while the passages were being compared with the Hindi. Each could mislead a reader who has only the English.

### Passages

- **MVD, p. 139.** *Bandhan* is "bondage" in the English. It is "bond" here.
- **MVD, p. 153, and AVD, p. 118.** "Meditative" is printed where "mediative" (*madhyastha*) is meant.
- **MVD, pp. 160 and 278–279.** The grades are *alp viksit*, *ardh viksit* and *viksit* in both places. The English has "partially developed or progressive" in the first and "partially developed (partially awakened)" in the second, so a reader may miss that the words are the same.
- **MVD, p. 278.** Of the lowest of the three grades the English says that *mun* and *vritti* are driven by *chitta*. The Hindi says that *mun*, *vritti* and *chitta* are regulated (*tantrit*), without saying by what. For the next grade it says that they are regulated by *buddhi*. The reading of the English is borne out by the sentence before it, in which thought and hope follow desire, and desire is *chitta*'s.
- **MVD, p. 198.** "Discerning" translates *bhrantabhrant*, the term that the glossary uses to define the third cycle (PS, p. 91).
- **MVD, p. 203.** The English adds "mis-evaluation" to a sentence whose Hindi names only over- and under-evaluation. All three are named elsewhere (SB, p. 146).
- **MVD, pp. 203–204.** The Hindi on p. 203 gives *chitta* three sides of a unit: form, property and essential nature. The English on p. 204 adds *dharma*.
- **MVD, p. 276.** The English says that discord causes "frustration". The Hindi says that it causes the experience of effort (*shram ki anubhuti*), which is what ties the passage to effort, motion and result.
- **MVD, p. 291.** "Aware" stands for having information (*soochana*), so the contrast with clear knowledge in the same sentence is hidden.
- **MVD, p. 348, and MSM, p. 108.** The first defines exploitation as a unit *minus* a conducive unit. The second writes a minus sign before *prati-anukool*, which seems to mean an unfavourable unit. The signs are shorthand and should not be read as strict arithmetic.
- **KD, p. 11.** The Hindi says that as far as a person's contacts reach, responsibility is not absent. The working English turns this into a positive statement.
- **KD, p. 15.** The sentence after the passage quoted in §20.4 speaks in the working English of rules "based on objects", under which there is gain and loss. The Hindi word there is *vishaya*, the objects of the senses, and not *vastu*, the word for goods.
- **KD, p. 28.** Of wisdom the working English says "once present it is not wasted". The Hindi speaks of misspending (*apavyaya*), in contrast to the right and wrong use of science. It does not say that wisdom cannot be lost.
- **KD, p. 56.** The working English says atomic structures are based on "one or more particles". The Hindi says more than one.
- **KD, p. 57.** "Changes in that number continually produce corresponding outcomes" stands for a definition. The Hindi says that the changing of the number of particles, and what comes of it, is what result (*parinam*) is.
- **KD, p. 58, corrected on December 25, 2026.** The working English used to say that prana-sutras "carry out accretion within themselves". The Hindi has *shvasan kriya*, the activity of breathing. This agrees with SB, p. 262, where breathing and reproduction are what is new in the living cell. Acids and alkalis were said to arise "in sufficient measure", where the Hindi says up to a *definite* measure (*nishchit matra*).
- **KD, p. 63.** The Hindi defines a word: *sankramaniyata*, the character of a transition, means not coming back again to the earlier state. The working English turns this into a statement about the atom, that it "does not return to its previous state", so the reader cannot see that it holds for every transition.
- **KD, p. 96, corrected on December 25, 2026.** The working English used to say "As the biological order develops, fertility increases". The Hindi says that fertility begins to increase when the biological order *decomposes* (*virachit hota hai*). The old wording lost the return, which is the point of the sentence.
- **KD, p. 104.** "Atmosphere" and "environment" translate the same word, *vatavaran*, in adjoining sentences. With "environment" throughout, the limit placed on gravitation need not be the edge of the air.
- **KD, p. 113.** The working English says that "accumulated acceptance becomes the basis for further projection". The Hindi word is *poonji*, capital, the same word as in *mul punji* (PS, p. 153).
- **SB, p. 52.** The Hindi says *pranapad chakra*, *bhrantipad chakra* and *devapad chakra*. The English has "physicochemical plane, delusional plane, deific plane", without "cycle".
- **SB, p. 77.** "Irreversible development" translates *sankramit vikas*. The point that the change from the material to the biological order is not a *sankraman* cannot be seen in the English.
- **SB, pp. 84 and 86.** Two editorial lines stand in the English text, "start of review prep" on the first page and "Here's a refined translation of the passage:" on the second.
- **SB, p. 108.** The Hindi states the bond between the four orders in both directions. The English gives one.
- **SB, p. 177, and AA, p. 27.** The tiers bear different English names in the two translations: "Main State" and "Chief State" in the first are "region" and "continent" in the second.
- **SB, p. 183.** The Hindi says that on every planet development is always at work towards bringing the four orders forth. The English limits this to planets "where they are found to be manifest".
- **SB, pp. 246–247.** Four Hindi sentences have no counterpart in the English. They say that realising the pervasiveness of *satta* settles disputes about God, that human beings pass by awakening into the plane of the deities, that this is understood through awakening, and that one is then free of mysteries about God, deities and *atma*.
- **SB, pp. 275–276.** These pages have no English in the PDF. They contain the clearest statement that regulation contains law and that it shows as cyclicity from seed to tree and back.
- **JVD, p. 162.** The Hindi gives "120 or 121" kinds of atom. The English has 120.
- **JVD, pp. 224, 238 and 239.** The English gives several versions of the same sentence one after the other, left over from the work of translation.
- **AVD, p. 66, and JVD, p. 114.** "Transcendence" translates *sankraman*, which is "transition" in SB and MVD. The English therefore hides that the definition on JVD, p. 114, governs the passages in the other texts.
- **AVD, p. 232.** The Hindi says every human being, or the greatest number. The English has "all humans, or most humans".
- **AA, p. 19.** "Step" is *seedhi*, a rung or stair.
- **AA, unclear sentences.** The working translation marks sentences whose Hindi is unclear. Seven of those used here are among them: on the belief about profit (p. 5), on valuation free of gold (p. 51), on discharge and pollution (p. 106), on minerals (p. 135), on linking the reserves (p. 138), on teaching as help (p. 140) and on the decrease in the value of labour (p. 145). The doubt touches the argument only in the last (§17.3).
- **MSM, p. 70.** The least and the greatest pole are *nyunatam dhruv* and *adhiktam dhruv*.
- **MSM, p. 127.** The word is *samuday*, a community. The sentence says that all communities cannot dissolve into one community.
- **PS, p. 142.** The definition of *manan* gives the whole chain of faculties, each taking up the signals of the next one further in. An earlier entry stops at *buddhi* and *atma* (PS, p. 118). Only the first adds that *atma* takes up the signals natural to existence.

### Words

- ***Shram mulya*** is "value of labour" in the working English of AA and "labour value" in MVD. It is used for the basis on which objects are valued (AA, p. 15) and is also the name given to the act of evaluation (AA, p. 66). It could also be taken for the worth of a day's work. Its decrease is mentioned together with faster production of every object (AA, p. 145), so it is read here as the labour in one unit of a good.
- ***Shram*** is "labour" where goods are concerned and "effort" in effort, motion and result. ***Gati*** is "motion", and "pace" where work is concerned (AA, p. 119). "Speed of work" in AA, p. 145, is *karya gati*.
- ***Madhya bindu*** (AA, p. 66) is "midpoint" in the working English. The words mean "middle point" and do not say which middle.
- ***Amulya*** (PS, p. 25) can mean "of no price" or "beyond all price". The glossary explains it as beyond the limit of evaluation, and so it is taken here.
- ***Labh*** is defined as giving less and taking more (PS, p. 163), and is "profit" here. The benefit that both sides may have, as in §18.6, is another word, *hit* (KD, p. 10, where unjust *labh* is set against just exchange and *hit*).
- ***Tripti bindu*** is "satiation point", both for exchange, which has one (AA, p. 76), and for accumulation, which has none (AA, p. 46).
- **Expressed values** (*shishta mulya*) is the term of the Axiology study. The English of MVD and AA has "civic values".
- ***Pratyavartan*** and ***paravartan*** are "reflection" and "projection" in KD and AVD, where the heading of one table has "manifestation" for the second (AVD, p. 91). They are "turning in" and "turning out" here, because "reflection" suggests either thinking or a mirror.
- ***Tulan*** is "weighing" here, "deliberation" in JV, and "comparison" in the working English of KD (p. 147). ***Chitran*** is "picturing" here, "visualisation" in JV and "imaging" in KD.
- ***Sakshatkar*** is "direct seeing" here, "revelation" in JV (p. 62) and AVD (p. 91), and "direct recognition" in KD.
- ***Medhas*** and ***medha*** differ by one letter. *Medhas* is the brain, the organ that receives the signals of conscious activity. *Medha* is an activity that holds and carries memory. The two entries stand one after the other (PS, p. 155).
- ***Abhay*** and ***abhayata*** have entries of their own (PS, p. 21), and English has "fearlessness" for both.
- ***Vishwas***, trust, has three senses in the glossary: understanding in orderliness, with resolution expressed and communicated; the continued fulfilment of values in relationships; and the firmness that comes after knowing a thing as it is (PS, p. 175).

## References

### Primary texts

- MVD, *Madhyasth Darshan: Co-existentialism*, tr. Rakesh Gupta.
- KD, *Manav Karm Darshan* (Hindi). Quoted from the working English translation, which is not published.
- SB, *Samadhanatmak Bhautikvad* (Resolution Centred Materialism), tr. Rakesh Gupta.
- JVD, *Janvad* (Behaviour Centred Public Discourse), tr. Sanjeev Chopra (in progress).
- AVD, *Adhyatmvad* (Realisation Centred Spiritualism), tr. Sanjeev Chopra (in progress).
- AA, *Avartansheel Arthshastra* (Hindi, 2024 printing). Quoted from the working English translation, which is not published.
- MSM, *Manav Sanchetnavadi Manovigyan* (Hindi, 2008).
- JV, *Jeevan Vidya: An Introduction*, tr. Rakesh Gupta.
- PS, [*Paribhasha Samhita*](https://madhyasth-darshan.info/wp-content/uploads/2024/10/15_paribhasha_sanhita_2015_ocr.pdf) (Hindi glossary, 2015).

### Studies in this collection

- [From Unit Activity to Human Orderliness](../../Studies/A-State-Dynamic-Model-Of-Coexistence/A-State-Dynamic-Model-Of-Coexistence.md) (the State-Dynamic Model), with its technical notes on [topos theory](../../Studies/A-State-Dynamic-Model-Of-Coexistence/Technical-Note-MD-TOPOS-And-The-State-Dynamic-Model.md), [Wolfram's programme](../../Studies/A-State-Dynamic-Model-Of-Coexistence/Technical-Note-Wolfram-Computational-Universe-And-EMR.md) and [physical dynamics](../../Studies/A-State-Dynamic-Model-Of-Coexistence/Technical-Note-Physical-Dynamics-And-Unit-Activity.md).
- [The Ontology of Coexistence](../../Studies/The-Ontology-of-Coexistence/The-Ontology-of-Coexistence.md), with its [research note on physics](../../Studies/The-Ontology-of-Coexistence/Research-Note-Physics-Of-Satta-Unit-Interaction.md).
- [The Epistemology of Coexistence](../../Studies/The-Epistemology-of-Coexistence/The-Epistemology-of-Coexistence.md).
- [Axiology: Value Theory](../../Studies/Axiology-Value-Theory/Axiology-Value-Theory.md).
- [Prosperity Economics and Right Use](../../Studies/Prosperity-Economics-And-Right-Use/Prosperity-Economics-And-Right-Use.md).
- [How Undivided Society Is Established](../../Studies/How-Undivided-Society-Is-Established/How-Undivided-Society-Is-Established.md).
- [How to Form Self-Sustaining Organizations](../../Studies/How-To-Form-Self-Sustaining-Organizations/How-To-Form-Self-Sustaining-Organizations.md).
- [Artificial Intelligence and Coexistence](../../Studies/Artificial-Intelligence-And-Coexistence/Artificial-Intelligence-And-Coexistence.md), with its [note on the 122 activities](../../Studies/Artificial-Intelligence-And-Coexistence/Technical-Note-AI-And-The-122-Activities-Of-Jeevan.md).

### Networks of changes and other forms

- P. Y. Yu and G. Craciun, [Mathematical analysis of chemical reaction systems](https://arxiv.org/pdf/1805.10371) (2018).
- D. Angeli, P. De Leenheer and E. D. Sontag, [A Petri net approach to the study of persistence in chemical reaction networks](https://arxiv.org/html/q-bio/0608019v2) (2006), on sets of kinds that stay empty once emptied, which are called siphons there and self-made sets in Appendix B.
- P. Dittrich and P. Speroni di Fenizio, [Chemical organization theory](https://arxiv.org/abs/q-bio/0501016) (2005).
- B. Meena, [*Minimal Decidable Site for the Madhyasth–Darshan Classifying Topos*](https://doi.org/10.5281/zenodo.16786431) (2025).
- H. R. Brown and W. Myrvold, [Boltzmann's H-theorem, its limitations, and the birth of (fully) statistical mechanics](https://arxiv.org/pdf/0809.1304) (2008), on recurrence.
- H. A. Simon, [The architecture of complexity](https://homes.cs.washington.edu/~ztatlock/599z-17sp/papers/complexity-simon-62.pdf) (1962).
- [Quaternion group](https://en.wikipedia.org/wiki/Quaternion_group) and [Pythagorean comma](https://en.wikipedia.org/wiki/Pythagorean_comma), Wikipedia.

### Category theory and topos theory

- [Category theory](https://plato.stanford.edu/entries/category-theory/), *Stanford Encyclopedia of Philosophy*.
- J. C. Baez and B. S. Pollard, [A compositional framework for reaction networks](https://arxiv.org/abs/1704.02051), *Reviews in Mathematical Physics* 29 (2017).
- J. C. Baez and J. Master, [Open Petri nets](https://arxiv.org/abs/1808.05415) (2018), which traces the first treatment of such nets as categories to J. Meseguer and U. Montanari, *Petri nets are monoids*, *Information and Computation* 88 (1990).
- T. Leinster, [An informal introduction to topos theory](https://arxiv.org/abs/1012.5647) (2010).
- [Boolean topos](https://ncatlab.org/nlab/show/Boolean+topos), *nLab*. [Sheaf](https://en.wikipedia.org/wiki/Sheaf_%28mathematics%29), Wikipedia.
- A. Atserias and P. G. Kolaitis, [Structure and complexity of bag consistency](https://arxiv.org/abs/2012.12126) (2020).

### Mathematics used in the proofs

- [Farkas' lemma](https://en.wikipedia.org/wiki/Farkas%27_lemma), Wikipedia, with Gordan's theorem, for B.21. C. R. Doering, K. V. Sargsyan and L. M. Sander, [Extinction times for birth-death processes](https://arxiv.org/abs/q-bio/0401016) (2004), of which only the abstract was read, for B.25.
- F. Almendra-Hernández, J. A. De Loera and S. Petrović, [Markov bases: a 25 year update](https://arxiv.org/abs/2306.06270) (2023), on tables with fixed sums, which B.29 treats in its simplest case.
- [Hawkins–Simon condition](https://en.wikipedia.org/wiki/Hawkins%E2%80%93Simon_condition), Wikipedia, on when a table of makings can replace what it uses up (D. Hawkins and H. A. Simon, *Econometrica* 17, 1949), for B.32.
- T. Bergstrom, [Nonsubstitution theorems for a small trading country](https://escholarship.org/uc/item/5n26p4pv) (1996), which states Samuelson's theorem used in B.36 and its conditions.
- [Doob's martingale convergence theorems](https://en.wikipedia.org/wiki/Doob%27s_martingale_convergence_theorems) and [ruin theory](https://en.wikipedia.org/wiki/Ruin_theory), Wikipedia, for B.37 and B.40.
- C. Börgers and C. Greengard, [on the yard-sale model](https://arxiv.org/abs/2308.01485) (2023). [Yard-sale model](https://en.wikipedia.org/wiki/Yard-sale_model), Wikipedia.
- E. F. Moore, [Gedanken-experiments on sequential machines](https://www.cs.cmu.edu/~cdm/resources/Moore1956-gedanken-experiments.pdf) (1956). [Myhill–Nerode theorem](https://en.wikipedia.org/wiki/Myhill%E2%80%93Nerode_theorem), Wikipedia, for B.52.
- C. E. Shannon, [A mathematical theory of communication](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf) (1948). [Challenges to metaphysical realism](https://plato.stanford.edu/entries/realism-sem-challenge/), *Stanford Encyclopedia of Philosophy*, §3.4, on Putnam's permutation argument.
- [Supervisory control theory](https://en.wikipedia.org/wiki/Supervisory_control_theory) and [viability theory](https://en.wikipedia.org/wiki/Viability_theory), Wikipedia. The largest sets of B.54 are the viability kernel and the invariance kernel of the second.
- E.-J. Wagenmakers, S. Zabell and Q. F. Gronau, [J. B. S. Haldane's rule of succession](https://arxiv.org/abs/2307.09489), for B.58.
- E. C. Freuder, [A sufficient condition for backtrack-free search](https://www.cs.cmu.edu/~arielpro/mfai_papers/jacm82.pdf), *Journal of the ACM* 29 (1982), and R. Barták's [guide to constraint programming](https://kti.mff.cuni.cz/~bartak/constraints/nosearch.html), for B.60.
- Wikipedia: [balance theory](https://en.wikipedia.org/wiki/Balance_theory), [Condorcet's jury theorem](https://en.wikipedia.org/wiki/Condorcet%27s_jury_theorem), [folk theorem](https://en.wikipedia.org/wiki/Folk_theorem_%28game_theory%29), [gain graph](https://en.wikipedia.org/wiki/Gain_graph), [Galton–Watson process](https://en.wikipedia.org/wiki/Galton%E2%80%93Watson_process).

### Chemistry, biology and the earth

- OpenStax, *Chemistry 2e*: [atomic structure](https://openstax.org/books/chemistry-2e/pages/2-3-atomic-structure-and-symbolism), [balancing equations](https://openstax.org/books/chemistry-2e/pages/4-1-writing-and-balancing-chemical-equations), [free energy](https://openstax.org/books/chemistry-2e/pages/16-4-free-energy), [nuclear equations](https://openstax.org/books/chemistry-2e/pages/21-2-nuclear-equations), [radioactive decay](https://openstax.org/books/chemistry-2e/pages/21-3-radioactive-decay). *Biology 2e*: [enzymes](https://openstax.org/books/biology-2e/pages/6-5-enzymes), [photosynthesis](https://openstax.org/books/biology-2e/pages/8-1-overview-of-photosynthesis). *Concepts of Biology*: [how populations change](https://openstax.org/books/concepts-biology/pages/11-1-discovering-how-populations-change), [biogeochemical cycles](https://openstax.org/books/concepts-biology/pages/20-2-biogeochemical-cycles). *Microbiology*: [spontaneous generation](https://openstax.org/books/microbiology/pages/3-1-spontaneous-generation), [cell theory](https://openstax.org/books/microbiology/pages/3-2-foundations-of-modern-cell-theory).
- NASA, [The carbon cycle](https://science.nasa.gov/earth/earth-observatory/the-carbon-cycle) (2011). LibreTexts, [Berthollides](https://chem.libretexts.org/Bookshelves/General_Chemistry/ChemPRIME_%28Moore_et_al.%29/03%3A_Using_Chemical_Equations_in_Calculations/3.02%3A_Equations_and_Mass_Relationships/3.2.01%3A_Cultural_Connections-_Berthollides-_A_Challenge_to_Chemical_Stoichiometry). Lumen Learning, [Noble gases](https://courses.lumenlearning.com/suny-chem-atoms-first/chapter/occurrence-preparation-and-properties-of-the-noble-gases/).
- D. A. Wardle et al., [The response of plant diversity to ecosystem retrogression](https://eprints.lancs.ac.uk/id/eprint/31345), *Oikos* 117 (2008). Only the abstract was read.
- W. R. Lourenço, [Scorpions and life-history strategies](https://www.scielo.br/j/jvatitd/a/9sVN3CvLQ9XM9PbXyJyhXCz) (2018).
- B. Novak et al., [Irreversible cell-cycle transitions are due to systems-level feedback](https://doi.org/10.1038/ncb0707-724), *Nature Cell Biology* 9 (2007). J. Monod, J. Wyman and J.-P. Changeux, [On the nature of allosteric transitions: a plausible model](https://math.nyu.edu/~peskin/modsim_lecture_notes/monod_wyman_changeaux_allosteric.pdf), *Journal of Molecular Biology* 12 (1965).
- Wikipedia: [abiogenesis](https://en.wikipedia.org/wiki/Abiogenesis), [autopoiesis](https://en.wikipedia.org/wiki/Autopoiesis), [carbon monoxide](https://en.wikipedia.org/wiki/Carbon_monoxide), [cellular respiration](https://en.wikipedia.org/wiki/Cellular_respiration), [coal](https://en.wikipedia.org/wiki/Coal), [competitive exclusion](https://en.wikipedia.org/wiki/Competitive_exclusion_principle), [earliest known life forms](https://en.wikipedia.org/wiki/Earliest_known_life_forms), [extinction event](https://en.wikipedia.org/wiki/Extinction_event), [future of Earth](https://en.wikipedia.org/wiki/Future_of_Earth), [Gaia hypothesis](https://en.wikipedia.org/wiki/Gaia_hypothesis), [law of definite proportions](https://en.wikipedia.org/wiki/Law_of_definite_proportions), [*The Major Transitions in Evolution*](https://en.wikipedia.org/wiki/The_Major_Transitions_in_Evolution), [origin of water on Earth](https://en.wikipedia.org/wiki/Origin_of_water_on_Earth), [primary succession](https://en.wikipedia.org/wiki/Primary_succession).

### Physics

- Super-Kamiokande Collaboration, [Search for proton decay](https://arxiv.org/abs/2010.16098) (2020). Particle Data Group, [Free quark searches](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-free-quark-searches.pdf) (2024). NIST, [proton mass energy equivalent](https://physics.nist.gov/cgi-bin/cuu/Value?mpc2).
- OpenStax: [the four basic forces](https://openstax.org/books/college-physics-2e/pages/4-8-extended-topic-the-four-basic-forces-an-introduction), [heat capacity and equipartition](https://openstax.org/books/university-physics-volume-2/pages/2-3-heat-capacity-and-equipartition-of-energy), [composition of the Sun](https://openstax.org/books/astronomy-2e/pages/15-1-the-structure-and-composition-of-the-sun).
- Borexino Collaboration, [Neutrinos from the CNO cycle in the Sun](https://arxiv.org/abs/2006.15115) (2020). S. G. Turyshev, [Tests of relativistic gravity in space](https://arxiv.org/pdf/0804.1127) (2008). JAXA, [IKAROS solar sail](https://global.jaxa.jp/press/2010/07/20100709_ikaros_e.html) (2010).
- [Magnetic force on a moving charge](https://ecampusontario.pressbooks.pub/fanshawecollegephysics/?p=1459), eCampusOntario. [Aharonov–Bohm effect](https://www.hitachi.com/rd/research/materials/quantum/aharonov-bohm/index.html), Hitachi. [Bohmian mechanics](https://plato.stanford.edu/entries/qm-bohm/), *Stanford Encyclopedia of Philosophy*.
- S. Toyabe et al., [Information heat engine](https://arxiv.org/abs/1009.5287), *Nature Physics* 6 (2010). T. Sagawa and M. Ueda, [Information thermodynamics: Maxwell's demon in nonequilibrium dynamics](https://arxiv.org/pdf/1111.5769) (2011).
- Wikipedia: [detailed balance](https://en.wikipedia.org/wiki/Detailed_balance), [elements by stability of isotopes](https://en.wikipedia.org/wiki/List_of_elements_by_stability_of_isotopes), [lunar water](https://en.wikipedia.org/wiki/Lunar_water), [nickel-62](https://en.wikipedia.org/wiki/Nickel-62), [nuclear force](https://en.wikipedia.org/wiki/Nuclear_force), [phase kickback](https://en.wikipedia.org/wiki/Phase_kickback), [potassium-40](https://en.wikipedia.org/wiki/Potassium-40), [stellar nucleosynthesis](https://en.wikipedia.org/wiki/Stellar_nucleosynthesis).

### Mind, brain and action

- D. Robb, J. Heil and S. Gibb, [Mental causation](https://plato.stanford.edu/entries/mental-causation/), *Stanford Encyclopedia of Philosophy*, §§2.3 and 2.4, on conservation, Broad's proposal and the completeness of the physical.
- F. Beck and J. C. Eccles, [Quantum aspects of brain activity and the role of consciousness](https://pmc.ncbi.nlm.nih.gov/articles/PMC50549/), *PNAS* 89 (1992). [Dietetics](https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Dietetics), *Encyclopædia Britannica* (1911), on the calorimeter experiments.
- S. Ramirez et al., [Creating a false memory in the hippocampus](https://dspace.mit.edu/handle/1721.1/85964), *Science* 341 (2013). T. J. Ryan et al., [Engram cells retain memory under retrograde amnesia](https://dspace.mit.edu/handle/1721.1/108057), *Science* 348 (2015), read in summary, with the [report by MIT](https://bcs.mit.edu/news/researchers-find-lost-memories). S. A. Josselyn and S. Tonegawa, [Memory engrams: recalling the past and imagining the future](https://dspace.mit.edu/handle/1721.1/126261), *Science* 367 (2020), read in summary.
- G. A. Mashour et al., [Paradoxical lucidity](https://www.rand.org/pubs/external_publications/EP67925.html), *Alzheimer's & Dementia* (2019), read in summary.
- On learning in [box jellyfish](https://www.sci.news/biology/associative-learning-tripedalia-cystophora-12289.html) (J. Bielecki et al., 2023) and in [bumblebees](https://sciencedaily.com/releases/2017/02/170223142100.htm) (O. J. Loukola et al., 2017), read in news reports.
- [Threshold concepts](https://www.ee.ucl.ac.uk/~mflanaga/thresholds.html), University College London.
- Wikipedia: [brain death](https://en.wikipedia.org/wiki/Brain_death), [engram](https://en.wikipedia.org/wiki/Engram_%28neuropsychology%29), [heart development](https://en.wikipedia.org/wiki/Heart_development), [Henry Molaison](https://en.wikipedia.org/wiki/Henry_Molaison), [Langendorff heart](https://en.wikipedia.org/wiki/Langendorff_heart).

### Economics

- Aristotle, [*Nicomachean Ethics* V.5](https://classics.mit.edu/Aristotle/nicomachaen.5.v.html), tr. W. D. Ross, and [*Politics* I](https://classics.mit.edu/Aristotle/politics.1.one.html), tr. B. Jowett.
- A. Smith, [*Wealth of Nations* I.6](https://www.econlib.org/library/Smith/smWN.html?chapter_num=9). D. Ricardo, *Principles of Political Economy and Taxation*, [ch. 2](https://www.econlib.org/library/Ricardo/ricP.html?chapter_num=3) and [ch. 7](https://www.marxists.org/reference/subject/economics/ricardo/tax/ch07.htm). K. Marx, *Capital* I, [ch. 1](https://www.marxists.org/archive/marx/works/1867-c1/ch01.htm) and [ch. 7](https://www.marxists.org/archive/marx/works/1867-c1/ch07.htm). W. S. Jevons, [*The Theory of Political Economy*](https://www.econlib.org/library/YPDBooks/Jevons/jvnPE.html).
- F. A. Hayek, [The use of knowledge in society](https://www.econlib.org/library/Essays/hykKnw.html) (1945). N. Yoshihara and R. Veneziani, [Profits and exploitation: a reappraisal](https://www.ier.hit-u.ac.jp/Common/publication/DP/DP549.pdf) (2011). [Exploitation](https://plato.stanford.edu/entries/exploitation/), *Stanford Encyclopedia of Philosophy*.
- R. E. Miller and P. D. Blair, [*Input–Output Analysis*, ch. 10](https://www.cambridge.org/core/books/abs/inputoutput-analysis/environmental-inputoutput-analysis/A1048A88EE6213301A079B741A43A7C2) (2009), of which only the summary was read.
- On negative labour values where goods are made together (I. Steedman, 1975): [a discussion](https://new.scielo.br/j/rep/a/gBqckZqZ4YZXK6LSzFd7sgf/?lang=en) by G. D. Lucas and F. Serrano (2017), who grant that single values can be negative and dispute what he concluded from it.
- D. Ellerman, [On double-entry bookkeeping: the mathematical treatment](https://arxiv.org/abs/1407.1898) (2014). [Arbitrage and currency loops](https://plus.maths.org/content/its-economy-stupid), *Plus Magazine*.
- [Labour Exchange](https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Labour_Exchange), *Encyclopædia Britannica* (1911). [Nixon and the end of the Bretton Woods system](https://history.state.gov/milestones/1969-1976/nixon-shock), US Office of the Historian.
- Wikipedia: [arbitrage](https://en.wikipedia.org/wiki/Arbitrage), [barter](https://en.wikipedia.org/wiki/Barter), [Cincinnati Time Store](https://en.wikipedia.org/wiki/Cincinnati_Time_Store), [comparative advantage](https://en.wikipedia.org/wiki/Comparative_advantage), [Nobuo Okishio](https://en.wikipedia.org/wiki/Nobuo_Okishio), [time-based currency](https://en.wikipedia.org/wiki/Time-based_currency).

### Persons and societies

- U. Gneezy and A. Rustichini, [A fine is a price](https://rady.ucsd.edu/_files/faculty-research/uri-gneezy/fine.pdf), *Journal of Legal Studies* 29 (2000), read in abstract.
- M. Cox, G. Arnold and S. Villamayor Tomás, [A review of design principles for community-based natural resource management](http://www.ecologyandsociety.org/vol15/iss4/art38/), *Ecology and Society* 15 (2010).
- M. F. H. Schmidt and J. A. Sommerville, [Fairness expectations and altruistic sharing in 15-month-old human infants](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0023223), *PLoS ONE* 6 (2011).
- [Human and nature dynamics (HANDY)](https://www.sesync.org/research/human-and-nature-dynamics-handy-modeling-inequality-and-use-resources-collapse-or), SESYNC.
- [Trust](https://plato.stanford.edu/entries/trust/) and [Kant's aesthetics and teleology](https://plato.stanford.edu/entries/kant-aesthetics/), *Stanford Encyclopedia of Philosophy*. [Trust](https://ourworldindata.org/trust), *Our World in Data*.
- [Ancient Egypt](https://en.wikipedia.org/wiki/Ancient_Egypt), Wikipedia, and [Ancient Egypt](https://courses.lumenlearning.com/atd-herkimer-arthistory1/chapter/ancient-egypt/), Lumen Learning.
- Wikipedia: [Malinowski](https://en.wikipedia.org/wiki/Bronis%C5%82aw_Malinowski), [complex contagion](https://en.wikipedia.org/wiki/Complex_contagion), [Dunbar's number](https://en.wikipedia.org/wiki/Dunbar%27s_number), [Kohlberg's stages](https://en.wikipedia.org/wiki/Lawrence_Kohlberg%27s_stages_of_moral_development), [Ostrom](https://en.wikipedia.org/wiki/Elinor_Ostrom), [religious war](https://en.wikipedia.org/wiki/Religious_war), [subsidiarity](https://en.wikipedia.org/wiki/Subsidiarity), [world population](https://en.wikipedia.org/wiki/World_population).
