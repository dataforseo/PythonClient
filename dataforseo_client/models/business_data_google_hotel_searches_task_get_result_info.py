from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictFloat, StrictInt, StrictStr, StrictBool
from typing import Any, ClassVar, Dict, List, Optional, Union
from typing import Optional, Set, Any, Dict, List
from typing_extensions import Self

from dataforseo_client.models.business_data_google_hotel_searches_item import BusinessDataGoogleHotelSearchesItem



class BusinessDataGoogleHotelSearchesTaskGetResultInfo(BaseModel):
    """
    BusinessDataGoogleHotelSearchesTaskGetResultInfo
    """ # noqa: E501
    keyword: Optional[str] = Field(default=None, description=r"*keyword received in a POST array*. keyword is returned with decoded %## (plus character '+' will be decoded to a space character);. in order to obtain accurate search results, the location name is appended to the keyword automatically")
    location_code: Optional[StrictInt] = Field(default=None, description=r"*location code in a POST array*")
    language_code: Optional[str] = Field(default=None, description=r"*language code in a POST array*")
    check_url: Optional[str] = Field(default=None, description=r"*direct URL to search engine results*. you can use it to make sure that we provided accurate results")
    datetime: Optional[str] = Field(default=None, description=r"*date and time when the result was received*. in the UTC format: “yyyy-mm-dd hh-mm-ss +00:00”. example:. `2019-11-15 12:57:46 +00:00`")
    items_count: Optional[StrictInt] = Field(default=None, description=r"*item types*. the number of items in the `items` array")
    items: Optional[List[Optional[BusinessDataGoogleHotelSearchesItem]]] = Field(default=None, description=r"*array of items*. **note:** this field always equals `null`; use it to facilitate integration and ensure interoperability with the [Hotel Info](/v3/business_data/google/hotel_info/live/advanced/) endpoint")
    __properties: ClassVar[List[str]] = [
        "keyword", 
        "location_code", 
        "language_code", 
        "check_url", 
        "datetime", 
        "items_count", 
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

        _dict['keyword'] = self.keyword
        _dict['location_code'] = self.location_code
        _dict['language_code'] = self.language_code
        _dict['check_url'] = self.check_url
        _dict['datetime'] = self.datetime
        _dict['items_count'] = self.items_count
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
            "keyword": obj.get("keyword"),
            "location_code": obj.get("location_code"),
            "language_code": obj.get("language_code"),
            "check_url": obj.get("check_url"),
            "datetime": obj.get("datetime"),
            "items_count": obj.get("items_count"),
            "items": [BusinessDataGoogleHotelSearchesItem.from_dict(_item) for _item in obj["items"]] if obj.get("items") is not None else None,
        })

        additional_properties = {k: v for k, v in obj.items() if k not in cls.__properties}
        _obj.additional_properties = additional_properties
        return _obj