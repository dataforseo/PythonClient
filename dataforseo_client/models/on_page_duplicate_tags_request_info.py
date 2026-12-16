from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictFloat, StrictInt, StrictStr, StrictBool
from typing import Any, ClassVar, Dict, List, Optional, Union
from typing import Optional, Set, Any, Dict, List
from typing_extensions import Self




class OnPageDuplicateTagsRequestInfo(BaseModel):
    """
    OnPageDuplicateTagsRequestInfo
    """ # noqa: E501
    id: Optional[str] = Field(default=None, description=r"*ID of the task*. **required field**. you can get this ID in the response of the [Task POST](https://docs.dataforseo.com/v3/on_page/task_post/) endpoint. example:. '07131248-1535-0216-1000-17384017ad04'")
    type: Optional[str] = Field(default=None, description=r"type of element")
    accumulator: Optional[str] = Field(default=None, description=r"*tag value*. optional field. specify a title or description here if you want to receive a list of duplicate pages that contains this tag")
    limit: Optional[StrictInt] = Field(default=None, description=r"*the maximum number of returned pages*. optional field. default value: `100`. maximum value: `1000`")
    offset: Optional[StrictInt] = Field(default=None, description=r"*offset in the results array of returned pages*. optional field. default value: `0`. maximum value: `2000000`. if you specify the `10` value, the first ten pages in the results array will be omitted and the data will be provided for the successive pages")
    tag: Optional[str] = Field(default=None, description=r"*user-defined task identifier*. optional field. *the character limit is 255*. you can use this parameter to identify the task and match it with the result. you will find the specified `tag` value in the `data` object of the response")
    __properties: ClassVar[List[str]] = [
        "id", 
        "type", 
        "accumulator", 
        "limit", 
        "offset", 
        "tag", 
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

        _dict['id'] = self.id
        _dict['type'] = self.type
        _dict['accumulator'] = self.accumulator
        _dict['limit'] = self.limit
        _dict['offset'] = self.offset
        _dict['tag'] = self.tag
        return _dict


    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "id": obj.get("id"),
            "type": obj.get("type"),
            "accumulator": obj.get("accumulator"),
            "limit": obj.get("limit"),
            "offset": obj.get("offset"),
            "tag": obj.get("tag"),
        })

        additional_properties = {k: v for k, v in obj.items() if k not in cls.__properties}
        _obj.additional_properties = additional_properties
        return _obj