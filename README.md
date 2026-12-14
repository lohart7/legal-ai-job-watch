# Legal AI Job Watch

**When should an AI research assistant interrupt someone about a job?**

A listing says “remote.” The employer requires two office days a week. Another listing says “full-time,” but the team works across time zones and sets weekly deadlines. A keyword filter can easily pass the first and bury the second.

I designed a recurring search for legal and AI roles around a different question. *What evidence would justify sending this opportunity to a person today?*

**My role** · Search requirements, prompt refinement, review criteria and evaluation design  
**Portfolio materials** · [Research instructions](research.md) · [Sample alerts](#sample-alerts) · [Python decision rules](watch.py) · [Test scenarios](test_watch.py)

## From a lead to an alert

```mermaid
flowchart TD
    A[Find a lead] --> B{Already reported?}
    B -->|Yes, unchanged| S[Skip quietly]
    B -->|New or changed| C{Employer page checked today?}
    C -->|No| R[Hold for review]
    C -->|Yes| D{Open, remote and eligible?}
    D -->|No| S
    D -->|Unclear| R
    D -->|Yes| E{Strong and timely match?}
    E -->|Yes| F[Send evidence and unknowns]
    E -->|No| S
    E -->|Unclear| R
```

## What changed as I used it

I started with flexible contract work and expanded the search to salaried roles. That exposed a flaw in the original framing. **Employment type tells you very little about control over your calendar.** A contractor can have fixed shifts. A full-time employee can have considerable flexibility.

I separated requirements from preferences. Mandatory office attendance rules a role out. A daily meeting is information to surface. If the posting says nothing about meetings, the alert says so.

| Evidence | Decision | Reason |
| --- | --- | --- |
| Job board says open, employer says closed | Skip | The employer controls applications. |
| Employer lists “remote” and a required office day | Skip | The specific attendance rule settles the question. |
| Employer lists conflicting regions without clarification | Review | Eligibility is unresolved. |
| A credential is preferred and the candidate otherwise qualifies | Keep evaluating | A preference is different from a prerequisite. |
| Same job, newly disclosed pay | Recheck | A material change can justify another alert. |

## Sample alerts

These fictional examples come from the demo. The addresses deliberately use `.invalid`. Dates and application status are simulated.

```text
New match | Contract Review Evaluator at Paper Kite Labs
Contract · $80–95/hour · Fully remote
Fit: Review model answers against contract clauses and write scoring rubrics.
Schedule: Weekly deadlines. Meeting hours unknown.
Credentials: Legal experience required. License preferred.
Posted 2026-06-08 · Verified open 2026-06-10
Apply: https://paperkite.invalid/jobs/42

New match | Legal Product Analyst at Inkstone Systems
Full-time · Undisclosed · Fully remote
Fit: Translate contract review steps into product acceptance tests.
Schedule: 40 hours. Daily team call at 10 a.m. ET.
Credentials: No license requirement listed.
Posted 2026-06-08 · Verified open 2026-06-10
Apply: https://inkstone.invalid/jobs/15
```

## Run the evaluation

Download the repository and run these commands from its folder with Python 3.10 or newer. No packages, API keys or network access are needed.

```sh
python -m unittest -v
python test_watch.py
```

The first command tests 21 scenarios, checks that important details survive formatting and verifies silence when no roles qualify. The second prints the examples above.

The recurring search uses AI to research postings. This public demo isolates the decision that follows research. It takes supplied evidence and returns **ALERT**, **REVIEW** or **SKIP**. It does not browse, maintain a job history or send notifications.

## What the tests leave open

A passing test can show that the rules suppress a known closed role. It cannot show whether an AI correctly recognized a closed application page. To test that step, I’d have two reviewers independently label a set of dated postings, resolve disagreements, then compare the assistant’s decisions with the agreed labels. I’d track both incorrect alerts and missed opportunities, including the reasons for each.
