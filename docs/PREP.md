# Emidat Interview Prep - Senior Product Engineer, Application Layer

Prepared on 2026-04-26.

## 1. What Emidat Is Really Building

Emidat is not just an "EPD generator." The stronger framing is:

> Emidat turns verified environmental product data for building materials into a product/data infrastructure layer that manufacturers can use for compliance, sales, procurement, and future Digital Product Passports.

Public signals:

- Website: climate-native product management for construction material manufacturers; create environmental data and turn it into business value.
- Core workflow: collect data from physical production processes, calculate/visualize impact, generate verified EPDs, prepare for CPR/DPP.
- Data moat: Emidat Atlas aggregates 150,000+ EPD/product records from multiple Program Operators and is planned to evolve toward DPP/comparison/API use cases.
- Regulatory tailwind: Construction Products Regulation (CPR), Digital Product Passports (DPPs), EN 15804+A2, ISO 14025/14040/14044/21930.
- Customer pain: traditional EPDs are slow, expensive, consultant-heavy, and hard to scale across hundreds of products.

Sources:

- https://www.emidat.com/
- https://www.emidat.com/about
- https://www.emidat.com/blog/where-to-find-an-epd-or-dpp-the-epd-database-landscape
- https://techcrunch.com/2024/10/29/emidat-is-building-a-tool-to-clean-up-construction-by-automating-environmental-reporting/
- https://www.munich-startup.de/en/106190/emidate-7-questions/

## 2. Role Scorecard

The hiring manager is likely evaluating four things at once:

1. Product ownership: Can you take an ambiguous customer/business problem and shape a useful application?
2. Data/application judgment: Can you make environmental data understandable, comparable, trustworthy, and useful?
3. Delivery in startup conditions: Can you ship without waiting for perfect specs?
4. Communication: Can you think aloud clearly under pressure?

The public job posting says the team will improve Emidat Atlas, build competitive insights, help customers use environmental data as business value, and build DPP applications. It also says the senior engineer owns the full loop: discovery, hypotheses, shipping, measuring.

Tech stack to align with:

- Python, TypeScript
- FastAPI, gRPC
- React
- PostgreSQL, Redis
- Kubernetes, OpenTofu, OpenTelemetry, AWS, Azure
- GitHub Actions, Docker, FluxCD, Linear

Source:

- https://jobs.ashbyhq.com/emidat/f96400d5-e903-4485-bf0c-5d1364ab7090

## 3. GitHub And Public Code Signals

I found no public Emidat application source code or obvious public employee repo that reveals the challenge.

Useful public signals:

- Emidat GitHub org: https://github.com/Emidat
- Public repo: https://github.com/Emidat/ilcdlib
- `Emidat/ilcdlib` is a fork of `cchangelabs/ilcdlib`, a Python library for parsing ILCD XML and converting ILCD/EPD data to openEPD JSON.
- The README emphasizes XML parsing, provider-specific dialects, archive/API inputs, and conversion to a normalized data format.
- `Emidat-Interviews` exists as a GitHub org with zero public repos: https://github.com/Emidat-Interviews. This is a weak signal of private interview infrastructure only, not challenge content.

Interview inference from this:

- Practice structured data transformation, validation, normalization, and aggregation.
- Do not overfocus on algorithms like dynamic programming or graph theory unless they appear naturally in a product/tree/BOM problem.

## 4. Most Likely Live Challenge Themes

The email says 15-30 minutes, logical problem-solving, likely Python for full-stack roles. That points to short data problems, not full app building.

High-probability challenge types:

1. Aggregate environmental records
   - Group by product category, manufacturer, Program Operator, country, or lifecycle stage.
   - Compute count, total GWP, average GWP, min/max, top N.

2. Deduplicate and choose best record
   - Multiple EPDs for same product.
   - Keep latest version, verified record, preferred language, or lowest uncertainty.

