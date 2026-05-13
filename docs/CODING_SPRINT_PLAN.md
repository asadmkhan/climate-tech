# Emidat 2-Day Coding Sprint Plan

Goal: prepare for a 15-30 minute live logical coding challenge, likely in Python, with product-engineering discussion around environmental product data.

Do this without AI assistance during practice. Use AI only after a session to review mistakes.

## Priority Order

1. Python list/dict aggregation
2. Data validation with useful errors
3. Sorting, ranking, top N
4. Deduplication and record selection
5. Search/filter logic
6. Simple nested data traversal
7. TypeScript array methods as backup

Do not spend meaningful time on hard LeetCode, dynamic programming, or obscure algorithms for this round.

## Live Coding Loop

Use this sequence every time:

1. Restate the task.
2. Ask 1-2 clarifying questions.
3. Define input and output shape.
4. Write the simplest correct solution.
5. Add small tests or asserts.
6. Handle edge cases.
7. Explain complexity.
8. Connect briefly to product/data quality if relevant.

Example talk track:

> I will group valid records by category, keep sum/count for the average, and track the lowest CO2 product in the same pass. After that I will sort the category summaries by average CO2. The pass over products is O(n), and sorting categories is O(k log k), where k is the number of categories.

## Standard Sample Data

Use this for most drills:

```python
products = [
    {
        "id": "p1",
        "name": "Cement A",
        "manufacturer": "BuildCo",
        "category": "cement",
        "region": "DE",
        "program_operator": "IBU",
        "declared_unit": "kg",
        "standard": "EN15804+A2",
        "lifecycle_boundary": "A1-A3",
        "co2": 120.5,
        "verified": True,
        "published_at": "2025-01-10",
    },
    {
        "id": "p2",
        "name": "Cement B",
        "manufacturer": "BuildCo",
        "category": "cement",
        "region": "FR",
        "program_operator": "INIES",
        "declared_unit": "kg",
        "standard": "EN15804+A2",
        "lifecycle_boundary": "A1-A3",
        "co2": 98.2,
        "verified": True,
        "published_at": "2025-03-12",
    },
    {
        "id": "p3",
        "name": "Steel A",
        "manufacturer": "SteelWorks",
        "category": "steel",
        "region": "DE",
        "program_operator": "EPD International",
        "declared_unit": "kg",
        "standard": "EN15804+A2",
        "lifecycle_boundary": "A1-A3",
        "co2": 300.0,
        "verified": False,
        "published_at": "2024-11-01",
    },
    {
        "id": "p4",
        "name": "Wood A",
        "manufacturer": "Timber GmbH",
        "category": "wood",
        "region": "AT",
        "program_operator": "EPD Norge",
        "declared_unit": "kg",
        "standard": "EN15804+A2",
        "lifecycle_boundary": "A1-A3",
        "co2": 30.0,
        "verified": True,
        "published_at": "2025-02-20",
    },
    {
        "id": "p5",
        "name": "Cement A",
        "manufacturer": "BuildCo",
        "category": "cement",
        "region": "DE",
        "program_operator": "IBU",
        "declared_unit": "kg",
        "standard": "EN15804+A2",
        "lifecycle_boundary": "A1-A3",
        "co2": None,
        "verified": True,
        "published_at": "2023-06-01",
    },
]
```

## Day 1

### Session 1 - Python Warm-Up, 60 Minutes

Create or reuse:

```text
D:\Practices\epd-lab\exercises\02_product_analytics\product_analytics.py
```

Implement these from scratch:

```python
def group_products_by_category(products): ...
def filter_products(products, category=None, region=None, verified=None): ...
def top_n_lowest_co2(products, n): ...
def average_co2_by_category(products): ...
def find_duplicates(products): ...
def validate_product(product): ...
```

Rules:

- Use plain loops first.
- Add asserts after each function.
- Skip products where `co2` is missing or not numeric.
- Keep output deterministic by sorting where useful.

Pass criteria:

- You can explain each function in under 30 seconds.
- You can state time complexity.
- You can name two edge cases.

### Session 2 - Timed Challenge A, 30 Minutes

Problem:

> Given a list of EPD product records, return categories ranked by average CO2 ascending. Ignore records where `co2` is missing or not numeric. Include category, average_co2, count, and lowest_product.

Expected shape:

```python
[
    {"category": "wood", "average_co2": 30.0, "count": 1, "lowest_product": "Wood A"},
    {"category": "cement", "average_co2": 109.35, "count": 2, "lowest_product": "Cement B"},
    {"category": "steel", "average_co2": 300.0, "count": 1, "lowest_product": "Steel A"},
]
```

What to say:

> I will separate validity from aggregation. A product with missing CO2 should not break the whole result; in production I might return a skipped-record count or validation report.

### Session 3 - Validation Drill, 60 Minutes

Implement:

```python
def validate_passport(record):
    ...
```

Required fields:

- `id`
- `name`
- `manufacturer`
- `category`
- `declared_unit`
- `standard`
- `lifecycle_boundary`
- `co2`
- `verified`
- `program_operator`

Return:

```python
{
    "id": "p5",
    "valid": False,
    "errors": ["co2 is required", "co2 must be numeric"]
}
```

Edge cases:

- Empty string
- Missing key
- `co2` is `None`
- `co2` is negative
- `verified` is not boolean

Senior point to mention:

> Validation errors are product value here. Manufacturers need to know what to fix, not just receive a failed request.

### Session 4 - Deduplication Drill, 60 Minutes

Implement:

```python
def deduplicate_products(products):
    ...
```

Duplicate key:

```text
normalized name + normalized manufacturer + region
```

Selection rule:

