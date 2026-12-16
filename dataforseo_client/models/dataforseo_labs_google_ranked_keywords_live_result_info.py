from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictFloat, StrictInt, StrictStr, StrictBool
from typing import Any, ClassVar, Dict, List, Optional, Union
from typing import Optional, Set, Any, Dict, List
from typing_extensions import Self

from dataforseo_client.models.dataforseo_labs_google_ranked_keywords_live_item import DataforseoLabsGoogleRankedKeywordsLiveItem
from dataforseo_client.models.dataforseo_labs_metrics_info import DataforseoLabsMetricsInfo



class DataforseoLabsGoogleRankedKeywordsLiveResultInfo(BaseModel):
    """
    DataforseoLabsGoogleRankedKeywordsLiveResultInfo
    """ # noqa: E501
    se_type: Optional[str] = Field(default=None, description=r"*search engine type*")
    target: Optional[str] = Field(default=None, description=r"*target domain or webpage in a POST array*")
    location_code: Optional[StrictInt] = Field(default=None, description=r"*location code in a POST array*.             if there is no data, then the value is `null`")
    language_code: Optional[str] = Field(default=None, description=r"*language code in a POST array*.             if there is no data, then the value is `null`")
    total_count: Optional[StrictInt] = Field(default=None, description=r"*total number of results in our database relevant to your request*")
    items_count: Optional[StrictInt] = Field(default=None, description=r"*the number of results returned in the `items` array*")
    metrics: Optional[Dict[str, Optional[DataforseoLabsMetricsInfo]]] = Field(default=None, description=r"*ranking data relevant to the specified domain or webpage*.             ranking data is provided by the `rank_group` parameters that show the result’s rank considering only equivalent SERP elements")
    metrics_absolute: Optional[Dict[str, Optional[DataforseoLabsMetricsInfo]]] = Field(default=None, description=r"*ranking data relevant to the specified domain or webpage*.             ranking data is provided by the `rank_absolute` parameters that indicate the result’s position among all SERP elements")
    items: Optional[List[Optional[DataforseoLabsGoogleRankedKeywordsLiveItem]]] = Field(default=None, description=r"*contains ranked keywords and related data*")
    __properties: ClassVar[List[str]] = [
        "se_type", 
        "target", 
        "location_code", 
        "language_code", 
        "total_count", 
        "items_count", 
        "metrics", 
        "metrics_absolute", 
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

        _dict['se_type'] = self.se_type
        _dict['target'] = self.target
        _dict['location_code'] = self.location_code
        _dict['language_code'] = self.language_code
        _dict['total_count'] = self.total_count
        _dict['items_count'] = self.items_count
        _dict['metrics'] = self.metrics
        _dict['metrics_absolute'] = self.metrics_absolute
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
            "se_type": obj.get("se_type"),
            "target": obj.get("target"),
            "location_code": obj.get("location_code"),
            "language_code": obj.get("language_code"),
            "total_count": obj.get("total_count"),
            "items_count": obj.get("items_count"),
            "metrics": obj.get("metrics"),
            "metrics_absolute": obj.get("metrics_absolute"),
            "items": [DataforseoLabsGoogleRankedKeywordsLiveItem.from_dict(_item) for _item in obj["items"]] if obj.get("items") is not None else None,
        })

        additional_properties = {k: v for k, v in obj.items() if k not in cls.__properties}
        _obj.additional_properties = additional_properties
        return _obj