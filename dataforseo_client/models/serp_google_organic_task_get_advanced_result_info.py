from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictFloat, StrictInt, StrictStr, StrictBool
from typing import Any, ClassVar, Dict, List, Optional, Union
from typing import Optional, Set, Any, Dict, List
from typing_extensions import Self

from dataforseo_client.models.spell_info import SpellInfo
from dataforseo_client.models.refinement_chips_info import RefinementChipsInfo
from dataforseo_client.models.base_serp_api_element_item import BaseSerpApiElementItem



class SerpGoogleOrganicTaskGetAdvancedResultInfo(BaseModel):
    """
    SerpGoogleOrganicTaskGetAdvancedResultInfo
    """ # noqa: E501
    keyword: Optional[str] = Field(default=None, description=r"*keyword received in a POST array***the keyword is returned with decoded %## (plus symbol '+' will be decoded to a space character)**")
    type: Optional[str] = Field(default=None, description=r"type of element")
    se_domain: Optional[str] = Field(default=None, description=r"*search engine domain in a POST array*")
    location_code: Optional[StrictInt] = Field(default=None, description=r"*location code in a POST array*")
    language_code: Optional[str] = Field(default=None, description=r"*language code in a POST array*")
    check_url: Optional[str] = Field(default=None, description=r"*direct URL to search engine results*. you can use it to make sure that we provided accurate results")
    datetime: Optional[str] = Field(default=None, description=r"*date and time when the result was received*. in the UTC format: 'yyyy-mm-dd hh-mm-ss +00:00'. example:. `2019-11-15 12:57:46 +00:00`")
    spell: Optional[SpellInfo] = Field(default=None, description=r"*autocorrection of the search engine*. if the search engine provided results for a keyword that was corrected, we will specify the keyword corrected by the search engine and the type of autocorrection")
    refinement_chips: Optional[RefinementChipsInfo] = Field(default=None, description=r"*search refinement chips*")
    item_types: Optional[List[Optional[str]]] = Field(default=None, description=r"*types of search results in SERP*. contains types of search results (`items`) found in SERP.. possible item types:. [answer_box](#answer_box), [app](#app), [carousel](#carousel), [multi_carousel](#multi_carousel), [featured_snippet](#featured_snippet), [google_flights](#google_flights), [google_reviews](#google_reviews), [third_party_reviews](#third_party_reviews), [images](#images), [jobs](#jobs), [knowledge_graph](#knowledge_graph), [local_pack](#local_pack), [hotels_pack](#hotels_pack), [map](#map), [organic](#organic), [paid](#paid), [people_also_ask](#people_also_ask), [related_searches](#related_searches), [people_also_search](#people_also_search), [shopping](#shopping), [top_stories](#top_stories), [twitter](#twitter), [video](#video), [events](#events), [recipes](#recipes), [top_sights](#top_sights), [scholarly_articles](#scholarly_articles), [popular_products](#popular_products),  [questions_and_answers](#questions_and_answers), [find_results_on](#find_results_on), [stocks_box](#stocks_box), [commercial_units](#commercial_units), [local_services](#local_services), [google_hotels](#google_hotels), [math_solver](#math_solver), [currency_box](#currency_box),[product_considerations](#product_considerations), [short_videos](#short_videos), [refine_products](#refine_products), [perspectives](#perspectives), [discussions_and_forums](#discussions_and_forums), [compare_sites](#compare_sites), [ai_overview](#ai_overview), [results_container](#results_container)")
    se_results_count: Optional[StrictInt] = Field(default=None, description=r"*total number of results in SERP*")
    pages_count: Optional[StrictInt] = Field(default=None, description=r"*total search results pages retrieved*. total number of retrieved SERPs in the result")
    items_count: Optional[StrictInt] = Field(default=None, description=r"*the number of results returned in the **`items`** array*")
    items: Optional[List[Optional[BaseSerpApiElementItem]]] = Field(default=None, description=r"*contains arrays of elements available in the list*")
    __properties: ClassVar[List[str]] = [
        "keyword", 
        "type", 
        "se_domain", 
        "location_code", 
        "language_code", 
        "check_url", 
        "datetime", 
        "spell", 
        "refinement_chips", 
        "item_types", 
        "se_results_count", 
        "pages_count", 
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
        _dict['type'] = self.type
        _dict['se_domain'] = self.se_domain
        _dict['location_code'] = self.location_code
        _dict['language_code'] = self.language_code
        _dict['check_url'] = self.check_url
        _dict['datetime'] = self.datetime
        _dict['spell'] = self.spell.to_dict() if self.spell else None
        _dict['refinement_chips'] = self.refinement_chips.to_dict() if self.refinement_chips else None
        _dict['item_types'] = self.item_types
        _dict['se_results_count'] = self.se_results_count
        _dict['pages_count'] = self.pages_count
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
            "type": obj.get("type"),
            "se_domain": obj.get("se_domain"),
            "location_code": obj.get("location_code"),
            "language_code": obj.get("language_code"),
            "check_url": obj.get("check_url"),
            "datetime": obj.get("datetime"),
            "spell": SpellInfo.from_dict(obj["spell"]) if obj.get("spell") is not None else None,
            "refinement_chips": RefinementChipsInfo.from_dict(obj["refinement_chips"]) if obj.get("refinement_chips") is not None else None,
            "item_types": obj.get("item_types"),
            "se_results_count": obj.get("se_results_count"),
            "pages_count": obj.get("pages_count"),
            "items_count": obj.get("items_count"),
            "items": [BaseSerpApiElementItem.from_dict(_item) for _item in obj["items"]] if obj.get("items") is not None else None,
        })

        additional_properties = {k: v for k, v in obj.items() if k not in cls.__properties}
        _obj.additional_properties = additional_properties
        return _obj