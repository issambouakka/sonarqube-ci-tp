def summarize_sales(sales):
    items = list(sales)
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


def summarize_purchases(purchases):
    items = list(purchases)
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