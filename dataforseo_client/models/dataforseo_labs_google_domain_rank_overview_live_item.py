from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictFloat, StrictInt, StrictStr, StrictBool
from typing import Any, ClassVar, Dict, List, Optional, Union
from typing import Optional, Set, Any, Dict, List
from typing_extensions import Self

from dataforseo_client.models.dataforseo_labs_metrics_info import DataforseoLabsMetricsInfo



class DataforseoLabsGoogleDomainRankOverviewLiveItem(BaseModel):
    """
    DataforseoLabsGoogleDomainRankOverviewLiveItem
    """ # noqa: E501
    se_type: Optional[str] = Field(default=None, description=r"*search engine type*")
    location_code: Optional[StrictInt] = Field(default=None, description=r"*location code in a POST array*")
    language_code: Optional[str] = Field(default=None, description=r"*language code in a POST array*")
    metrics: Optional[Dict[str, Optional[DataforseoLabsMetricsInfo]]] = Field(default=None, description=r"*ranking data relevant to the specified domain*")
    __properties: ClassVar[List[str]] = [
        "se_type", 
        "location_code", 
        "language_code", 
        "metrics", 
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
        _dict['location_code'] = self.location_code
        _dict['language_code'] = self.language_code
        _dict['metrics'] = self.metrics
        return _dict


    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "se_type": obj.get("se_type"),
            "location_code": obj.get("location_code"),
            "language_code": obj.get("language_code"),
            "metrics": obj.get("metrics"),
        })

        additional_properties = {k: v for k, v in obj.items() if k not in cls.__properties}
        _obj.additional_properties = additional_properties
        return _obj