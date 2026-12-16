from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictFloat, StrictInt, StrictStr, StrictBool
from typing import Any, ClassVar, Dict, List, Optional, Union
from typing import Optional, Set, Any, Dict, List
from typing_extensions import Self

from dataforseo_client.models.base_serp_api_ai_overview_element_item import BaseSerpApiAiOverviewElementItem
from dataforseo_client.models.ai_mode_ai_overview_reference_info import AiModeAiOverviewReferenceInfo
from dataforseo_client.models.base_serp_api_knowledge_graph_element_item import BaseSerpApiKnowledgeGraphElementItem
from dataforseo_client.models.ai_mode_rectangle_info import AiModeRectangleInfo



class SerpApiKnowledgeGraphAiOverviewItemElementItem(BaseSerpApiKnowledgeGraphElementItem):
    """
    SerpApiKnowledgeGraphAiOverviewItemElementItem
    """ # noqa: E501
    type: Optional[str] = Field(default=None, description=r"type of element")
    page: Optional[StrictInt] = Field(default=None, description=r"*search results page number*. indicates the number of the SERP page on which the element is located")
    position: Optional[str] = Field(default=None, description=r"*the alignment of the element in SERP*. can take the following values:. `left`, `right`")
    xpath: Optional[str] = Field(default=None, description=r"*the [XPath](https://en.wikipedia.org/wiki/XPath) of the element*")
    rectangle: Optional[AiModeRectangleInfo] = Field(default=None, description=r"*rectangle parameters*. contains cartesian coordinates and pixel dimensions of the result's snippet in SERP. equals `null` if `calculate_rectangles` in the POST request is not set to `true`")
    asynchronous_ai_overview: Optional[StrictBool] = Field(default=None, description=r"*indicates whether the element is loaded asynchronously*. if `true`, the `ai_overview` element is loaded asynchronously;. if `false`, the `ai_overview` element is loaded from cache;. to obtain the content of `ai_overview` elements, use the `load_async_ai_overview` parameter in the POST request")
    items: Optional[List[Optional[BaseSerpApiAiOverviewElementItem]]] = Field(default=None, description=r"*contains results featured in the 'hotels_pack' element of SERP*")
    references: Optional[List[Optional[AiModeAiOverviewReferenceInfo]]] = Field(default=None, description=r"*additional references relevant to the item*. includes references to webpages that may have been used to generate the `ai_overview`")
    __properties: ClassVar[List[str]] = [
        "type", 
        "page", 
        "position", 
        "xpath", 
        "rectangle", 
        "asynchronous_ai_overview", 
        "items", 
        "references", 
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

        _dict['type'] = self.type
        _dict['page'] = self.page
        _dict['position'] = self.position
        _dict['xpath'] = self.xpath
        _dict['rectangle'] = self.rectangle.to_dict() if self.rectangle else None
        _dict['asynchronous_ai_overview'] = self.asynchronous_ai_overview
        items_items = []
        if self.items:
            for _item in self.items:
                if _item:
                    items_items.append(_item.to_dict())
            _dict['items'] = items_items
        references_items = []
        if self.references:
            for _item in self.references:
                if _item:
                    references_items.append(_item.to_dict())
            _dict['references'] = references_items
        return _dict


    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "type": obj.get("type"),
            "page": obj.get("page"),
            "position": obj.get("position"),
            "xpath": obj.get("xpath"),
            "rectangle": AiModeRectangleInfo.from_dict(obj["rectangle"]) if obj.get("rectangle") is not None else None,
            "asynchronous_ai_overview": obj.get("asynchronous_ai_overview"),
            "items": [BaseSerpApiAiOverviewElementItem.from_dict(_item) for _item in obj["items"]] if obj.get("items") is not None else None,
            "references": [AiModeAiOverviewReferenceInfo.from_dict(_item) for _item in obj["references"]] if obj.get("references") is not None else None,
        })

        additional_properties = {k: v for k, v in obj.items() if k not in cls.__properties}
        _obj.additional_properties = additional_properties
        return _obj