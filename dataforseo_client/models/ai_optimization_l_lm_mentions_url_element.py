from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictFloat, StrictInt, StrictStr, StrictBool
from typing import Any, ClassVar, Dict, List, Optional, Union
from typing import Optional, Set, Any, Dict, List
from typing_extensions import Self

from dataforseo_client.models.base_ai_optimization_l_lm_mentions_target_element import BaseAiOptimizationLLmMentionsTargetElement



class AiOptimizationLLmMentionsUrlElement(BaseAiOptimizationLLmMentionsTargetElement):
    """
    AiOptimizationLLmMentionsUrlElement
    """ # noqa: E501
    search_scope: Optional[List[Optional[str]]] = Field(default=None, description=r"target domain search scope. optional field. possible values:. any, sources, search_results. default value: any")
    search_filter: Optional[str] = Field(default=None, description=r"target domain search filter. optional field. possible values:. include, exclude. default value: include")
    include_subpaths: Optional[StrictBool] = Field(default=None, description=r"indicates if the subpaths of the target url will be included in the search. optional field. if set to true, all pages whose path starts with the target url path will be included in the search;. default value: false")
    url: Optional[str] = Field(default=None, description=r"target domain. required field if you don’t specify keyword. a domain should be specified without https:// and www.")
    __properties: ClassVar[List[str]] = [
        "search_scope", 
        "search_filter", 
        "include_subpaths", 
        "url", 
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

        _dict['search_scope'] = self.search_scope
        _dict['search_filter'] = self.search_filter
        _dict['include_subpaths'] = self.include_subpaths
        _dict['url'] = self.url
        return _dict


    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "search_scope": obj.get("search_scope"),
            "search_filter": obj.get("search_filter"),
            "include_subpaths": obj.get("include_subpaths"),
            "url": obj.get("url"),
        })

        additional_properties = {k: v for k, v in obj.items() if k not in cls.__properties}
        _obj.additional_properties = additional_properties
        return _obj