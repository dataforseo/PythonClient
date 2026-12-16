from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictFloat, StrictInt, StrictStr, StrictBool
from typing import Any, ClassVar, Dict, List, Optional, Union
from typing import Optional, Set, Any, Dict, List
from typing_extensions import Self

from dataforseo_client.models.screenshot_item import ScreenshotItem



class OnPagePageScreenshotResultInfo(BaseModel):
    """
    OnPagePageScreenshotResultInfo
    """ # noqa: E501
    crawl_progress: Optional[str] = Field(default=None, description=r"*status of the crawling session*. possible values: `in_progress`, `finished`")
    error_message: Optional[str] = Field(default=None, description=r"*error message*. if the `url` you indicated returns a 404 status code or is not a valid URL, you will obtain `'error_message':'Screenshot is empty'`. if no error is encountered, the value will be `null`")
    items_count: Optional[StrictInt] = Field(default=None, description=r"*number of items in the results array*")
    items: Optional[List[Optional[ScreenshotItem]]] = Field(default=None, description=r"*items array*")
    __properties: ClassVar[List[str]] = [
        "crawl_progress", 
        "error_message", 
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

        _dict['crawl_progress'] = self.crawl_progress
        _dict['error_message'] = self.error_message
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
            "crawl_progress": obj.get("crawl_progress"),
            "error_message": obj.get("error_message"),
            "items_count": obj.get("items_count"),
            "items": [ScreenshotItem.from_dict(_item) for _item in obj["items"]] if obj.get("items") is not None else None,
        })

        additional_properties = {k: v for k, v in obj.items() if k not in cls.__properties}
        _obj.additional_properties = additional_properties
        return _obj