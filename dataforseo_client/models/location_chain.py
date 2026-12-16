from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictFloat, StrictInt, StrictStr, StrictBool
from typing import Any, ClassVar, Dict, List, Optional, Union
from typing import Optional, Set, Any, Dict, List
from typing_extensions import Self




class LocationChain(BaseModel):
    """
    LocationChain
    """ # noqa: E501
    card_id: Optional[str] = Field(default=None, description=r"*card identifier*")
    feature_id: Optional[str] = Field(default=None, description=r"*feature identifier*. learn more about the identifier in [this help center article](https://dataforseo.com/help-center/what-is-cid-place-id-feature-id)")
    cid: Optional[str] = Field(default=None, description=r"*client id*. learn more about the identifier in [this help center article](https://dataforseo.com/help-center/what-is-cid-place-id-feature-id)")
    title: Optional[str] = Field(default=None, description=r"*title of the element in the location chain*")
    __properties: ClassVar[List[str]] = [
        "card_id", 
        "feature_id", 
        "cid", 
        "title", 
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

        _dict['card_id'] = self.card_id
        _dict['feature_id'] = self.feature_id
        _dict['cid'] = self.cid
        _dict['title'] = self.title
        return _dict


    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "card_id": obj.get("card_id"),
            "feature_id": obj.get("feature_id"),
            "cid": obj.get("cid"),
            "title": obj.get("title"),
        })

        additional_properties = {k: v for k, v in obj.items() if k not in cls.__properties}
        _obj.additional_properties = additional_properties
        return _obj