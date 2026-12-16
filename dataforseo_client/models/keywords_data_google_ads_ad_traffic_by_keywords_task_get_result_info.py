from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictFloat, StrictInt, StrictStr, StrictBool
from typing import Any, ClassVar, Dict, List, Optional, Union
from typing import Optional, Set, Any, Dict, List
from typing_extensions import Self




class KeywordsDataGoogleAdsAdTrafficByKeywordsTaskGetResultInfo(BaseModel):
    """
    KeywordsDataGoogleAdsAdTrafficByKeywordsTaskGetResultInfo
    """ # noqa: E501
    keyword: Optional[str] = Field(default=None, description=r"*keyword in a POST array*. metrics are provided for all the keywords specified in the POST array")
    location_code: Optional[StrictInt] = Field(default=None, description=r"*location code in a POST array*. if there is no data, then the value is_`null`n")
    language_code: Optional[str] = Field(default=None, description=r"*language code in a POST array*. if there is no data, then the value is_`null`n")
    date_interval: Optional[str] = Field(default=None, description=r"*forecasting date interval in a POST array*")
    search_partners: Optional[StrictBool] = Field(default=None, description=r"*include Google search partners*. the value is always `false`")
    bid: Optional[StrictFloat] = Field(default=None, description=r"*the maximum custom bid*. the bid you have specified when setting the task. represents the price you are willing to pay for an ad. the higher value you have specified, the higher metrics and cost you receive in response. learn more in [this help center article](https://dataforseo.com/help-center/configuring-bid)")
    match: Optional[str] = Field(default=None, description=r"*keywords match-type*. can take the following values: `exact`, `broad`, `phrase`")
    impressions: Optional[StrictInt] = Field(default=None, description=r"*projected number of ad impressions*. number of impressions an ad is projected to get within the specified time period. **Note:** parameter deprecated, the value is always_`null`n")
    ctr: Optional[StrictFloat] = Field(default=None, description=r"*projected clickthrough rate (CTR) of the advertisement*. number of clicks an ad is projected to receive divided by the number of ad impressions;. **Note:** parameter deprecated, the value is always `null`")
    average_cpc: Optional[StrictFloat] = Field(default=None, description=r"*the average cost-per-click value*. represents the cost-per-click (USD) estimated for a keyword based on the specified time period and historical data;. if there is no data, then the value is_`null`n")
    cost: Optional[StrictFloat] = Field(default=None, description=r"*charge for an ad*. amount that will be charged for running an ad within the specified time period. if there is no data, then the value is_`null`n")
    clicks: Optional[StrictFloat] = Field(default=None, description=r"*number of clicks on an ad*. number of clicks an ad is projected to get within the specified time period. if there is no data, then the value is_`null`n")
    __properties: ClassVar[List[str]] = [
        "keyword", 
        "location_code", 
        "language_code", 
        "date_interval", 
        "search_partners", 
        "bid", 
        "match", 
        "impressions", 
        "ctr", 
        "average_cpc", 
        "cost", 
        "clicks", 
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
        _dict['location_code'] = self.location_code
        _dict['language_code'] = self.language_code
        _dict['date_interval'] = self.date_interval
        _dict['search_partners'] = self.search_partners
        _dict['bid'] = self.bid
        _dict['match'] = self.match
        _dict['impressions'] = self.impressions
        _dict['ctr'] = self.ctr
        _dict['average_cpc'] = self.average_cpc
        _dict['cost'] = self.cost
        _dict['clicks'] = self.clicks
        return _dict


    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "keyword": obj.get("keyword"),
            "location_code": obj.get("location_code"),
            "language_code": obj.get("language_code"),
            "date_interval": obj.get("date_interval"),
            "search_partners": obj.get("search_partners"),
            "bid": obj.get("bid"),
            "match": obj.get("match"),
            "impressions": obj.get("impressions"),
            "ctr": obj.get("ctr"),
            "average_cpc": obj.get("average_cpc"),
            "cost": obj.get("cost"),
            "clicks": obj.get("clicks"),
        })

        additional_properties = {k: v for k, v in obj.items() if k not in cls.__properties}
        _obj.additional_properties = additional_properties
        return _obj