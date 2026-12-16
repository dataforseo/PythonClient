from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictFloat, StrictInt, StrictStr, StrictBool
from typing import Any, ClassVar, Dict, List, Optional, Union
from typing import Optional, Set, Any, Dict, List
from typing_extensions import Self

from dataforseo_client.models.sources import Sources
from dataforseo_client.models.items_search_results import ItemsSearchResults
from dataforseo_client.models.monthly_searches_info import MonthlySearchesInfo
from dataforseo_client.models.brand_entities import BrandEntities



class AiOptimizationLlmMentionsSearchMentionsLiveItem(BaseModel):
    """
    AiOptimizationLlmMentionsSearchMentionsLiveItem
    """ # noqa: E501
    platform: Optional[str] = Field(default=None, description=r"platform received in a POST array")
    model_name: Optional[str] = Field(default=None, description=r"name of the AI model from which the data was retrievedNote: for the google platform type, the value is always google_ai_overview")
    location_code: Optional[StrictInt] = Field(default=None, description=r"location code in a POST array")
    language_code: Optional[str] = Field(default=None, description=r"language code in a POST array")
    question: Optional[str] = Field(default=None, description=r"relevant question")
    answer: Optional[str] = Field(default=None, description=r"relevant answer in markdown formatcontent of the result formatted in the markdown markup language")
    sources: Optional[List[Optional[Sources]]] = Field(default=None, description=r"array of sourcesthe sources the model cited or relied on in its final answerlearn more about the sources and how to retrieve LLM citation data at our Help Center")
    search_results: Optional[List[Optional[ItemsSearchResults]]] = Field(default=None, description=r"array of search resultsall web search outputs the model retrieved when looking up information, including duplicates and unused entriesNote: available only for chat_gpt")
    ai_search_volume: Optional[StrictInt] = Field(default=None, description=r"current AI search volume rate of a keywordlearn more about this metric here")
    monthly_searches: Optional[List[Optional[MonthlySearchesInfo]]] = Field(default=None, description=r"monthly AI search volume ratesarray of objects with AI search volume rates in a certain month of a year")
    first_response_at: Optional[str] = Field(default=None, description=r"date and time when the response data was first recordedin the UTC format: “yyyy-mm-dd hh-mm-ss +00:00”example:2025-10-21 06:25:30 +00:00")
    last_response_at: Optional[str] = Field(default=None, description=r"date and time when the response data was last updatedin the UTC format: “yyyy-mm-dd hh-mm-ss +00:00”example:2025-10-21 06:25:30 +00:00")
    brand_entities: Optional[List[Optional[BrandEntities]]] = Field(default=None, description=r"array of brand entitiescontains information on brands mentioned in the responseNote: available only for chat_gpt")
    fan_out_queries: Optional[List[Optional[str]]] = Field(default=None, description=r"array of fan-out queriescontains related search queries derived from the main query to provide a more comprehensive responseNote: available only for chat_gpt")
    is_web_search_based: Optional[StrictBool] = Field(default=None, description=r"indicates whether the response was generated using web search resultsif true, the model retrieved live web search results to produce the responseif false, the response was generated from the model's internal knowledge")
    __properties: ClassVar[List[str]] = [
        "platform", 
        "model_name", 
        "location_code", 
        "language_code", 
        "question", 
        "answer", 
        "sources", 
        "search_results", 
        "ai_search_volume", 
        "monthly_searches", 
        "first_response_at", 
        "last_response_at", 
        "brand_entities", 
        "fan_out_queries", 
        "is_web_search_based", 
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

        _dict['platform'] = self.platform
        _dict['model_name'] = self.model_name
        _dict['location_code'] = self.location_code
        _dict['language_code'] = self.language_code
        _dict['question'] = self.question
        _dict['answer'] = self.answer
        sources_items = []
        if self.sources:
            for _item in self.sources:
                if _item:
                    sources_items.append(_item.to_dict())
            _dict['sources'] = sources_items
        search_results_items = []
        if self.search_results:
            for _item in self.search_results:
                if _item:
                    search_results_items.append(_item.to_dict())
            _dict['search_results'] = search_results_items
        _dict['ai_search_volume'] = self.ai_search_volume
        monthly_searches_items = []
        if self.monthly_searches:
            for _item in self.monthly_searches:
                if _item:
                    monthly_searches_items.append(_item.to_dict())
            _dict['monthly_searches'] = monthly_searches_items
        _dict['first_response_at'] = self.first_response_at
        _dict['last_response_at'] = self.last_response_at
        brand_entities_items = []
        if self.brand_entities:
            for _item in self.brand_entities:
                if _item:
                    brand_entities_items.append(_item.to_dict())
            _dict['brand_entities'] = brand_entities_items
        _dict['fan_out_queries'] = self.fan_out_queries
        _dict['is_web_search_based'] = self.is_web_search_based
        return _dict


    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "platform": obj.get("platform"),
            "model_name": obj.get("model_name"),
            "location_code": obj.get("location_code"),
            "language_code": obj.get("language_code"),
            "question": obj.get("question"),
            "answer": obj.get("answer"),
            "sources": [Sources.from_dict(_item) for _item in obj["sources"]] if obj.get("sources") is not None else None,
            "search_results": [ItemsSearchResults.from_dict(_item) for _item in obj["search_results"]] if obj.get("search_results") is not None else None,
            "ai_search_volume": obj.get("ai_search_volume"),
            "monthly_searches": [MonthlySearchesInfo.from_dict(_item) for _item in obj["monthly_searches"]] if obj.get("monthly_searches") is not None else None,
            "first_response_at": obj.get("first_response_at"),
            "last_response_at": obj.get("last_response_at"),
            "brand_entities": [BrandEntities.from_dict(_item) for _item in obj["brand_entities"]] if obj.get("brand_entities") is not None else None,
            "fan_out_queries": obj.get("fan_out_queries"),
            "is_web_search_based": obj.get("is_web_search_based"),
        })

        additional_properties = {k: v for k, v in obj.items() if k not in cls.__properties}
        _obj.additional_properties = additional_properties
        return _obj