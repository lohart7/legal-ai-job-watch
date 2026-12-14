"""Replay fictional evidence through a simplified job alert policy. Python 3.10+."""
from dataclasses import dataclass
from datetime import date
from urllib.parse import urlsplit


@dataclass(frozen=True)
class Evidence:
    employer: str
    title: str
    kind: str
    url: str
    rationale: str
    pay: str = "Undisclosed"
    schedule: str = "Unknown"
    credentials: str = "Unknown"
    employer_source: bool | None = None
    checked: date | None = None
    accepting: bool | None = None
    remote: bool | None = None
    eligible: bool | None = None
    strong_fit: bool | None = None
    posted: date | None = None
    exceptional: bool = False
    seen: bool = False
    change: str = ""


def decide(job: Evidence, today: date) -> tuple[str, str]:
    """Return the first decisive reason. Only ALERT goes to the reader."""
    if job.seen and not job.change.strip():
        return "SKIP", "Already reported without a material change"
    page = urlsplit(job.url)
    if job.employer_source is not True or page.scheme != "https" or not page.hostname:
        return "REVIEW", "Find the employer application page"
    if job.checked != today:
        return "REVIEW", "Recheck the application today"
    for value, reason in [
        (job.accepting, "Application closed"),
        (job.remote, "Onsite attendance required"),
        (job.eligible, "Mandatory qualification or location mismatch"),
        (job.strong_fit, "Weak role fit"),
    ]:
        if value is False:
            return "SKIP", reason
    for value, reason in [
        (job.accepting, "Confirm that applications are open"),
        (job.remote, "Resolve remote status"),
        (job.eligible, "Resolve mandatory eligibility"),
        (job.strong_fit, "Assess fit"),
    ]:
        if value is not True:
            return "REVIEW", reason
    if not job.rationale.strip():
        return "REVIEW", "Explain the match"
    if job.posted is None or job.posted > today:
        return "REVIEW", "Check posting date"
    if (today - job.posted).days > 7 and not job.exceptional:
        return "SKIP", "Outside freshness window"
    return "ALERT", "Material update" if job.seen else "New match"


def render(job: Evidence, today: date) -> str:
    status, reason = decide(job, today)
    if status != "ALERT":
        return ""
    return "\n".join([
        f"{reason} | {job.title} at {job.employer}",
        f"{job.kind} · {job.pay} · Fully remote",
        f"Fit: {job.rationale}",
        f"Schedule: {job.schedule}",
        f"Credentials: {job.credentials}",
        f"Posted {job.posted} · Verified open {job.checked}",
        f"Apply: {job.url}",
    ] + ([f"Change: {job.change}"] if job.seen else []))
