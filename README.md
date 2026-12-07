# Career OS Core

Version 0.1.0 — an experimental, dependency-free Python toolkit for transparent career opportunity processing. This is a standalone implementation inspired by a private Career OS project, not a release of the private repository.

## What it does

- Represents vacancies using a lightweight data model.
- Normalizes HTTP(S) vacancy URLs, preserving job IDs while removing known tracking parameters.
- Deduplicates vacancies by normalized URL.
- Scores user-specified keyword coverage and returns matched and missing terms, with optional employer exclusions.

No API keys, live employer data, scraping, external requests, personal profiles, or application submission are included. Scores are simple keyword heuristics, not hiring predictions or AI assessments. URL normalization is intended for public vacancy URLs, not signed URLs. This prototype is not a production-ready agent framework.

## Quick start (Python 3.11+)

```python
from career_core import Vacancy, evaluate

vacancy = Vacancy('Growth Lead', 'Example Company', 'https://example.org/jobs/42', description='Marketing and partnerships')
print(evaluate(vacancy, ['growth', 'marketing', 'finance']))
```

Run the tests from the project root:

```sh
python -m unittest discover -s tests -v
```

## Roadmap

Potential future work: provider adapters for public vacancies, configurable scoring, typed workflow interfaces, and human-reviewed application preparation. These features are not implemented in this version.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Use synthetic data and never include credentials or personal candidate information.

## License

MIT — see [LICENSE](LICENSE).
