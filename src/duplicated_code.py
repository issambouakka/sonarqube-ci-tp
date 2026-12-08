def _summarize_items(values):
    items = list(values)
    if not items:
        return {"count": 0, "total": 0.0, "average": 0.0, "min": 0.0, "max": 0.0}
    result = {}
    result["count"] = len(items)
    result["total"] = float(sum(items))
    result["average"] = round(result["total"] / result["count"], 2)
    result["min"] = float(min(items))
    result["max"] = float(max(items))
    result["tax"] = round(result["total"] * 0.20, 2)
    result["net"] = round(result["total"] - result["tax"], 2)
    result["range"] = round(result["max"] - result["min"], 2)
    return result


def summarize_sales(sales):
    return _summarize_items(sales)


def summarize_purchases(purchases):
    return _summarize_items(purchases)