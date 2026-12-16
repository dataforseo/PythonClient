from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictFloat, StrictInt, StrictStr, StrictBool
from typing import Any, ClassVar, Dict, List, Optional, Union
from typing import Optional, Set, Any, Dict, List
from typing_extensions import Self




class SearchResults(BaseModel):
    """
    SearchResults
    """ # noqa: E501
    title: Optional[str] = Field(default=None, description=r"*the domain name or title of the quoted source*")
    url: Optional[str] = Field(default=None, description=r"*URL of the quoted source*")
    date: Optional[str] = Field(default=None, description=r"*publishing date*. date when the page appearing in the search result was published or indexed.  in the UTC format: “yyyy-mm-dd hh-mm-ss +00:00”")
    snippet: Optional[str] = Field(default=None, description=r"*text snippet in the search result*")
    __properties: ClassVar[List[str]] = [
        "title", 
        "url", 
        "date", 
        "snippet", 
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

        _dict['title'] = self.title
        _dict['url'] = self.url
        _dict['date'] = self.date
        _dict['snippet'] = self.snippet
        return _dict


    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "title": obj.get("title"),
            "url": obj.get("url"),
            "date": obj.get("date"),
            "snippet": obj.get("snippet"),
        })

        additional_properties = {k: v for k, v in obj.items() if k not in cls.__properties}
        _obj.additional_properties = additional_properties
        return _obj