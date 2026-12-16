from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictFloat, StrictInt, StrictStr, StrictBool
from typing import Any, ClassVar, Dict, List, Optional, Union
from typing import Optional, Set, Any, Dict, List
from typing_extensions import Self

from dataforseo_client.models.keyword_data_info import KeywordDataInfo



class DataforseoLabsGoogleKeywordSuggestionsLiveResultInfo(BaseModel):
    """
    DataforseoLabsGoogleKeywordSuggestionsLiveResultInfo
    """ # noqa: E501
    se_type: Optional[str] = Field(default=None, description=r"*search engine type*")
    seed_keyword: Optional[str] = Field(default=None, description=r"*keyword in a POST array*")
    seed_keyword_data: Optional[KeywordDataInfo] = Field(default=None, description=r"*keyword data for the seed keyword*. fields in this object are identical to those of the `items` array")
    location_code: Optional[StrictInt] = Field(default=None, description=r"*location code in a POST array*. if there is no data, then the value is_`null`n")
    language_code: Optional[str] = Field(default=None, description=r"*language code in a POST array*. if there is no data, then the value is_`null`n")
    total_count: Optional[StrictInt] = Field(default=None, description=r"*total amount of results in our database relevant to your request*")
    items_count: Optional[StrictInt] = Field(default=None, description=r"*the number of results returned in the `items` array*")
    offset: Optional[StrictInt] = Field(default=None, description=r"*current offset value*")
    offset_token: Optional[str] = Field(default=None, description=r"*offset token for subsequent requests*. you can use the string provided in this field to get the subsequent results of the initial task;. **note:** `offset_token` values are unique for each subsequent task")
    items: Optional[List[Optional[KeywordDataInfo]]] = Field(default=None, description=r"*contains keywords and related data*")
    __properties: ClassVar[List[str]] = [
        "se_type", 
        "seed_keyword", 
        "seed_keyword_data", 
        "location_code", 
        "language_code", 
        "total_count", 
        "items_count", 
        "offset", 
        "offset_token", 
        "items", 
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

        _dict['se_type'] = self.se_type
        _dict['seed_keyword'] = self.seed_keyword
        _dict['seed_keyword_data'] = self.seed_keyword_data.to_dict() if self.seed_keyword_data else None
        _dict['location_code'] = self.location_code
        _dict['language_code'] = self.language_code
        _dict['total_count'] = self.total_count
        _dict['items_count'] = self.items_count
        _dict['offset'] = self.offset
        _dict['offset_token'] = self.offset_token
        items_items = []
        if self.items:
            for _item in self.items:
                if _item:
                    items_items.append(_item.to_dict())
            _dict['items'] = items_items
        return _dict


    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "se_type": obj.get("se_type"),
            "seed_keyword": obj.get("seed_keyword"),
            "seed_keyword_data": KeywordDataInfo.from_dict(obj["seed_keyword_data"]) if obj.get("seed_keyword_data") is not None else None,
            "location_code": obj.get("location_code"),
            "language_code": obj.get("language_code"),
            "total_count": obj.get("total_count"),
            "items_count": obj.get("items_count"),
            "offset": obj.get("offset"),
            "offset_token": obj.get("offset_token"),
            "items": [KeywordDataInfo.from_dict(_item) for _item in obj["items"]] if obj.get("items") is not None else None,
        })

        additional_properties = {k: v for k, v in obj.items() if k not in cls.__properties}
        _obj.additional_properties = additional_properties
        return _obj