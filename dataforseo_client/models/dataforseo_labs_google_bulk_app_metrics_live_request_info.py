from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictFloat, StrictInt, StrictStr, StrictBool
from typing import Any, ClassVar, Dict, List, Optional, Union
from typing import Optional, Set, Any, Dict, List
from typing_extensions import Self




class DataforseoLabsGoogleBulkAppMetricsLiveRequestInfo(BaseModel):
    """
    DataforseoLabsGoogleBulkAppMetricsLiveRequestInfo
    """ # noqa: E501
    app_ids: Optional[List[Optional[str]]] = Field(default=None, description=r"*ids of the app*. **required field**. IDs of the mobile applications on Google Play;. you can find the ID in the URL of every app listed on Google Play;. example:. in the URL `https://play.google.com/store/apps/details?id=org.telegram.messenger`. the id is `org.telegram.messenger`;. the maximum number of IDs you can specify in this field is `1000`")
    location_name: Optional[str] = Field(default=None, description=r"*full name of the location*. **required field if you don't specify** `location_code`. **Note:** it is required to specify either `location_name` or `location_code`. you can receive the list of available locations with their `location_name` by making a separate request to . `https://api.dataforseo.com/v3/dataforseo_labs/locations_and_languages`;. **Note:** this endpoint currently supports the US location only;. example:. `United States`")
    location_code: Optional[StrictInt] = Field(default=None, description=r"*location code*. **required field if you don't specify** `location_name`. **Note:** it is required to specify either `location_name` or `location_code`. you can receive the list of available locations with their `location_code` by making a separate request to . `https://api.dataforseo.com/v3/dataforseo_labs/locations_and_languages`;. **Note:** this endpoint currently supports the US location only;. example:. `2840`")
    language_name: Optional[str] = Field(default=None, description=r"*full name of the language*. **required field if you don't specify** `language_code`. **Note:** it is required to specify either `language_name` or `language_code`. you can receive the list of available languages with their `language_name` by making a separate request to the . `https://api.dataforseo.com/v3/dataforseo_labs/locations_and_languages`;. **Note:** this endpoint currently supports the English language only;. example:. `English`")
    language_code: Optional[str] = Field(default=None, description=r"*language code*. **required field if you don't specify** `language_name`. **Note:** it is required to specify either `language_name` or `language_code`. you can receive the list of available languages with their `language_code` by making a separate request to the . `https://api.dataforseo.com/v3/dataforseo_labs/locations_and_languages`;. **Note:** this endpoint currently supports the English language only. example:. `en`")
    tag: Optional[str] = Field(default=None, description=r"*user-defined task identifier*. optional field. *the character limit is 255*. you can use this parameter to identify the task and match it with the result. you will find the specified `tag` value in the `data` object of the response")
    __properties: ClassVar[List[str]] = [
        "app_ids", 
        "location_name", 
        "location_code", 
        "language_name", 
        "language_code", 
        "tag", 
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

        _dict['app_ids'] = self.app_ids
        _dict['location_name'] = self.location_name
        _dict['location_code'] = self.location_code
        _dict['language_name'] = self.language_name
        _dict['language_code'] = self.language_code
        _dict['tag'] = self.tag
        return _dict


    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "app_ids": obj.get("app_ids"),
            "location_name": obj.get("location_name"),
            "location_code": obj.get("location_code"),
            "language_name": obj.get("language_name"),
            "language_code": obj.get("language_code"),
            "tag": obj.get("tag"),
        })

        additional_properties = {k: v for k, v in obj.items() if k not in cls.__properties}
        _obj.additional_properties = additional_properties
        return _obj