3. Validate DPP/EPD completeness
   - Required fields: product name, category, declared unit, GWP, verifier/program operator, validity date.
   - Return both valid records and human-readable validation errors.

4. Join product data with impact factors
   - Given a bill of materials and impact-factor table, calculate total project/product footprint.
   - Handle missing factors, unit conversions, and rounding.

5. Compare products fairly
   - Only compare same declared unit/category/lifecycle boundary.
   - Sort by GWP and flag non-comparable items.

6. Parse nested lifecycle data
   - Given modules like A1, A2, A3, C1-C4, D, sum selected stages.
   - Possibly tree-like components in a product model.

Less likely in the first challenge:

- Hard dynamic programming
- Complex graph shortest paths
- Full FastAPI/React implementation
- Database migrations
- Kubernetes/OpenTofu details

## 5. Interview Talk Track

One-minute role fit:

"What attracts me is that this is product engineering with real data complexity. I like building from ambiguity: understanding the user problem, turning it into a small shippable product slice, and instrumenting whether it works. Emidat sits at a useful intersection for me: Python/TypeScript product work, B2B workflow complexity, and a climate/construction domain where better data can change business decisions."

Project story structure:

1. Context: business/user problem.
2. Ambiguity: what was unclear at the beginning.
3. Ownership: how you shaped the plan, tradeoffs, and delivery.
4. Technical depth: architecture, data model, API/frontend decisions, reliability.
5. Outcome: shipped result, measured effect, lessons.

Questions to ask them:

- "For Application Layer, what is the biggest unknown right now: user discovery, data quality, workflow design, or distribution of the Atlas/DPP product?"
- "What does a great first 90 days look like for this role?"
- "How do engineers at Emidat participate in product discovery and customer conversations?"
- "For Atlas and competitive insights, what makes product data trustworthy enough to compare?"
- "Where does the team feel the highest technical risk today: data ingestion, normalization, verification, performance, or UX?"

## 6. Local Repo Observations

Current folder: `D:\Practices\epd-lab`

You already started the right kind of warm-up:

- `Counter`
- sorting
- grouping by category
- aggregation
- dataclasses
- list/dict transformations

Small fixes to keep your live-coding style clean:

- `productList: Product` should be `productList: list[Product]`.
- If a function advertises `dict`, return `dict(defaultdict_value)` instead of a `defaultdict`.
- Avoid `itertools.groupby` unless the input is sorted by the same key first.
- Keep function names and variables plain: `products`, `grouped`, `total_gwp`.
- Fix encoding in sample data: `Okobaudat` or proper `Oekobaudat`; avoid broken text in examples.
- Add simple asserts after every function. In a live challenge, tests show senior discipline.

Recommended local exercise structure:

- `exercises/02_epd_aggregation`
- `exercises/03_bom_calculator`
- `exercises/04_dpp_validator`
- `exercises/05_versioned_records`
- `exercises/06_timed_mock`

## 7. Two-Day Practice Plan

### Day 1 - Build Domain Fluency And Python Muscle

09:00-09:45 - Company/domain briefing

- Read the Emidat website, About page, Atlas blog, and job posting.
- Write a 5-sentence summary from memory.
- Memorize: EPD, LCA, PCF, DPP, CPR, EN 15804+A2, Program Operator, declared unit, GWP.

09:45-10:30 - Interview pitch and project story

- Prepare one strong project story using the structure above.
- Prepare one failure/learning story.
- Prepare one "ambiguous problem to shipped feature" story.

10:45-12:15 - Python data structures drill

- Rebuild `01_warmup` from scratch without looking.
- Must use: dataclass, list of dicts, `Counter`, `defaultdict`, `sorted`, `min/max`, `sum`, `enumerate`, `zip`.
- Add 5 asserts.

13:15-14:30 - Exercise 02: EPD aggregation

Problem:

