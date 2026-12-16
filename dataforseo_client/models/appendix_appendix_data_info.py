from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictFloat, StrictInt, StrictStr, StrictBool
from typing import Any, ClassVar, Dict, List, Optional, Union
from typing import Optional, Set, Any, Dict, List
from typing_extensions import Self




class AppendixAppendixDataInfo(BaseModel):
    """
    AppendixAppendixDataInfo
    """ # noqa: E501
    user_data: Optional[StrictFloat] = Field(default=None, description=r"")
    errors: Optional[StrictFloat] = Field(default=None, description=r"")
    goto_url_converter: Optional[StrictFloat] = Field(default=None, description=r"")
    status: Optional[StrictFloat] = Field(default=None, description=r"")
    test: Optional[StrictFloat] = Field(default=None, description=r"")
    __properties: ClassVar[List[str]] = [
        "user_data", 
        "errors", 
        "goto_url_converter", 
        "status", 
        "test", 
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

        _dict['user_data'] = self.user_data
        _dict['errors'] = self.errors
        _dict['goto_url_converter'] = self.goto_url_converter
        _dict['status'] = self.status
        _dict['test'] = self.test
        return _dict


    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "user_data": obj.get("user_data"),
            "errors": obj.get("errors"),
            "goto_url_converter": obj.get("goto_url_converter"),
            "status": obj.get("status"),
            "test": obj.get("test"),
        })

        additional_properties = {k: v for k, v in obj.items() if k not in cls.__properties}
        _obj.additional_properties = additional_properties
        return _obj