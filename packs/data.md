# Data and machine learning

Analysis, data engineering and ML: 9 skills in 3 packs. `./setup.sh --pack=data` adds them all to the essentials, and each pack below can go on its own. [All packs](README.md)

## Analysis and statistics

`./setup.sh --pack=data/analysis` adds 3 skills: statistics, data science and data quality. It also puts `statistical-analyst` in Claude's skill list, so Claude can use it mid-task without a search.

| Skill | What it does |
|---|---|
| [`data-quality-auditor`](../skills/data-quality-auditor/SKILL.md) | Audit datasets for completeness, consistency, accuracy, and validity. |
| [`senior-data-scientist`](../skills/senior-data-scientist/SKILL.md) | World-class senior data scientist skill specialising in statistical modeling, experiment design, causal inference, and predictive analytics. |
| [`statistical-analyst`](../skills/statistical-analyst/SKILL.md) | Run hypothesis tests, analyze A/B experiment results, calculate sample sizes, and interpret statistical significance with effect sizes. |

## Data engineering and SQL

`./setup.sh --pack=data/engineering` adds 4 skills: pipelines, warehouses, SQL and scraping.

| Skill | What it does |
|---|---|
| [`senior-data-engineer`](../skills/senior-data-engineer/SKILL.md) | Data engineering skill for building scalable data pipelines, ETL/ELT systems, and data infrastructure. |
| [`snowflake-development`](../skills/snowflake-development/SKILL.md) | Use when writing Snowflake SQL, building data pipelines with Dynamic Tables or Streams/Tasks, using Cortex AI functions, creating Cortex Agents, writing... |
| [`sql-database-assistant`](../skills/sql-database-assistant/SKILL.md) | Use when the user asks to write SQL queries, optimize database performance, generate migrations, explore database schemas, or work with ORMs like Prisma... |
| [`universal-scraping-architect`](../skills/universal-scraping-architect/SKILL.md) | Use for web scraping, crawling, document extraction, API parsing, or building validation-heavy data pipelines using Firecrawl or local Python scripts. |

## Machine learning and vision

`./setup.sh --pack=data/ml` adds 2 skills: ML systems and computer vision.

| Skill | What it does |
|---|---|
| [`senior-computer-vision`](../skills/senior-computer-vision/SKILL.md) | Computer vision engineering skill for object detection, image segmentation, and visual AI systems. |
| [`senior-ml-engineer`](../skills/senior-ml-engineer/SKILL.md) | ML engineering skill for productionizing models, building MLOps pipelines, and integrating LLMs. |
