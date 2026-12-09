# from pathlib import Path
# from meridian_workbench.loaders import load_cases

 
# rows, ledger = load_cases(Path('fixtures/cases_failure.csv'))
# print('input rows:', ledger.input_rows)
# print('accepted:', ledger.accepted)
# print('quarantined:', len(ledger.rejected))
# for r in ledger.rejected:
#     print(r.row_number, r.category, r.reason)


# from meridian_workbench.config import load_settings
# from meridian_workbench.loaders import load_cases

# rows, ledger = load_cases(load_settings().fixtures_dir / "cases_contract_failures.csv")
# for number, case in rows:
#     print(f"line {number}: {case.case_id}  promised {case.promised_date}")
# print("quarantined:", len(ledger.rejected), "of", ledger.input_rows)






# from decimal import Decimal
# from pydantic import BaseModel, Field, ValidationError


# class InventoryContract(BaseModel):
#     sku: str = Field(pattern=r"^SKU-\d{3}$")
#     units_on_hand: int = Field(ge=0, le=100_000)
#     unit_value: Decimal = Field(ge=0, max_digits=9, decimal_places=2)


# data = {"sku": "SKU-101", "units_on_hand": 12, "unit_value": Decimal('1.50')}

# print("lax   :", InventoryContract.model_validate(data))

# try:
#     InventoryContract.model_validate(data, strict=True)
# except ValidationError as error:
#     print("strict:", error.error_count(), "errors")
#     for item in error.errors():
#         print("  ", item["loc"][0], "->", item["msg"])




from meridian_workbench.config import load_settings
from meridian_workbench.loaders import load_cases

rows, ledger = load_cases(load_settings().fixtures_dir / "cases_contract_failures.csv")
print("accepted:", [case.case_id for _, case in rows])
for r in ledger.rejected:
    print(f"line {r.row_number}  {r.category:<9}  {r.reason}")
print("input", ledger.input_rows, "= accepted", ledger.accepted, "+ quarantined", len(ledger.rejected))