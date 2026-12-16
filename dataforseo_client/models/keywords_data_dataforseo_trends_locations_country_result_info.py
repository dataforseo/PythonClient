from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictFloat, StrictInt, StrictStr, StrictBool
from typing import Any, ClassVar, Dict, List, Optional, Union
from typing import Optional, Set, Any, Dict, List
from typing_extensions import Self




class KeywordsDataDataforseoTrendsLocationsCountryResultInfo(BaseModel):
    """
    KeywordsDataDataforseoTrendsLocationsCountryResultInfo
    """ # noqa: E501
    location_code: Optional[StrictInt] = Field(default=None, description=r"*location code*")
    location_name: Optional[str] = Field(default=None, description=r"*full name of the location*")
    location_code_parent: Optional[StrictInt] = Field(default=None, description=r"*the code of the superordinate location*. example:. `'location_code': 9041134,'location_name': 'Vienna International Airport,Lower Austria,Austria','location_code_parent': 20044`. where `location_code_parent` corresponds to:. `'location_code': 20044,'location_name': 'Lower Austria,Austria'`")
    country_iso_code: Optional[str] = Field(default=None, description=r"*ISO country code of the location*")
    location_type: Optional[str] = Field(default=None, description=r"*location type*. possible values according to [Google’s target types](https://developers.google.com/adwords/api/docs/appendix/geotargeting)")
    geo_id: Optional[str] = Field(default=None, description=r"*DataForSEO trends location identifier*. you can use this field for matching obtained results with the `location_code` parameter specified in the request")
    __properties: ClassVar[List[str]] = [
        "location_code", 
        "location_name", 
        "location_code_parent", 
        "country_iso_code", 
        "location_type", 
        "geo_id", 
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

        _dict['location_code'] = self.location_code
        _dict['location_name'] = self.location_name
        _dict['location_code_parent'] = self.location_code_parent
        _dict['country_iso_code'] = self.country_iso_code
        _dict['location_type'] = self.location_type
        _dict['geo_id'] = self.geo_id
        return _dict


    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "location_code": obj.get("location_code"),
            "location_name": obj.get("location_name"),
            "location_code_parent": obj.get("location_code_parent"),
            "country_iso_code": obj.get("country_iso_code"),
            "location_type": obj.get("location_type"),
            "geo_id": obj.get("geo_id"),
        })

        additional_properties = {k: v for k, v in obj.items() if k not in cls.__properties}
        _obj.additional_properties = additional_properties
        return _obj