- Input: records with `product_id`, `category`, `program_operator`, `gwp`, `declared_unit`.
- Output: category summary with count, total GWP, average GWP, best product, worst product.
- Edge cases: empty input, missing GWP, inconsistent units.

14:45-16:00 - Exercise 03: Bill of materials calculator

Problem:

- Input: materials with quantity/unit and factor table with kgCO2e per unit.
- Output: total footprint and line-level contribution percentages.
- Edge cases: missing factor, negative quantity, unit conversion kg/tonne.

16:15-17:15 - Exercise 04: DPP validator

Problem:

- Input: product passport dictionaries.
- Output: `valid_records`, `errors_by_product_id`.
- Required fields: product name, manufacturer, declared unit, GWP, verifier, valid until.
- Edge cases: expired declaration, empty product name, non-numeric GWP.

19:00-20:00 - Communication rehearsal

- Explain one solution out loud as if paired with Tom/Andrei.
- Use this order: restate, assumptions, simple solution, edge cases, tests, complexity.

20:00-20:30 - Review mistakes

- List 5 mistakes you made today.
- Convert each into a live-coding rule.

### Day 2 - Timed Mocks And Senior Product Framing

09:00-09:30 - Warm-up without AI

- Open editor with AI disabled.
- Solve one 15-minute aggregation problem.
- Talk aloud the whole time.

09:30-10:30 - Exercise 05: Versioned EPD records

Problem:

- Input: many declarations for same product, each with `version`, `published_at`, `verified`, `language`, `source`.
- Output: best declaration per product.
- Ranking: verified first, latest date, preferred language `en`, then source priority.

10:45-11:45 - Exercise 06: Comparison guardrails

Problem:

- Given product records, return comparable groups only.
- Products are comparable only if category, declared unit, lifecycle boundary, and standard match.
- Sort each group by GWP and mark the lowest-carbon product.

12:30-13:30 - Product/system discussion prep

Prepare a short architecture explanation for:

- Atlas search/comparison product.
- Data ingestion from EPD databases or manufacturer uploads.
- Normalization layer.
- FastAPI endpoints.
- PostgreSQL tables.
- Redis cache for search/filter results.
- React UI for comparison.
- OTel instrumentation for product usage.

13:45-14:30 - TypeScript backup drill

- Define interfaces for `Product`, `EPDRecord`, `ValidationError`.
- Implement aggregation with `reduce`.
- Implement sorting/filtering.
- Do not spend more than 45 minutes; Python is the higher-probability path.

14:45-16:15 - Full mock interview

- 10 min: role goals and project story.
- 30 min: live challenge.
- 10 min: discuss tradeoffs, tests, and product implications.
- 10 min: ask your prepared questions.

16:30-17:30 - Final polish

- Clean editor setup.
- Prepare a blank scratch file.
- Keep a mini test template ready:

```python
def run_tests() -> None:
    assert function_name(sample_input) == expected

if __name__ == "__main__":
    run_tests()
```

19:00-20:00 - Low-stress final pass

- Reread your role pitch.
- Reread the domain glossary.
- Solve one easy problem only.
- Stop. Sleep matters more than another hard problem.

## 8. Live Coding Rules

Use this exact loop:

1. Restate the problem in one sentence.
2. Ask 1-2 clarifying questions.
3. Define input/output types.
4. Write the simplest correct solution.
5. Add tests immediately.
6. Handle edge cases.
7. Mention complexity.
8. Connect to product reality if relevant.

Example product-reality line:

"In production I would also keep the invalid records and validation reasons, because in this domain data quality feedback is part of the product, not just an exception path."

## 9. What To Avoid

- Do not silently code for 10 minutes.
- Do not start with over-engineered classes unless the problem asks for them.
- Do not use AI assistance in prep after this plan, because they explicitly asked to see your thought process.
- Do not chase obscure algorithms. Get excellent at clear transformations over messy records.
- Do not claim domain expertise you do not have. Show curiosity and fast learning instead.

