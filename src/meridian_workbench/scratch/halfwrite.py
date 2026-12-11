import sys, tempfile, pathlib


from meridian_workbench.batch import write_quarantine
from meridian_workbench.domain import RejectedRecord, RejectCategory


class Bad:
    def __str__(self): raise RuntimeError("disk full (simulated)")


folder = pathlib.Path(tempfile.mkdtemp())
path = folder / "quarantine.csv"
path.write_text("source,row_number,category,reason,raw\nold,1,MALFORMED,old row,x\n")
rec = RejectedRecord("cases.csv", 2, RejectCategory.MALFORMED, "bad", "raw")
rec2 = RejectedRecord("cases.csv", 3, RejectCategory.MALFORMED, Bad(), "raw")  # reason breaks while writing


try:
    write_quarantine([rec, rec2], path)
except RuntimeError as e:
    print("write failed:", e)
print(sorted(p.name for p in folder.iterdir()))
print(path.read_text().splitlines()[1])
