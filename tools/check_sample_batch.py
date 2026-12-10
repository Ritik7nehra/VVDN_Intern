"""
Python cross-check of the expected findings for 05-document-processing/sample-batch.
Mirrors the rules in powershell/Test-ScanBatch.ps1 so the PowerShell output can be compared.

    python tools/check_sample_batch.py
"""
import csv, hashlib, re
from pathlib import Path

base = Path(__file__).resolve().parents[1] / "05-document-processing"
batch = base / "sample-batch"
meta = {r["FileName"]: r for r in csv.DictReader(open(batch / "metadata.csv"))}
emps = {r["EmployeeID"] for r in csv.DictReader(open(batch / "employee-master.csv"))}
types = {r["DocTypeCode"] for r in csv.DictReader(open(base / "standards" / "document-types.csv"))}
pat = re.compile(r"^(?P<emp>E\d{6})_(?P<type>[A-Z0-9]+)_(?P<date>\d{8})_(?P<seq>\d{2})\.(?P<ext>[A-Za-z0-9]+)$")

seen_keys, seen_hash, out = {}, {}, []
for f in sorted((batch / "incoming").iterdir(), key=lambda p: p.name):
    reasons = []
    m = pat.match(f.name)
    if not m: reasons.append("INVALID_FILENAME")
    if f.suffix.lower() not in (".pdf", ".tif", ".tiff"): reasons.append("INVALID_EXTENSION")
    if f.stat().st_size / 1048576 > 25: reasons.append("FILE_TOO_LARGE")
    row = meta.get(f.name)
    if row is None:
        reasons.append("MISSING_METADATA")
    else:
        if not (row["EmployeeID"].strip() and row["DocType"].strip() and row["ReceivedDate"].strip()):
            reasons.append("MISSING_METADATA")
        else:
            if row["EmployeeID"] not in emps: reasons.append("UNKNOWN_EMPLOYEE")
            if row["DocType"] not in types: reasons.append("INVALID_DOCTYPE")
        try:
            if int(row["DPI"]) < 300 or int(row["QualityScore"]) < 70: reasons.append("LOW_QUALITY")
        except ValueError:
            reasons.append("LOW_QUALITY")
    if m:
        key = (m["emp"], m["type"], m["date"])
        if key in seen_keys: reasons.append("POSSIBLE_DUPLICATE")
        else: seen_keys[key] = f.name
    h = hashlib.sha256(f.read_bytes()).hexdigest()
    if h in seen_hash:
        if "POSSIBLE_DUPLICATE" not in reasons: reasons.append("POSSIBLE_DUPLICATE")
    else:
        seen_hash[h] = f.name
    out.append((f.name, "PASS" if not reasons else "FAIL", ";".join(reasons)))

for n, r, why in out:
    print(f"{r:5} {n:42} {why}")
p = sum(1 for _, r, _ in out if r == "PASS")
print(f"\n{len(out)} files: {p} PASS, {len(out) - p} FAIL, first-pass yield {p/len(out):.1%}")
