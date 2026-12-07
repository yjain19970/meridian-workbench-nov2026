# from pathlib import Path
# from meridian_workbench.loaders import load_cases

 
# rows, ledger = load_cases(Path('fixtures/cases_failure.csv'))
# print('input rows:', ledger.input_rows)
# print('accepted:', ledger.accepted)
# print('quarantined:', len(ledger.rejected))
# for r in ledger.rejected:
#     print(r.row_number, r.category, r.reason)


from meridian_workbench.config import load_settings
from meridian_workbench.loaders import load_cases

rows, ledger = load_cases(load_settings().fixtures_dir / "cases_contract_failures.csv")
for number, case in rows:
    print(f"line {number}: {case.case_id}  promised {case.promised_date}")
print("quarantined:", len(ledger.rejected), "of", ledger.input_rows)