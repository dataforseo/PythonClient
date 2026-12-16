from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictFloat, StrictInt, StrictStr, StrictBool
from typing import Any, ClassVar, Dict, List, Optional, Union
from typing import Optional, Set, Any, Dict, List
from typing_extensions import Self

from dataforseo_client.models.price_info import PriceInfo



class DeliveryInfo(BaseModel):
    """
    DeliveryInfo
    """ # noqa: E501
    delivery_date_from: Optional[str] = Field(default=None, description=r"*earliest delivery date*. the earliest date when the product can be shipped, in the UTC format: “yyyy-mm-dd hh-mm-ss +00:00”. example: `2019-11-15 12:57:46 +00:00`")
    delivery_date_to: Optional[str] = Field(default=None, description=r"*latest delivery date*. the latest date when the product can be delivered, in the UTC format: “yyyy-mm-dd hh-mm-ss +00:00”. example: `2019-11-15 12:57:46 +00:00`")
    fastest_delivery_date_from: Optional[str] = Field(default=None, description=r"*earliest free delivery date*. the earliest date when the product can be delivered with a fast delivery option, in the UTC format: “yyyy-mm-dd hh-mm-ss +00:00”. example: `2019-11-15 12:57:46 +00:00`")
    fastest_delivery_date_to: Optional[str] = Field(default=None, description=r"*latest free delivery date*. the latest date when the product can be delivered with a fast delivery option, in the UTC format: “yyyy-mm-dd hh-mm-ss +00:00”. example: `2019-11-15 12:57:46 +00:00`")
    delivery_message: Optional[str] = Field(default=None, description=r"*delivery information*. message accompanying the delivery information as posted by the seller")
    delivery_price: Optional[PriceInfo] = Field(default=None, description=r"*price for the delivery*. price of the delivery based on the location you specified in the POST request;. if free delivery is available, the value is `null`")
    __properties: ClassVar[List[str]] = [
        "delivery_date_from", 
        "delivery_date_to", 
        "fastest_delivery_date_from", 
        "fastest_delivery_date_to", 
        "delivery_message", 
        "delivery_price", 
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

        _dict['delivery_date_from'] = self.delivery_date_from
        _dict['delivery_date_to'] = self.delivery_date_to
        _dict['fastest_delivery_date_from'] = self.fastest_delivery_date_from
        _dict['fastest_delivery_date_to'] = self.fastest_delivery_date_to
        _dict['delivery_message'] = self.delivery_message
        _dict['delivery_price'] = self.delivery_price.to_dict() if self.delivery_price else None
        return _dict


    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "delivery_date_from": obj.get("delivery_date_from"),
            "delivery_date_to": obj.get("delivery_date_to"),
            "fastest_delivery_date_from": obj.get("fastest_delivery_date_from"),
            "fastest_delivery_date_to": obj.get("fastest_delivery_date_to"),
            "delivery_message": obj.get("delivery_message"),
            "delivery_price": PriceInfo.from_dict(obj["delivery_price"]) if obj.get("delivery_price") is not None else None,
        })

        additional_properties = {k: v for k, v in obj.items() if k not in cls.__properties}
        _obj.additional_properties = additional_properties
        return _obj