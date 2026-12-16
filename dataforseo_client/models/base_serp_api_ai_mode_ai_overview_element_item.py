from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictFloat, StrictInt, StrictStr, StrictBool
from typing import Any, ClassVar, Dict, List, Optional, Union
from typing import Optional, Set, Any, Dict, List
from typing_extensions import Self


from importlib import import_module
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dataforseo_client.models.serp_api_ai_mode_ai_overview_element_item import SerpApiAiModeAiOverviewElementItem;
    from dataforseo_client.models.serp_api_ai_mode_ai_overview_expanded_element_item import SerpApiAiModeAiOverviewExpandedElementItem;
    from dataforseo_client.models.serp_api_ai_mode_ai_overview_video_element_item import SerpApiAiModeAiOverviewVideoElementItem;
    from dataforseo_client.models.serp_api_ai_mode_ai_overview_table_element_item import SerpApiAiModeAiOverviewTableElementItem;
    from dataforseo_client.models.serp_api_ai_mode_ai_overview_code_block_element_item import SerpApiAiModeAiOverviewCodeBlockElementItem;
    from dataforseo_client.models.serp_api_ai_mode_ai_overview_shopping_item import SerpApiAiModeAiOverviewShoppingItem;
    from dataforseo_client.models.serp_api_ai_mode_ai_overview_paid_item import SerpApiAiModeAiOverviewPaidItem;



class BaseSerpApiAiModeAiOverviewElementItem(BaseModel):
    """
    BaseSerpApiAiModeAiOverviewElementItem
    """ # noqa: E501
    type: Optional[str] = Field(default=None, description=r"type of element")
    position: Optional[str] = Field(default=None, description=r"*the alignment of the element in SERP*. can take the following values:. `left`, `right`")
    __properties: ClassVar[List[str]] = [
        "type", 
        "position", 
        ]
    __discriminator_property_name: ClassVar[str] = 'type'
    __discriminator_value_class_map: ClassVar[Dict[str, str]] = {
        'ai_overview_element': 'SerpApiAiModeAiOverviewElementItem',
        'ai_overview_expanded_element': 'SerpApiAiModeAiOverviewExpandedElementItem',
        'ai_overview_video_element': 'SerpApiAiModeAiOverviewVideoElementItem',
        'ai_overview_table_element': 'SerpApiAiModeAiOverviewTableElementItem',
        'ai_overview_code_block_element': 'SerpApiAiModeAiOverviewCodeBlockElementItem',
        'ai_overview_shopping': 'SerpApiAiModeAiOverviewShoppingItem',
        'ai_overview_paid': 'SerpApiAiModeAiOverviewPaidItem',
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
        _dict['position'] = self.position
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
        SerpApiAiModeAiOverviewElementItem, 
        SerpApiAiModeAiOverviewExpandedElementItem, 
        SerpApiAiModeAiOverviewVideoElementItem, 
        SerpApiAiModeAiOverviewTableElementItem, 
        SerpApiAiModeAiOverviewCodeBlockElementItem, 
        SerpApiAiModeAiOverviewShoppingItem, 
        SerpApiAiModeAiOverviewPaidItem
    ]]:
        # look up the object type based on discriminator mapping
        object_type = cls.get_discriminator_value(obj)
        
        if object_type == 'SerpApiAiModeAiOverviewElementItem':
            return import_module("dataforseo_client.models.serp_api_ai_mode_ai_overview_element_item").SerpApiAiModeAiOverviewElementItem.from_dict(obj)
        if object_type == 'SerpApiAiModeAiOverviewExpandedElementItem':
            return import_module("dataforseo_client.models.serp_api_ai_mode_ai_overview_expanded_element_item").SerpApiAiModeAiOverviewExpandedElementItem.from_dict(obj)
        if object_type == 'SerpApiAiModeAiOverviewVideoElementItem':
            return import_module("dataforseo_client.models.serp_api_ai_mode_ai_overview_video_element_item").SerpApiAiModeAiOverviewVideoElementItem.from_dict(obj)
        if object_type == 'SerpApiAiModeAiOverviewTableElementItem':
            return import_module("dataforseo_client.models.serp_api_ai_mode_ai_overview_table_element_item").SerpApiAiModeAiOverviewTableElementItem.from_dict(obj)
        if object_type == 'SerpApiAiModeAiOverviewCodeBlockElementItem':
            return import_module("dataforseo_client.models.serp_api_ai_mode_ai_overview_code_block_element_item").SerpApiAiModeAiOverviewCodeBlockElementItem.from_dict(obj)
        if object_type == 'SerpApiAiModeAiOverviewShoppingItem':
            return import_module("dataforseo_client.models.serp_api_ai_mode_ai_overview_shopping_item").SerpApiAiModeAiOverviewShoppingItem.from_dict(obj)
        if object_type == 'SerpApiAiModeAiOverviewPaidItem':
            return import_module("dataforseo_client.models.serp_api_ai_mode_ai_overview_paid_item").SerpApiAiModeAiOverviewPaidItem.from_dict(obj)

        return None