from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictFloat, StrictInt, StrictStr, StrictBool
from typing import Any, ClassVar, Dict, List, Optional, Union
from typing import Optional, Set, Any, Dict, List
from typing_extensions import Self




class AbsoluteItems(BaseModel):
    """
    AbsoluteItems
    """ # noqa: E501
    geo_id: Optional[str] = Field(default=None, description=r"*location identifier*. you can use this field for matching obtained results with location parameters specified in the request. see the full list of available locations with their `geo_id` [here](/v3/keywords_data/dataforseo_trends/locations/) or by making a separate request to `https://api.dataforseo.com/v3/keywords_data/dataforseo_trends/locations`. example:. `US-NY`")
    geo_name: Optional[str] = Field(default=None, description=r"*location name*. you can use this field for matching obtained results with location parameters specified in the request. see the full list of available locations with their `geo_name` [here](/v3/keywords_data/dataforseo_trends/locations/) or by making a separate request to `https://api.dataforseo.com/v3/keywords_data/dataforseo_trends/locations`. example:. `Andorra`")
    values: Optional[List[Optional[str]]] = Field(default=None, description=r"*contains data on relative keyword popularity by country or region*")
    __properties: ClassVar[List[str]] = [
        "geo_id", 
        "geo_name", 
        "values", 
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

        _dict['geo_id'] = self.geo_id
        _dict['geo_name'] = self.geo_name
        _dict['values'] = self.values
        return _dict


    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "geo_id": obj.get("geo_id"),
            "geo_name": obj.get("geo_name"),
            "values": obj.get("values"),
        })

        additional_properties = {k: v for k, v in obj.items() if k not in cls.__properties}
        _obj.additional_properties = additional_properties
        return _obj