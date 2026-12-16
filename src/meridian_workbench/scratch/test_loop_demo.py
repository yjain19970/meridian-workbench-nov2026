import pytest

from meridian_workbench.errors import MalformedRecord
from meridian_workbench.parsing import parse_amount


def test_amount_refuses_these_in_a_loop() -> None:
    for refused in ("1.250", "1,250.00", "19.99", "NaN", "-3.00"):
        with pytest.raises(MalformedRecord):
            parse_amount(refused)

@pytest.mark.parametrize("raw", ["1.250", "1,250.00", "19.99", "NaN", "-3.00"])
def test_amount_refuses_these_one_by_one(raw: str) -> None:
    with pytest.raises(MalformedRecord):
        parse_amount(raw)