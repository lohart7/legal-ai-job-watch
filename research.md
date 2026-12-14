# Research instructions and review guide

[Return to the case study](README.md)

This public adaptation uses a fictional candidate. All role details and pay figures in the examples are synthetic.

## A reusable research prompt

> Find newly posted, fully remote US opportunities in legal AI evaluation, contract review and legal product development. Include contract and salaried work. The candidate has experience interpreting commercial agreements, writing evaluation rubrics and testing legal workflows.
>
> Use search results to discover leads. Follow each lead to the employer’s careers site or an application platform linked from it. Confirm today that the specific role accepts applications. Look for a working application path or explicit open status. Stop before submitting any information.
>
> Compare the location, attendance and required qualifications with the candidate brief. Record exact evidence for any restriction. Distinguish required credentials from preferred ones. Never infer flexible hours from a remote label.
>
> Prefer postings from the past seven days. Consider an older discovery only for an unusually strong match that is still open. Compare against the prior alert log. Repeat a role only when a change matters to the decision.
>
> For each strong match, give the employer, title, employment type, pay and units, posting and verification dates, direct application URL, a concrete reason for the match, and known or unknown scheduling and credential requirements. Hold unresolved eligibility questions for review. If nothing qualifies, send no alert.

## Review the evidence before deciding

| Question | Record | Escalate when |
| --- | --- | --- |
| Is this the same opening? | Employer and requisition ID, or canonical link plus title and location | Two links might describe different openings |
| Can someone apply today? | Date, employer URL and observed application status | Page is inaccessible or the application leads to a generic talent pool |
| Could this candidate qualify? | Required location, attendance, credentials and relevant duties | Employer sources conflict or a mandatory condition is unclear |
| Is the timing workable? | Exact hours, time zone and meeting expectations, if stated | A possible conflict needs a person’s judgment |
| Is another alert useful? | Prior alert and the specific change | Only the listing timestamp changed and the job identity is uncertain |

Keep supporting excerpts and review notes separate from the short alert. A reviewer can resolve an ambiguity and run the decision again. A review item produces no candidate notification.

## Worked example · A misleading remote label

**Discovery result** — “Remote legal evaluator. Set your own hours.”

**Fictional employer posting** — “Reviewers may work from home. Attendance at our office every Wednesday is mandatory.”

The role passes a keyword search. The weekly attendance clause sets `remote=False` in the demo, so the result is **SKIP**. If the employer instead mentions occasional gatherings without saying whether attendance is required, record `remote=None` and seek clarification. If gatherings are explicitly optional, continue evaluating the other requirements.

## Boundaries of the demo

The researcher supplies the evidence flags in [watch.py](watch.py). For example, `eligible` combines region and mandatory qualifications, while `strong_fit` requires judgment about the actual work. `seen` and `change` stand in for a history lookup. URL checks cover basic formatting only.

The demo conservatively holds undated postings for review and treats a material update as a reason to reassess an existing role. Neither an exceptional match nor a pay increase overrides a closed application.
