from decimal import Decimal
from typing import Annotated, Literal

from pydantic import Field, StringConstraints
from pydantic_extra_types.phone_numbers import PhoneNumber

# Client Model related types

ValidClientName = Annotated[str, StringConstraints(min_length=1, max_length=32)]

ValidClientNotes = Annotated[str, StringConstraints(min_length=1, max_length=300)]


# Item Model related types

ValidItemName = Annotated[str, StringConstraints(min_length=1, max_length=100)]

ValidItemDescription = Annotated[str, StringConstraints(min_length=1, max_length=300)]


# JWT token related types

ValidJWTToken = Annotated[str, StringConstraints(min_length=1)]

ValidJWTTokenType = Literal["bearer"]


# Project Model related types

ValidProjectName = Annotated[str, StringConstraints(min_length=1, max_length=100)]

ValidProjectLocation = Annotated[str, StringConstraints(min_length=1, max_length=255)]

ValidProjectDescription = Annotated[str, StringConstraints(min_length=1, max_length=300)]


# User Model related types

ValidUsername = Annotated[str, StringConstraints(min_length=1, max_length=30)]


# Global Types

class PolishNumber(PhoneNumber):
  default_region_code = "PL"
  supported_regions = ["PL"]
  phone_format = "E164"

ValidMoney = Annotated[Decimal, Field(ge=0, max_digits=10, decimal_places=2)]

ResponseDecimal = Annotated[Decimal, Field(max_digits=10, decimal_places=2)]