1. Prefer verified records.
2. Prefer numeric CO2.
3. Prefer latest `published_at`.
4. Prefer lower CO2 only if all above are equal.

Helpers to practice:

```python
def normalize_text(value): ...
def parse_date(value): ...
def record_sort_key(record): ...
```

What to say:

> I am making the ranking rule explicit because hidden deduplication rules become data quality bugs later.

### Session 5 - 30-Minute Story Rehearsal

Practice while standing or recording yourself:

1. Why Emidat?
2. Tell me about B1WEB / Chart Studio.
3. How do you use AI tools responsibly?
4. How do you handle vague requirements?

Keep each answer under 90 seconds.

## Day 2

### Session 1 - Timed Challenge B, 25 Minutes

Problem:

> Build `compare_products(products, baseline_id)` that returns all products in the same category, declared unit, standard, and lifecycle boundary as the baseline. For each product, include percentage difference in CO2 compared with baseline. Exclude missing or invalid CO2. Sort by lowest CO2.

Function:

```python
def compare_products(products, baseline_id):
    ...
```

Expected output fields:

```python
{
    "id": "p2",
    "name": "Cement B",
    "co2": 98.2,
    "difference_percent": -18.51,
    "is_baseline": False,
}
```

Clarifying question to ask:

> Should products with a different declared unit or lifecycle boundary be excluded, or should I return them separately as non-comparable?

Senior product point:

> In EPD data, comparison without guardrails can mislead users. I would rather exclude or clearly mark non-comparable products.

### Session 2 - Usage Analytics, 45 Minutes

Sample event shape:

```python
events = [
    {"user_id": "u1", "type": "search", "category": "cement", "query": "low carbon cement"},
    {"user_id": "u1", "type": "click", "product_id": "p2"},
    {"user_id": "u2", "type": "search", "category": "steel", "query": "rebar"},
    {"user_id": "u3", "type": "search", "category": "cement", "query": "cement"},
]
```

Implement:

```python
def top_searched_categories(events, n): ...
def click_through_rate(events): ...
def searches_without_click(events): ...
```

Product discussion:

> For Atlas, I would track search to product-detail clicks, source-link clicks, comparison starts, exports, and repeated usage by account. That tells us whether data is becoming useful, not just visible.

### Session 3 - Bill Of Materials Calculator, 60 Minutes

Problem:

> Given bill-of-material lines and impact factors, calculate total CO2 and contribution percentage by line.

Input:

```python
bom = [
    {"material": "cement", "quantity": 100, "unit": "kg"},
    {"material": "steel", "quantity": 2, "unit": "tonne"},
]

factors = {
    ("cement", "kg"): 0.12,
    ("steel", "kg"): 2.4,
}
```

Implement:

```python
def calculate_footprint(bom, factors): ...
```

Rules:

- Convert tonne to kg.
- Return missing factor errors.
- Reject negative quantities.
- Include total and line percentages.

What to say:

> I will return both the calculation and errors, because partial results can still be useful for guiding data cleanup.

### Session 4 - Full Mock, 60 Minutes

Run this exactly:

1. 5 minutes: interviewer asks "Tell me about yourself."
2. 5 minutes: "Why Emidat?"
3. 30 minutes: solve one timed challenge.
4. 10 minutes: discuss edge cases and productionizing.
5. 10 minutes: ask your questions.

Use one of:

- `compare_products`
- `deduplicate_products`
- `validate_passport`
- `calculate_footprint`

Mock scoring:

- Did you clarify before coding?
- Did you write tests?
- Did you avoid cleverness?
- Did you handle bad data?
- Did you talk while coding?
- Did you connect the solution to product reality?

### Session 5 - TypeScript Backup, 45 Minutes

Create:

```text
D:\Practices\epd-lab\exercises\07_typescript_backup\filters.ts
```

Implement:

```ts
type Product = {
  id: string;
  name: string;
  category: string;
  region: string;
  co2?: number;
  verified: boolean;
};

function filterProducts(
  products: Product[],
  filters: Partial<Pick<Product, "category" | "region" | "verified">>
): Product[] {
  return products.filter((product) => {
    if (filters.category !== undefined && product.category !== filters.category) return false;
    if (filters.region !== undefined && product.region !== filters.region) return false;
    if (filters.verified !== undefined && product.verified !== filters.verified) return false;
    return true;
  });
}
```

Also practice:

```ts
function topNLowestCo2(products: Product[], n: number): Product[] { ... }
function averageCo2ByCategory(products: Product[]): Record<string, number> { ... }
```

## Mini Python Templates To Memorize

Grouping:

```python
from collections import defaultdict

groups = defaultdict(list)
for item in items:
    groups[item["category"]].append(item)
```

Counting:

```python
from collections import Counter

counts = Counter(item["category"] for item in items)
```

Sorting:

```python
sorted_items = sorted(items, key=lambda item: item["co2"])
```

Validation:

```python
errors = []
if not record.get("name"):
    errors.append("name is required")
```

Numeric guard:

```python
def is_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)
```

Test harness:

```python
def run_tests():
    assert function_name(sample_input) == expected

if __name__ == "__main__":
    run_tests()
    print("ok")
```

## Final Interview Questions

Ask 2-3 only:

1. For the Application Layer team, what is the biggest product uncertainty right now: discovery, data quality, UX, or scaling delivery?
2. For Emidat Atlas, what user behavior tells you the product is succeeding?
3. How do engineers participate in product discovery with product and commercial teams?
4. How do you balance speed with correctness when environmental data needs to be trusted?
5. What does strong ownership look like for this role after three months?

## Final Focus

Winning formula:

> Clean Python data logic + clear communication + product judgment around trust/comparison/data quality + ownership story.

