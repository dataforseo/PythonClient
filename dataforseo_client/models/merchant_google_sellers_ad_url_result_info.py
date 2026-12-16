from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictFloat, StrictInt, StrictStr, StrictBool
from typing import Any, ClassVar, Dict, List, Optional, Union
from typing import Optional, Set, Any, Dict, List
from typing_extensions import Self




class MerchantGoogleSellersAdUrlResultInfo(BaseModel):
    """
    MerchantGoogleSellersAdUrlResultInfo
    """ # noqa: E501
    ad_aclk: Optional[str] = Field(default=None, description=r"*unique ad click referral parameter*")
    ad_url: Optional[str] = Field(default=None, description=r"*full URL of the advertisement*")
    ad_url_redirects: Optional[List[Optional[str]]] = Field(default=None, description=r"*URLs where the link from Google Shopping redirects before reaching a final URL*. includes up to 10 URLs of the ad's redirect path to the seller's `ad_url`")
    __properties: ClassVar[List[str]] = [
        "ad_aclk", 
        "ad_url", 
        "ad_url_redirects", 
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

        _dict['ad_aclk'] = self.ad_aclk
        _dict['ad_url'] = self.ad_url
        _dict['ad_url_redirects'] = self.ad_url_redirects
        return _dict


    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "ad_aclk": obj.get("ad_aclk"),
            "ad_url": obj.get("ad_url"),
            "ad_url_redirects": obj.get("ad_url_redirects"),
        })

        additional_properties = {k: v for k, v in obj.items() if k not in cls.__properties}
        _obj.additional_properties = additional_properties
        return _obj