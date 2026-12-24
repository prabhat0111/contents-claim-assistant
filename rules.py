# def apply_rules(items):
#     for item in items:
#         item["needs_review"] = False

#         if item["damage_cause"] == "wear":
#             item["suggested_action"] = "no_action"
#             item["needs_review"] = True

#         if item["category"] == "electronics" and item["suggested_action"] == "no_action":
#             item["suggested_action"] = "inspect"

#         if item["suggested_action"] == "inspect" or item["visibility"] == "partial":
#             item["needs_review"] = True

#     return items

def apply_rules(items):
    for item in items:
        item["needs_review"] = False

        if item["damage_cause"] == "wear":
            item["needs_review"] = True  # a person decides whether it's claimable

        if item["category"] == "electronics" and item["suggested_action"] == "no_action":
            item["suggested_action"] = "inspect"

        if item["suggested_action"] == "inspect" or item["visibility"] == "partial":
            item["needs_review"] = True

    return items