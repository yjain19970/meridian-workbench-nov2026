from meridian_workbench.parsing import parse_amount, parse_date, parse_units
from meridian_workbench.errors import MalformedRecord



print("parse_units('١٢') ->", parse_units("١٢"))
print("parse_amount('١٩.٩٩') ->", repr(parse_amount("١٩.٩٩")))
try:
    parse_date("٢٠٢٥-٠٣-٠٧")
except MalformedRecord as error:
    print("parse_date('٢٠٢٥-٠٣-٠٧') refused:", error)


# Eg: class CaseContract(_Contract):
