def run(x):
    vendor, number = [str(x.get(k) or "").strip().upper() for k in ("vendor", "number")]
    key = vendor + ":" + number
    if not vendor or not number:
        return {"status": "Missing identity"}
    if key in x.get("seen", []):
        return {"status": "Duplicate", "key": key}
    issues = []
    if x.get("currency") != "INR":
        issues.append("currency")
    scores = x.get("confidence") or []
    if len(scores)!=3 or not all(type(s) in (float,int) and .90 <= s <= 1 for s in scores):
        issues.append("confidence")
    amounts = [x.get(k) for k in ("subtotal","tax","total")]
    if not all(type(n) is int and n>=0 for n in amounts) or amounts[2]<=0 or sum(amounts[:2])!=amounts[2]:
        issues.append("amounts")
    return {"status": "Exception review" if issues else "Ready for review",
            "key": key, "issues": issues}


if __name__ == "__main__":
    import json, sys
    from pathlib import Path
    inputs = json.loads(Path(sys.argv[1] if len(sys.argv)>1 else "sample.json").read_text(encoding="utf8"))
    for item in inputs:
        print(json.dumps(run(item), ensure_ascii=False))
