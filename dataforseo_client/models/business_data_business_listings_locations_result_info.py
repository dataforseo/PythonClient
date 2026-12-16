from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictFloat, StrictInt, StrictStr, StrictBool
from typing import Any, ClassVar, Dict, List, Optional, Union
from typing import Optional, Set, Any, Dict, List
from typing_extensions import Self




class BusinessDataBusinessListingsLocationsResultInfo(BaseModel):
    """
    BusinessDataBusinessListingsLocationsResultInfo
    """ # noqa: E501
    location_name: Optional[str] = Field(default=None, description=r"*full name of the location*")
    country_iso_code: Optional[str] = Field(default=None, description=r"*ISO country code of the location*")
    business_count: Optional[StrictInt] = Field(default=None, description=r"*number of businesses in this location in our database*")
    __properties: ClassVar[List[str]] = [
        "location_name", 
        "country_iso_code", 
        "business_count", 
        ]

    additional_properties: Dict[str, Any] = Field(default_factory=dict)

    model_config = ConfigDict(
        populate_by_name=True,
        validate_assignment=True,
        protected_namespaces=(),
        coerce_numbers_to_str=True,
    )

    def to_str(self) -> str:
        return pprint.pformat(self.model_dump(by_alias=True))

    def to_json(self) -> str:
        return json.dumps(self.to_dict())

    @classmethod
    def from_json(cls, json_str: str) -> Optional[Self]:
        return cls.from_dict(json.loads(json_str))

    def to_dict(self) -> Dict[str, Any]:
        excluded_fields: Set[str] = set([
        ])

        _dict = {}

        _dict['location_name'] = self.location_name
        _dict['country_iso_code'] = self.country_iso_code
        _dict['business_count'] = self.business_count
        return _dict


    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "location_name": obj.get("location_name"),
            "country_iso_code": obj.get("country_iso_code"),
            "business_count": obj.get("business_count"),
        })

        additional_properties = {k: v for k, v in obj.items() if k not in cls.__properties}
        _obj.additional_properties = additional_properties
        return _obj