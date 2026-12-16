from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictFloat, StrictInt, StrictStr, StrictBool
from typing import Any, ClassVar, Dict, List, Optional, Union
from typing import Optional, Set, Any, Dict, List
from typing_extensions import Self




class CountryDistribution(BaseModel):
    """
    CountryDistribution
    """ # noqa: E501
    country_iso_code: Optional[str] = Field(default=None, description=r"*country ISO code*")
    search_volume: Optional[StrictInt] = Field(default=None, description=r"*clickstream-based average monthly search volume rate*. represents the (approximate) number of searches for the given keyword idea based on clickstream. you can learn more about clickstream search volume in [this Help Center article](https://dataforseo.com/help-center/what-is-clickstream-search-volume-and-how-to-get-it-with-dataforseo)")
    percentage: Optional[StrictFloat] = Field(default=None, description=r"*percentage of global search volume*")
    __properties: ClassVar[List[str]] = [
        "country_iso_code", 
        "search_volume", 
        "percentage", 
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

        _dict['country_iso_code'] = self.country_iso_code
        _dict['search_volume'] = self.search_volume
        _dict['percentage'] = self.percentage
        return _dict


    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "country_iso_code": obj.get("country_iso_code"),
            "search_volume": obj.get("search_volume"),
            "percentage": obj.get("percentage"),
        })

        additional_properties = {k: v for k, v in obj.items() if k not in cls.__properties}
        _obj.additional_properties = additional_properties
        return _obj