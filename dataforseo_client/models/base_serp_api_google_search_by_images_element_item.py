from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictFloat, StrictInt, StrictStr, StrictBool
from typing import Any, ClassVar, Dict, List, Optional, Union
from typing import Optional, Set, Any, Dict, List
from typing_extensions import Self

from dataforseo_client.models.ai_mode_rectangle_info import AiModeRectangleInfo

from importlib import import_module
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dataforseo_client.models.serp_api_google_search_by_images_organic_element_item import SerpApiGoogleSearchByImagesOrganicElementItem;
    from dataforseo_client.models.serp_api_google_search_by_images_images_element_item import SerpApiGoogleSearchByImagesImagesElementItem;



class BaseSerpApiGoogleSearchByImagesElementItem(BaseModel):
    """
    BaseSerpApiGoogleSearchByImagesElementItem
    """ # noqa: E501
    type: Optional[str] = Field(default=None, description=r"type of element")
    rank_group: Optional[StrictInt] = Field(default=None, description=r"*group rank in SERP*.             position within a group of elements with identical `type` values.             positions of elements with different `type` values are omitted from `rank_group`")
    rank_absolute: Optional[StrictInt] = Field(default=None, description=r"*absolute rank in SERP*.             absolute position among all the elements in SERP")
    page: Optional[StrictInt] = Field(default=None, description=r"")
    position: Optional[str] = Field(default=None, description=r"*the alignment of the element in SERP*.             can take the following values:.             `left`, `right`")
    xpath: Optional[str] = Field(default=None, description=r"*the [XPath](https://en.wikipedia.org/wiki/XPath) of the element*")
    title: Optional[str] = Field(default=None, description=r"*title of the element*")
    url: Optional[str] = Field(default=None, description=r"*search URL with refinement parameters*")
    rectangle: Optional[AiModeRectangleInfo] = Field(default=None, description=r"*rectangle parameters*.             contains cartesian coordinates and pixel dimensions of the result's snippet in SERP.             equals `null` if `calculate_rectangles` in the POST request is not set to `true`")
    __properties: ClassVar[List[str]] = [
        "type", 
        "rank_group", 
        "rank_absolute", 
        "page", 
        "position", 
        "xpath", 
        "title", 
        "url", 
        "rectangle", 
        ]
    __discriminator_property_name: ClassVar[str] = 'type'
    __discriminator_value_class_map: ClassVar[Dict[str, str]] = {
        'organic': 'SerpApiGoogleSearchByImagesOrganicElementItem',
        'images': 'SerpApiGoogleSearchByImagesImagesElementItem',
    }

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
        _dict['rank_group'] = self.rank_group
        _dict['rank_absolute'] = self.rank_absolute
        _dict['page'] = self.page
        _dict['position'] = self.position
        _dict['xpath'] = self.xpath
        _dict['title'] = self.title
        _dict['url'] = self.url
        _dict['rectangle'] = self.rectangle.to_dict() if self.rectangle else None
        return _dict


    @classmethod
    def get_discriminator_value(cls, obj: Dict[str, Any]) -> Optional[str]:
        discriminator_value = obj[cls.__discriminator_property_name]
        if discriminator_value:
            return cls.__discriminator_value_class_map.get(discriminator_value)
        else:
            return None
    
    @classmethod
    def from_dict(cls, obj: Dict[str, Any]) -> Optional[Union[
        SerpApiGoogleSearchByImagesOrganicElementItem, 
        SerpApiGoogleSearchByImagesImagesElementItem
    ]]:
        # look up the object type based on discriminator mapping
        object_type = cls.get_discriminator_value(obj)
        
        if object_type == 'SerpApiGoogleSearchByImagesOrganicElementItem':
            return import_module("dataforseo_client.models.serp_api_google_search_by_images_organic_element_item").SerpApiGoogleSearchByImagesOrganicElementItem.from_dict(obj)
        if object_type == 'SerpApiGoogleSearchByImagesImagesElementItem':
            return import_module("dataforseo_client.models.serp_api_google_search_by_images_images_element_item").SerpApiGoogleSearchByImagesImagesElementItem.from_dict(obj)

        return None