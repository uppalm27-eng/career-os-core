"""Offline helpers for transparent job discovery and matching."""
from dataclasses import dataclass
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode
import re

@dataclass(frozen=True)
class Vacancy:
    title: str
    employer: str
    url: str
    location: str = ""
    description: str = ""


def tokens(value: str) -> set[str]:
    return set(re.findall(r"[^\W_]+", value.casefold()))


def canonical_url(url: str) -> str:
    """Remove known marketing parameters; preserve job identifiers."""
    parts = urlsplit(url)
    if parts.scheme.lower() not in {"http", "https"} or not parts.hostname or parts.username or parts.password:
        raise ValueError("Expected an HTTP(S) URL without credentials")
    query = [(k, v) for k, v in parse_qsl(parts.query, keep_blank_values=True)
             if not k.casefold().startswith("utm_") and k.casefold() not in {"gclid", "fbclid"}]
    return urlunsplit((parts.scheme.lower(), parts.netloc.lower(), parts.path or "/", urlencode(sorted(query)), ""))


def deduplicate(vacancies: list[Vacancy]) -> list[Vacancy]:
    """Preserve first occurrence of each canonical vacancy URL."""
    seen = set()
    result = []
    for vacancy in vacancies:
        key = canonical_url(vacancy.url)
        if key not in seen:
            seen.add(key)
            result.append(vacancy)
    return result


def evaluate(vacancy: Vacancy, desired: list[str], excluded_employers: list[str] | None = None) -> dict:
    """Return a transparent keyword coverage score; not a hiring prediction."""
    employer = " ".join(vacancy.employer.casefold().split())
    excluded = employer in {" ".join(e.casefold().split()) for e in (excluded_employers or [])}
    available = tokens(f"{vacancy.title} {vacancy.description}")
    wanted = set().union(*(tokens(item) for item in desired)) if desired else set()
    matched = sorted(wanted & available)
    missing = sorted(wanted - available)
    return {"eligible": not excluded, "score": round(100 * len(matched) / len(wanted), 2) if wanted and not excluded else 0.0,
            "matched": matched, "missing": missing, "reason": "excluded employer" if excluded else "keyword coverage"}
