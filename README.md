![Ofonime Akpaiso Eset, AI and Backend Engineering Lead, @Jehmni](assets/ofonime-portrait.png)

![Engineering process from design through testing and delivery](assets/intro.svg)

**I build AI systems that businesses can depend on.** I lead AI and backend engineering at **Stargit Solutions**, where I write product requirements and technical specifications, make architecture decisions and lead the team through delivery. I stay hands-on building services and reviewing code in Python, Go, Rust and TypeScript.

**Start with the code** · [How equal scores hid 12 model regressions](https://github.com/Jehmni/evalgate) · [How a Go worker recovers from a crash](https://github.com/Jehmni/durable-workflows)

[LinkedIn](https://www.linkedin.com/in/ofonime-eset/) · [Explore Kinworth](https://kinworth.ai/) · [Try Regem](https://regem.fit/) · [Engineering handbook](https://github.com/Jehmni/architecture-handbook)

```python
class OfonimeEset:
    focus = ("AI reliability", "Backend")
    domains = (
        "Health", "Finance", "Fitness"
    )
    interests = (
        "LLM evaluation", "Vision",
        "Reliability",
    )
```

## 01  /  Professional highlights

- **Engineering leadership.** My engineering career spans 13+ years, from systems analysis and backend development to applied AI. I lead delivery across five products and hire engineers and data scientists.
- **Applied AI.** My work spans computer vision for healthcare, language model evaluation for finance and speech recognition on desktop computers.
- **Research.** I earned an MSc in Artificial Intelligence with Distinction at Manchester Metropolitan University. My research included detecting crop disease from images.

## 02  /  Products I’ve built and led

![Fertily AI – Fertility intelligence](assets/fertily-ai.svg)

**Fertily AI** · Enterprise AI for fertility clinics

I led product specification and engineering for software that brings computer vision and predictive modelling into fertility care. One of the hardest questions was knowing when the software should ask for better input before offering a result.

`Computer vision` `Predictive modelling` `Model evaluation`

![Fertily EMR – Electronic medical records](assets/fertily-emr.svg)

**Fertily EMR** · Clinical software used by fertility teams

I wrote the technical specifications and led delivery across the backend, web and mobile applications. A central design question was how to keep a patient record consistent while several members of the care team work on it.

`Backend architecture` `Workflow orchestration` `Data integrity`

[![Kinworth – Household finance](assets/kinworth.svg)](https://kinworth.ai/)

**[Kinworth](https://kinworth.ai/)** · Financial intelligence for households

I led engineering for a financial copilot that helps households understand their spending and manage shared budgets. My focus was how to tell whether a fluent answer actually gets the numbers right.

`LLM evaluation` `Financial data` `AI reliability`

[![Regem – Fitness and nutrition](assets/regem.svg)](https://regem.fit/)

**[Regem](https://regem.fit/)** · Live fitness and nutrition coach

I led Regem from product requirements through launch. The challenge was making personalisation useful in everyday life. When a workout changes, the person doing it should understand what changed and why.

`Personalisation` `Recommendations` `Product engineering`

![Stribe – Local audio transcription](assets/stribe.svg)

**Stribe** · Internal Windows desktop tool

I built Stribe for colleagues who need a transcript without sending a recording to an external service. The engineering work included packaging speech recognition so someone could use it without a development environment.

`Speech recognition` `Local inference` `Desktop software`

## 03  /  How I lead engineering

I start a product requirements document with the decision a user needs to make. In the technical specification, I define which service owns the result, what can fail and how we will test it. In code review, I look for the test that would catch a future change breaking that promise.

For example, suppose a parcel locker changes its weight limit. An operator still needs to explain why a parcel was accepted last week. Follow that requirement from the [product brief](https://github.com/Jehmni/architecture-handbook/blob/main/specification.md) through the [design decisions](https://github.com/Jehmni/decision-ledger/blob/main/design.md) to the [replay tests](https://github.com/Jehmni/decision-ledger/blob/main/test_decision_ledger.py).

## 04  /  Technology stack

![Backend – Go, Rust, TypeScript and Python. Services – FastAPI, PostgreSQL and Redis. Delivery – Azure, Docker, Terraform and GitHub Actions.](assets/stack.svg)

**AI and machine learning** · PyTorch, scikit-learn, OpenAI, Azure OpenAI, Whisper  
**Retrieval and agents** · LangChain, LangGraph, vector search, tool calling  
**Web and mobile** · React, Next.js, React Native

## 05  /  Selected engineering projects

These independent projects use synthetic data. The results below come from reproducible experiments.

### [Evalgate](https://github.com/Jehmni/evalgate) · AI evaluation and release decisions

Two models both scored **120/144**. The candidate fixed 12 answers and broke 12 others. I built a release check that catches the change, with an API for reviewing unresolved errors.

[Benchmark](https://github.com/Jehmni/evalgate/blob/main/benchmark.json) · [Scoring policy](https://github.com/Jehmni/evalgate/blob/main/gate.py) · [Offline Answer Replay](tools/answer-replay/README.md)

### [Durable Workflows](https://github.com/Jehmni/durable-workflows) · Go and PostgreSQL

What happens when a stalled worker wakes up after its replacement has already finished? The engine rejects the old result. A contention test runs eight workers against 48 two-step jobs.

[Queue](https://github.com/Jehmni/durable-workflows/blob/main/queue.go) · [Recovery tests](https://github.com/Jehmni/durable-workflows/blob/main/queue_test.go)

| Explore | What you can reproduce |
| --- | --- |
| [Evidence Route](https://github.com/Jehmni/evidence-route) | Trace a retrieval agent as it resolves conflicting sources or declines to answer. |
| [Decision Ledger](https://github.com/Jehmni/decision-ledger) | Simulate a rule change while preserving the original decision. |
| [Vision Shift](https://github.com/Jehmni/vision-shift) | Reverse a background cue and watch a classifier fall from 100% accuracy to below 0.1% on synthetic shapes. |

[Decision Ledger walkthrough](tools/decision-ledger/README.md) · [Read the engineering handbook](https://github.com/Jehmni/architecture-handbook)

## 06  /  Engineering notes and labs

![Evaluate, decide, resume, route, retrieve and release](assets/labs.svg)

**[When a flat score hides a regression](notes/README.md)** · A correct answer for one depot can conceal a new error at another. See how a change in the release criterion affects the result.

**[Two workers, one approved job](notes/workers.md)** · A concurrency test shows what a local transaction can guarantee and where a remote side effect changes the problem.

| Question | Reproduce it |
| --- | --- |
| Did a previously correct answer regress? | [Evaluation and replay](labs/evaluation/README.md) |
| Can we explain an earlier decision? | [Versioned rules](labs/decisions/README.md) |
| Can a worker recover after a crash? | [Durable tool workflow](labs/workflow/README.md) |
| When should an inference request fail over? | [Inference routing](labs/gateway/README.md) |
| Which document supports the answer? | [Retrieval and citations](labs/retrieval/README.md) |
| Can we reverse a model release? | [Promotion and rollback](labs/delivery/README.md) |

[Run all six labs](labs/README.md) · [Read the technical specifications](labs/spec.md)

## 07  /  Current focus

I’m exploring how to evaluate AI agents when a correct answer can hide the wrong action, and how to recover interrupted workflows without repeating external effects.

## 08  /  Let’s connect

I’m interested in hands-on engineering leadership, Staff and Principal roles across applied AI, backend engineering and systems architecture.

[Contact me on LinkedIn](https://www.linkedin.com/in/ofonime-eset/)
