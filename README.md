# AI-Assisted Software Delivery Bottleneck Lab

**What happens when AI removes a bottleneck?**

An interactive classroom simulation that explores how AI-assisted software development, continuous integration and continuous delivery (CI/CD), and the Theory of Constraints (TOC) influence the flow of software from idea to delivered value.

## Run the lab

[**Launch the interactive simulator**](https://cjudd.github.io/ai-software-delivery-toc/)

The lab runs in a web browser using GitHub Pages. No downloads, installation, account, AI subscription, API keys, or programming are required to participate.

## Why this lab?

AI coding assistants and software-development agents can accelerate implementation and other activities. However, improving the productivity of one activity does not necessarily improve the throughput of the entire software delivery system.

If AI triples coding capacity, can a team deliver three times as much software? Where might the next bottleneck emerge? What skills will become more important as the constraint shifts?

The lab allows students and educators to investigate these questions through hands-on experimentation rather than relying on assumptions about AI productivity.

## What the simulator models

The simulator represents a simplified software delivery value stream:

```mermaid
flowchart LR
    A[Discover / design] --> B[Implementation]
    B --> C[Review]
    C --> D[CI / verify]
    D --> E[Release / operate]
    E --> F[Validate outcomes]
```

Participants can adjust the capacity of each activity, incoming demand, additional review effort, the simulation horizon, and the admission policy. The dashboard shows:

- **Maximum sustainable output:** comparable work items delivered per week.
- **Limiting factor:** the activity or demand that constrains overall throughput.
- **Internal queues:** where waiting work accumulates.
- **Deferred demand:** work that has not entered the delivery stream.

The preset scenarios illustrate how a constraint can shift from implementation to review, verification, outcome validation, or discovery and design.

## Quick start

1. Open the [simulator](https://cjudd.github.io/ai-software-delivery-toc/) and select **Baseline**.
2. Identify the limiting factor and record the maximum sustainable output.
3. Predict what will happen if implementation capacity increases from 6 to 18 items per week.
4. Select **AI coding**. Compare the result with your prediction.
5. Try improving the new bottleneck, one activity at a time.
6. Experiment with extra review effort, demand, and the **Pace to constraint** admission policy. Explain the effect on output and queues.

## Teaching resources

| Resource | Description |
| --- | --- |
| [Instructor guide (PDF)](docs/AI_Software_Delivery_TOC_Instructor_Guide.pdf) | Ready-to-use classroom guide with learning objectives, a lesson plan, guided experiments, student activity, assessment rubric, and discussion prompts. |
| [Instructor guide (Markdown)](docs/AI_Software_Delivery_TOC_Instructor_Guide.md) | Editable source for the instructor guide. |

The lab is designed for computer science and software development students, software engineering and DevOps courses, capstone experiences, and faculty professional development, including the NITIC community. The recommended lesson lasts 50 minutes, with shorter demonstrations and extended lab options described in the guide.

### Learning objectives

After completing the lab, students should be able to:

- Describe the end-to-end software delivery process and the role of CI/CD.
- Identify a system constraint and predict how it can shift.
- Distinguish local productivity from overall throughput and customer value.
- Evaluate how AI assistance, verification effort, and workflow policies affect delivery.
- Apply the Theory of Constraints to propose improvements and explain how they could be validated.
- Reflect on which human skills are needed when AI changes the work.

## Run locally or regenerate the guide

The simulator is a standalone HTML, CSS, and JavaScript application with no backend dependencies. To run your own copy, open `index.html` in a modern web browser. Keep the instructor-guide PDF in the same directory so the guide links work.

If you have the PDF generation script, you can rebuild the guide after editing its Markdown source. The script requires Python 3.10+, Pandoc, and ReportLab.

```bash
python3 -m pip install reportlab
python3 scripts/generate_pdf.py docs/AI_Software_Delivery_TOC_Instructor_Guide.md
```

## Model limitations

All capacities and AI-related improvements are illustrative, not measured productivity estimates. The model simplifies software delivery into sequential activities with stable capacities and comparable work items. Real teams experience variability, dependencies, feedback loops, rework, and competing priorities. Throughput is a proxy for potential value, not a measure of actual customer outcomes.

The simulator does not call a generative AI service. Its purpose is to help learners reason about the system-level effects of potential AI-assisted improvements.

## Further reading

- Eliyahu M. Goldratt and Jeff Cox, *The Goal: A Process of Ongoing Improvement*.
- [Understanding CI/CD — AWS](https://docs.aws.amazon.com/prescriptive-guidance/latest/strategy-cicd-litmus/understanding-cicd.html).
- [State of AI-assisted Software Development 2025 — DORA](https://dora.dev/research/2025/dora-report/).

## Creator

Created by [Christopher M. Judd](https://www.linkedin.com/in/christophermjudd/), Software Development Instructor at Columbus State Community College, Java Champion, author, and former software engineering leader.

Developed for computer science and software development educators, including the NITIC community.
