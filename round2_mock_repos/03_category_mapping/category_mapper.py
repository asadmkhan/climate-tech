from models import (
    CategoryMapper,
    CategoryWarning,
    MappedProductCategory,
    RawProductCategory,
)


CATEGORY_GROUPS = {
    "concrete": "mineral",
    "cement": "mineral",
    "mortar": "mineral",
    "insulation": "envelope",
    "gypsum_board": "envelope",
    "acoustic_panel": "envelope",
    "steel": "metal",
    "aluminum": "metal",
    "timber": "bio_based",
    "clt": "bio_based",
    "paint": "finish",
    "adhesive": "finish",
    "sealant": "finish",
}


def map_product_categories(
    products: list[RawProductCategory],
    mapper: CategoryMapper,
) -> list[MappedProductCategory]:
    results: list[MappedProductCategory] = []

    for product in products:
        warnings: list[CategoryWarning] = []

        raw_value = (product.raw_category or "").strip()

        if not raw_value:
            warnings.append(CategoryWarning.EMPTY_CATEGORY)

        match = mapper.map(raw_value) if raw_value else None

        if match is None and product.fallback_category:
            fallback_value = product.fallback_category.strip()
            match = mapper.map(fallback_value) if fallback_value else None
            warnings.append(CategoryWarning.USED_FALLBACK)

        canonical_category = match.canonical_category if match is not None else None
        confidence = match.confidence if match is not None else 0.0
        category_group = CATEGORY_GROUPS.get(canonical_category)

        if canonical_category is None or category_group is None:
            warnings.append(CategoryWarning.UNKNOWN_CATEGORY)

        if match is not None and confidence < 0.75:
            warnings.append(CategoryWarning.LOW_CONFIDENCE)

        results.append(
            MappedProductCategory(
                id=product.id,
                source=product.source,
                product_name=product.product_name,
                raw_category=product.raw_category,
                canonical_category=canonical_category,
                category_group=category_group,
                confidence=confidence,
                warnings=warnings,
            )
        )

    return results


#     list_mapped_category: list[MappedProductCategory] = []

#     for product in products:
#         cat_group: str | None = None
#         confidence: float = 0.0
#         categoryWarning: list[CategoryWarning] = []
#         cleaned_raw_category = (product.raw_category or "").strip()

#         if not cleaned_raw_category:
#             categoryWarning.append(CategoryWarning.EMPTY_CATEGORY)

#         mapped_category = mapper.map(cleaned_raw_category)

#         if not mapped_category:
#             fallback_category = product.fallback_category

#             if fallback_category:
#                 cleaned_raw_category = product.fallback_category
#                 mapped_category = mapper.map(cleaned_raw_category)
#                 cat_group = category_group.get(mapped_category.canonical_category)

#                 if cat_group:
#                     categoryWarning.append(CategoryWarning.USED_FALLBACK)
#                     confidence = check_confidence_and_add_warning(
#                         product, mapped_category, categoryWarning
#                     )
#                 else:
#                     categoryWarning.append(CategoryWarning.UNKNOWN_CATEGORY)
#             else:
#                 categoryWarning.append(CategoryWarning.UNKNOWN_CATEGORY)

#         else:
#             cat_group = category_group.get(mapped_category.canonical_category)
#             if not cat_group:
#                 categoryWarning.append(CategoryWarning.UNKNOWN_CATEGORY)
#             confidence = check_confidence_and_add_warning(
#                 product, mapped_category, categoryWarning
#             )

#         mapped_category = (
#             getattr(mapped_category, "canonical_category", None) or mapped_category
#         )

#         mapped_category: MappedProductCategory = MappedProductCategory(
#             product.id,
#             product.source,
#             product.product_name,
#             product.raw_category,
#             mapped_category,
#             cat_group,
#             confidence,
#             categoryWarning,
#         )

#         list_mapped_category.append(mapped_category)

#     return list_mapped_category


# def check_confidence_and_add_warning(
#     prod: RawProductCategory, mapped_cat: str | object, warnings: list[CategoryWarning]
# ) -> float:
#     if isinstance(mapped_cat, str):
#         return 0.0
#     else:
#         if mapped_cat.confidence:
#             if mapped_cat.confidence < 0.75:
#                 warnings.append(CategoryWarning.LOW_CONFIDENCE)
#         return mapped_cat.confidence


#     class MappedProductCategory:
# id: str
# source: str
# product_name: str
# raw_category: str | None
# canonical_category: str | None
# category_group: str | None
# confidence: float
# warnings: list[CategoryWarning] = field(default_factory=list)


#     1. Strip whitespace from `raw_category` before mapping.
# 2. Ask the mapper to map the cleaned raw category.
# 3. If the raw category cannot be mapped and `fallback_category` exists, try the fallback category.
# 4. If the fallback category is used, add `CategoryWarning.USED_FALLBACK`.
# 5. If `raw_category` is `None` or empty after stripping, add `CategoryWarning.EMPTY_CATEGORY`.
# 6. If no mapped category can be found, add `CategoryWarning.UNKNOWN_CATEGORY`.
# 7. If the mapper returns a category that has no known group, set `category_group` to `None` and add `CategoryWarning.UNKNOWN_CATEGORY`.
# 8. If the mapped confidence is below `0.75`, keep the mapped category but add `CategoryWarning.LOW_CONFIDENCE`.
# 9. Return one output record per input product.
# 10. Keep output records in the same order as input records.
