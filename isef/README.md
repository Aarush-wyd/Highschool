# ISEF Projects Data

Cleaned Regeneron ISEF finalist project metadata for research and high-school science-fair prep.

## What's included

| File | Description |
| --- | --- |
| `data/projects.csv` | All finalist projects (2014–2026) |
| `data/winners.csv` | Projects that received at least one award |
| `data/recent_winners.json` | Award winners from the latest 3 years |
| `data/summary.json` | Counts by year, category, country, and awards |

Fields: `year`, `finalists`, `title`, `category`, `country`, `state`, `province`, `awards`, `award_count`, `is_winner`.

## Quick start

```bash
# Dataset overview
python3 isef/scripts/explore.py summary

# Search titles / finalists / awards
python3 isef/scripts/explore.py search "machine learning" --winners-only --limit 20

# Filter by year + category
python3 isef/scripts/explore.py search --year 2025 --category "Robotics"

# Aggregate stats
python3 isef/scripts/explore.py stats --country "United States" --winners-only
```

## Planned project

Joint 5′UTR + CDS co-design for therapeutic mRNA expression (fully in silico):

- [`projects/utrcds-forge/ONE_PAGER.md`](./projects/utrcds-forge/ONE_PAGER.md)
- [`projects/utrcds-forge/PROJECT_BRIEF.md`](./projects/utrcds-forge/PROJECT_BRIEF.md)

## Notes

- Award fields are empty for **2020** and **2025** in the upstream scrape (projects are still present).
- Abstracts are not included here; use the official abstract pages for full write-ups.

## Source

- Official browse/search: [Society for Science Abstract Search](https://abstracts.societyforscience.org/)
- Compiled public scrape used for this cleanup: [funnymonke0/simple-isef-scraper](https://github.com/funnymonke0/simple-isef-scraper)

Project abstracts and metadata belong to [Society for Science](https://www.societyforscience.org/). This folder redistributes cleaned public search-result fields for educational use.
