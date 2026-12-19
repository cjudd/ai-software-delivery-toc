# Teaching AI-Assisted Software Delivery with the Theory of Constraints

**Instructor's guide and classroom lab**

**Creator:** Christopher M. Judd | [LinkedIn](https://www.linkedin.com/in/christophermjudd/)

Developed for computer science and software development educators, including the NITIC community.

## 1. Overview

Generative AI coding assistants and software-development agents can accelerate particular software engineering activities. But when an activity improves, does the entire software delivery system improve? Where does the next bottleneck occur? What knowledge and skills will become more important as the work changes?

The **AI-Assisted Software Delivery Bottleneck Lab** is an interactive simulation for investigating these questions. Students manipulate the capacity of stages in a simplified Agile/DevOps value stream, observe how throughput and queues change, and apply the Theory of Constraints (TOC) to propose improvements. It connects AI-assisted development with software engineering, CI/CD, product discovery, quality assurance, operations, and customer value.

The activity focuses on reasoning about a system rather than generating code. The simulator models the potential impact of AI on software delivery without connecting to an AI service. Students can participate without downloads, software installation, account registration, or writing code.

> **Central teaching question:** If AI triples the capacity of software implementation, will the organization deliver three times as much useful software?

The answer depends on the constraint. A faster activity may produce no increase in system throughput, or may expose a different bottleneck. The simulator allows students to discover this relationship for themselves.

### At a glance

| Item | Recommendation |
|---|---|
| Audience | Introductory through advanced computer science and software development students, and faculty professional development |
| Prerequisites | Basic understanding of software development; introduce unfamiliar lifecycle terms as needed |
| Duration | 50 minutes recommended; 20-30 minute demonstration or 75-minute extended lab |
| Format | Instructor demonstration followed by individual or paired experimentation |
| Technology | Modern web browser and internet access to the published simulator |
| Learning evidence | Predictions, experiment results, explanations, and an individual exit ticket |
| AI use | No generative AI needed; optional extensions can compare AI-assisted and non-AI reasoning |

<!-- pagebreak -->

## 2. Learning objectives

By the end of the activity, students should be able to:

1. **Describe** the major activities involved in delivering software, including CI/CD and feedback from production and customers.
2. **Calculate** the maximum sustainable throughput of a simplified serial delivery system from demand and stage capacities.
3. **Identify** a constraint and predict how it changes when one activity improves.
4. **Explain** the difference between local productivity, system throughput, accumulated queues, and potential business value.
5. **Evaluate** how AI-assisted coding, verification effort, and workflow policies can change the system's performance.
6. **Propose** a constraint-focused improvement and explain the evidence and human oversight needed to evaluate it.

### Instructional design

Use a **predict, observe, explain, apply** sequence. Ask students to commit to a prediction before adjusting a control, then explain why the observed result did or did not match their expectation. This makes the activity an opportunity for active learning and metacognition.

The progression intentionally moves from understanding and applying concepts (Bloom's taxonomy) to analyzing relationships, evaluating alternatives, and designing experiments. For Webb's Depth of Knowledge, basic calculations fit DoK 1-2; explaining queue redistribution and designing a justified intervention can reach DoK 3. Higher levels require richer evidence and transfer, not merely adjusting more sliders.

## 3. Getting started

### Access the simulator

**Live simulator:** [https://cjudd.github.io/ai-software-delivery-toc/](https://cjudd.github.io/ai-software-delivery-toc/)

1. Open the simulator link in a modern web browser.
2. Select the **Baseline** scenario.
3. Follow the guided classroom experiments.

The simulator is hosted on GitHub Pages and runs in the browser. No downloads, software installation, account registration, AI subscription, or API keys are required. Instructors can share the link directly with students through an LMS or other course materials.

### Instructor preparation

- Verify that the published simulator is accessible before class.
- Try all five scenario buttons and the review-effort, demand, and admission-policy controls before class.
- Set the **Horizon** to 8 weeks for the examples in this guide. Preset buttons reset stage capacities, demand to 20, review effort to 0%, and admission policy to Unrestricted push, but they do not reset the horizon.
- Provide a projector or screen-sharing session, and ideally a browser for each student or pair.
- Offer the numeric scenario table and a calculator or spreadsheet alternative to learners who cannot use the interactive interface.

### Define a work item

Use a consistent example throughout the lesson: small, comparable user stories for a campus advising appointment system. Examples might include displaying available appointment slots, sending confirmation, or enabling cancellation. Assume the items are roughly comparable for the purposes of the model. In the real world, stories vary by size, dependencies, complexity, and risk.

Remind students that a feature is not the same as a line of code, and a change completing the entire value stream is not necessarily evidence that a customer benefited.

## 4. The model and the simulator interface

Six activities represent an aggregated software delivery value stream. Although the model depicts serial flow for teaching, real Agile/DevOps teams iterate, collaborate concurrently, and receive frequent feedback.

| Stage | Example activity |
|---|---|
| Discover/design | Understand user needs, prioritize, define acceptance criteria, design a change |
| Implementation | Write, refactor, debug, and maintain code |
| Review | Evaluate correctness, design, security, readability, and test evidence |
| CI/verify | Integrate code, build, test, scan dependencies and code, and verify behavior |
| Release/operate | Prepare and deploy changes under policy; observe and operate the software |
| Validate outcomes | Evaluate usage, reliability, accessibility, user feedback, and intended outcomes |

Continuous integration and continuous delivery/deployment automate the path from version-controlled changes toward release. They do not eliminate the need for discovery, design, independent verification, deployment policies, production monitoring, or customer learning.

### Reading the dashboard

The top of the simulator contains three key measures:

- **Maximum sustainable output:** the number of work items per week the entire modeled system can complete. This is the main throughput measure.
- **Limiting factor:** the current constraint. It is the smallest effective stage capacity or the demand rate. A tie can produce multiple limiting factors.
- **Internal queues after N weeks:** the number of admitted items waiting before stages after the selected horizon. This is not the number completed or the total active work in progress.

The individual stage cards display effective capacities and label a capacity constraint in red with the word **CONSTRAINT**. If demand is smaller than every capacity, the limiting factor is **Demand**, with no stage necessarily highlighted.

| Control | Use |
|---|---|
| Scenario buttons | Load a known baseline or successive improvement. Start here. |
| Stage capacity sliders | Change the gross weekly capacity of one activity; compare local and system effects. |
| Demand | Set how many items stakeholders request per week. The default is 20; the maximum slider setting is 30. |
| Extra review effort | Represent additional effort consumed by reviewing each item. Gross review capacity is adjusted to an effective capacity. |
| Admission policy: Unrestricted push | Admit all demand; excess work accumulates before stages. |
| Admission policy: Pace to constraint | Admit work at the sustainable throughput rate; excess demand waits outside the admitted stream. |
| Horizon | Change the number of weeks over which queues accumulate (1-20 weeks). |

The **Queue growth** section shows where work is waiting. The **Deferred demand outside the admitted stream** line shows work held back under paced admission. The interpretation summarizes the limiting factor and where queues are growing.

### The mathematics

- Sustainable weekly output = minimum of demand and all effective stage capacities.
- Cumulative delivered items = sustainable weekly output × number of weeks under the model's steady conditions. The current interface displays the weekly rate, not the cumulative total.
- Extra review effort reduces effective review capacity to the floor of gross review capacity divided by (1 + extra effort as a fraction).
- In unrestricted push, arrivals minus departures at each stage determine its queue growth. In paced admission, the model caps intake at sustainable output.

These are intentionally simple calculations, suitable for students new to systems thinking.

## 5. Recommended 50-minute lesson plan

| Minutes | Activity | Instructor intent |
|---:|---|---|
| 0-5 | Opening question and vote | Surface assumptions about AI productivity |
| 5-13 | Explain stages and dashboard; establish baseline | Define capacity, demand, throughput and constraints |
| 13-23 | Experiments 1-2: non-constraint and faster coding | Discover why local improvements can have little effect |
| 23-35 | Experiments 3-4: shifting constraints and review effort | Analyze verification burden and bottleneck movement |
| 35-45 | Experiments 5-6: admission policy and demand | Distinguish queue location, output and customer demand |
| 45-50 | Discussion and individual exit ticket | Check independent reasoning and curriculum implications |

For a 20-30 minute version, focus on the baseline, non-constraint, AI coding, review-effort penalty, and reflection. For a 75-minute version, add the student challenge and have teams justify an improvement plan.

### Opening hook

Ask the class to vote before showing the simulator:

> Suppose an AI coding assistant increases a team's coding capacity from 6 to 18 work items each week. How many work items will the organization be able to deliver per week?

Allow different answers. Do not give the answer yet. Ask students what other activities must happen before a change creates potential value for a customer.

## 6. Guided experiments

For each experiment, **predict first**, make the change, then **explain** the resulting capacity, constraint, throughput, and queues. Unless otherwise specified, use demand of 20 items/week, 0% extra review effort, Unrestricted push, and a horizon of 8 weeks.

### Experiment 1: Improve an activity that is not the constraint

1. Click **Baseline**. Confirm the default stage capacities and identify the limiting factor.
2. Predict what will happen to maximum sustainable output if discovery/design improves from 12 to 18 items/week.
3. Move the **Discover/design** slider to 18.
4. Observe the top output card and the queues before discovery/design and implementation.

**Expected result:** output stays at 6 items/week and implementation remains the constraint. The queue before discovery/design decreases from 64 to 16, while the queue before implementation increases from 48 to 96. Total internal queues remain 112 over eight weeks in this model.

**Discuss:** Discovery has improved locally, but it has not increased delivered output. It has moved waiting work further into the pipeline. What might be the cost of drafting more requirements that cannot be implemented?

### Experiment 2: AI triples implementation capacity

1. Click **Baseline** again.
2. Predict what happens if implementation increases from 6 to 18.
3. Click **AI coding**. Compare the new capacities, output, constraint, and queues.

**Expected result:** code review becomes the constraint at 8 items/week. Implementation capacity increased by 200%, but whole-stream throughput increased only 33.3%, from 6 to 8. With discovery/design supplying 12 items/week and review processing 8, the review queue grows by 4 per week, or 32 across eight weeks.

**Discuss:** Why might this be especially important when deciding where to introduce AI? Is writing code the same as delivering software?

### Experiment 3: Follow the bottleneck

From **AI coding**, ask students to predict the next constraint before selecting each subsequent preset: **Improve review**, **Improve verification**, and **Improve validation**. Explain that these improvements could involve AI, process redesign, conventional automation, staffing, or better collaboration.

| Scenario | Discover / design | Code | Review | CI/verify | Release / ops | Validate | Output | Limiting factor |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Baseline | 12 | 6 | 8 | 10 | 14 | 11 | 6 | Implementation |
| AI coding | 12 | 18 | 8 | 10 | 14 | 11 | 8 | Review |
| Improve review | 12 | 18 | 16 | 10 | 14 | 11 | 10 | CI/verify |
| Improve verification | 12 | 18 | 16 | 18 | 14 | 11 | 11 | Validate outcomes |
| Improve validation | 12 | 18 | 16 | 18 | 14 | 16 | 12 | Discover/design |

All capacities and outputs are comparable items/week. The output equals the lowest effective capacity in each row for the default demand of 20.

**Discuss:** How does an organization avoid optimizing yesterday's bottleneck? Which roles and skills may become more valuable when the coding constraint is removed?

### Experiment 4: Can AI make throughput worse?

1. Click **AI coding** to restore the original AI coding scenario.
2. Explain that AI-generated changes might impose additional review or verification work. This is a hypothetical quality-cost scenario, not a general claim about AI.
3. Predict the output if review effort increases by 50%.
4. Set **Extra review effort** to 50%.
5. Compare effective review capacity and output with the original baseline.

**Expected result:** the gross review capacity is 8. Each item now consumes 1.5 times its previous review effort, so the modeled effective capacity is floor(8 / 1.5) = 5 items/week. Whole-stream output becomes 5, lower than the initial baseline of 6. This illustrates how verification burden could offset gains in coding capacity.

**Discuss:** What would responsible review, test design, security analysis, and debugging look like for generated code? Could the review cost decrease if teams produce better-scoped changes or improve test evidence? What would we need to measure?

### Experiment 5: Pace work to the constraint

1. Click **AI coding** to reset additional review effort to zero.
2. With **Unrestricted push**, note output, internal queues, and deferred demand.
3. Predict whether changing admission policy changes weekly output.
4. Select **Pace to constraint**.

| Policy (8-week horizon) | Admitted/week | Output/week | Internal queues | Deferred demand |
|---|---:|---:|---:|---:|
| Unrestricted push | 20 | 8 | 96 | 0 |
| Pace to constraint | 8 | 8 | 0 | 96 |

**Expected result:** under the idealized assumptions, throughput remains 8. The 96 items that would have accumulated within the stream instead remain outside it as deferred demand. The policy did not make those requests disappear.

**Discuss:** Why might limiting work in progress improve attention, lead time, and visibility in practice? What are the risks of keeping too much or too little ready work? In real systems, queues and buffers are essential in some situations because variability exists; zero internal queues here is a modeling artifact.

### Experiment 6: Demand as a constraint

1. Click **Baseline**.
2. Lower **Demand** to 4 items/week, below the smallest stage capacity of 6.
3. Increase implementation capacity to 18 while keeping demand at 4.

**Expected result:** output remains 4 items/week and the limiting factor is Demand. At that point, improving production capacity cannot increase completed work unless demand rises. Even with every stage at 30 in the model, demand at 20 limits output to 20.

**Discuss:** If the constraint is demand or the ability to identify worthwhile opportunities, where could a team redirect effort? Consider discovery, product outcomes, user experience, technical debt, quality, and cost reduction rather than assuming only higher output matters.

## 7. Applying the Theory of Constraints

Introduce or revisit the five focusing steps after students observe the bottleneck moving.

| Step | Question for a software team | Example |
|---|---|---|
| Identify | What most limits our ability to deliver valuable software? | Queue data and blocked time indicate review is limiting flow. |
| Exploit | How can we make better use of current constraint capacity? | Provide review-ready, small changes with meaningful test results; protect reviewers from avoidable interruptions. |
| Subordinate | How should the rest of the system support the constraint? | Pace new work and keep a purposeful buffer instead of maximizing coding activity independently. |
| Elevate | How might we increase or redesign the constraint capacity? | Improve review practice, provide assistance, train additional reviewers, or introduce bounded automated checks after validation. |
| Repeat | Where is the constraint now? | Measure end-to-end flow and quality again; investigate the next limiting factor. |

TOC is more than locating the lowest number on a chart. Real constraints can be technical capacity, policies, specialized knowledge, limited environments, risk approvals, dependencies, attention, or market demand. Identify them with evidence, rather than assuming that code generation is always the limiting activity.

<!-- pagebreak -->

## 8. Student activity: predict, observe, explain

Assign individually or in pairs. Students should make an independent prediction before discussing or using the simulator.

For each experiment, record your prediction, observed constraint, observed weekly output, queue changes, and explanation.

| Experiment | Predicted output and constraint | Observed output and constraint | Explanation |
|---|---|---|---|
| Baseline | | | |
| Discovery/design: 12 to 18 | | | |
| AI coding: 6 to 18 | | | |
| Improve review and verification | | | |
| AI coding + 50% review effort | | | |
| Pace admission to the constraint | | | |
| Demand = 4 | | | |

### Challenge: Improve the system

You are responsible for a team using AI coding assistants. Start at the baseline, choose up to three targeted interventions, and aim for improved end-to-end output without simply generating more work in progress.

Record:

1. Which stage initially limits delivery and what evidence supports that diagnosis?
2. What intervention did you select and why?
3. What happened to throughput, the constraint, and queues?
4. Which quality or security risks could invalidate your improvement?
5. What would you measure in a real team to determine whether the intervention worked?
6. Which human or AI-assisted skills are important for managing the changed system?

As an extension, calculate the cumulative modeled output over eight weeks for the baseline (48 items) and the AI coding scenario (64 items). The additional 16 completed items are a model result, not a measured business benefit.

## 9. Assessment and discussion

### Individual exit ticket

Ask each student to answer independently, without a generative AI tool, in two to three minutes:

1. At the baseline, why does increasing discovery/design capacity leave output unchanged?
2. After implementation improves to 18 items/week, what limits output, and what is the new rate?
3. Identify one human skill and one appropriate AI capability that could help the new constraint. Explain how you would verify improvement.

Expected reasoning: the smallest capacity determines output in this model; review limits output to 8; students should give a plausible skilled intervention with a meaningful verification measure (for example, independent review of test evidence and defects, rather than counting AI comments).

### Suggested rubric (20 points)

| Criterion | Points | Evidence of mastery |
|---|---:|---|
| Identify and calculate | 5 | Correctly identifies constraints and calculates modeled throughput and cumulative output |
| Explain system behavior | 5 | Connects local improvements, queue changes, quality cost, and overall throughput |
| Propose and evaluate | 5 | Targets a constraint with a plausible intervention, guardrails, and measures |
| Reflect and communicate | 5 | Explains reasoning independently, acknowledges model limits, and identifies relevant learning |

### Discussion prompts for faculty and students

- If code generation becomes less expensive, what becomes scarce?
- What might happen if AI increases the amount of code requiring human review?
- What should computer science students be able to do independently before they delegate work to AI?
- How might the activity change if testing, security, product discovery, or customer validation were the constraint?
- Can deployment throughput increase while customer outcomes remain unchanged? Explain.
- Where should programs teach CI/CD, software architecture, test design, code comprehension, observability, and systems thinking?
- What evidence would help distinguish a perceived increase in productivity from a genuine improvement?

## 10. Curriculum connections

| Course / experience | Suggested emphasis |
|---|---|
| Introductory programming | Capacity math, trace the value stream, differentiate working code from useful software, explain reasoning |
| Intermediate programming | Code review, test design, refactoring, independent debugging and safe AI assistance |
| Software engineering / DevOps | CI/CD, flow, work-in-progress limits, quality gates, review policy, system-level measures |
| Capstone or internships | Measure real delivery flow, compare interventions, validate outcomes, and document limitations |

The activity can use a **Know, Do, Show, Explain** progression: know the concepts, manipulate the simulator, show the evidence, and explain the causal reasoning. Novices can learn the model with no AI assistance. More experienced students can evaluate AI-assisted or bounded agentic interventions and compare outcomes.

### Suggested evidence of teaching effectiveness

For a classroom pilot, ask a pre-activity question about tripling coding capacity, then use a variant of the exit ticket after the lab. Score correctness and the quality of justification using a consistent rubric. A delayed transfer question using different stage capacities can check whether students retained the underlying principle. Collect common misconceptions and use them to refine the lesson. Compare independent comprehension, not just successful operation of the simulator.

## 11. Model limitations and responsible interpretation

- **Illustrative values:** All capacities, percentages, and scenario results are invented for teaching, not empirical productivity estimates for AI.
- **Static model:** The system assumes comparable items, stable rates, purely serial processing, zero initial queues, same-week transfers, and no rework loops, randomness, blocking, dependencies, or shared people.
- **Quality cost:** Extra review effort models additional per-item review load only. It does not model defects, escaped bugs, or a full rework process.
- **Throughput is not value:** Completing items is an operational proxy. Product outcomes, reliability, user experience, and risk matter.
- **AI effectiveness is contextual:** A particular tool may save time, add verification effort, or have no useful effect. Actual effects depend on task, skill, team, tool, codebase, and constraints.
- **No automatic inference about staffing:** Do not interpret stage capacity as being equal to headcount or conclude that a job is dispensable. The model highlights activities and capacity, not individuals.
- **Measurement in context:** Use real delivery-flow and quality data, together with stakeholder outcomes, to test interventions.

## 12. References and further reading

- Goldratt, E. M., & Cox, J. *The Goal: A Process of Ongoing Improvement* (3rd revised edition, 2004). Background on the Theory of Constraints and the five focusing steps.
- AWS. [Understanding CI/CD](https://docs.aws.amazon.com/prescriptive-guidance/latest/strategy-cicd-litmus/understanding-cicd.html). Primer on continuous integration and continuous delivery/deployment.
- DORA. [State of AI-assisted Software Development 2025](https://dora.dev/research/2025/dora-report/). Further reading on AI as an organizational amplifier. Use the report to discuss context and measurement, not as a source for the simulator's hypothetical numbers.
