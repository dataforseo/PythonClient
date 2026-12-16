from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictFloat, StrictInt, StrictStr, StrictBool
from typing import Any, ClassVar, Dict, List, Optional, Union
from typing import Optional, Set, Any, Dict, List
from typing_extensions import Self




class DataforseoLabsAmazonBulkSearchVolumeLiveRequestInfo(BaseModel):
    """
    DataforseoLabsAmazonBulkSearchVolumeLiveRequestInfo
    """ # noqa: E501
    keywords: Optional[List[Optional[str]]] = Field(default=None, description=r"*target keywords*. **required field**. UTF-8 encoding. maximum number of keywords you can specify in this array: 1000;. the keywords will be converted to lowercase format. learn more about rules and limitations of `keyword` and `keywords` fields in DataForSEO APIs in this [Help Center article](https://dataforseo.com/help-center/rules-and-limitations-of-keyword-and-keywords-fields-in-dataforseo-apis)")
    location_name: Optional[str] = Field(default=None, description=r"*full name of the location*. **required field if don't specify `location_code`**. you can receive the list of available locations with their `location_name` by making a separate request to . `https://api.dataforseo.com/v3/dataforseo_labs/locations_and_languages`;. **Note:** this endpoint currently supports the following locations and languages only:. `Australia` - `2036`, `en`. `Austria` - `2040`, `de`. `Canada` - `2124`, `en`. `Egypt` - `2818`, `ar`. `France` - `2250`, `fr`. `Germany` - `2276`, `de`. `India` - `2356`, `en`. `Italy` - `2380`, `it`. `Mexico` - `2484`, `es`. `Netherlands` - `2528`, `nl`. `Saudi Arabia` - `2682`, `ar`. `Singapore` - `2702`, `en`. `Spain` - `2724`, `es`. `United Arab Emirates` - `2784`, `ar`. `United Kingdom` - `2826`, `en`. `United States` - `2840`, `en`. example:. `United States`")
    location_code: Optional[StrictInt] = Field(default=None, description=r"*location code*. **required field if don't specify `location_name`**. you can receive the list of available locations with their `location_code` by making a separate request to . `https://api.dataforseo.com/v3/dataforseo_labs/locations_and_languages`;. **Note:** this endpoint currently supports [these locations and languages only;](#loc). example:. `2840`")
    language_name: Optional[str] = Field(default=None, description=r"*full name of the language*. **required field if don't specify `language_code`**. you can receive the list of available languages with their `language_name` by making a separate request to `https://api.dataforseo.com/v3/dataforseo_labs/locations_and_languages`. **Note:** this endpoint currently supports [these locations and languages only;](#loc). example:. `English`")
    language_code: Optional[str] = Field(default=None, description=r"*language code*. **required field if don't specify `language_name`**. you can receive the list of available languages with their `language_code` by making a separate request to `https://api.dataforseo.com/v3/dataforseo_labs/locations_and_languages`. **Note:** this endpoint currently supports [these locations and languages only;](#loc). example:. `en`")
    tag: Optional[str] = Field(default=None, description=r"*user-defined task identifier*. optional field. *the character limit is 255*. you can use this parameter to identify the task and match it with the result. you will find the specified `tag` value in the `data` object of the response")
    __properties: ClassVar[List[str]] = [
        "keywords", 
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

        _dict['keywords'] = self.keywords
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
            "keywords": obj.get("keywords"),
            "location_name": obj.get("location_name"),
            "location_code": obj.get("location_code"),
            "language_name": obj.get("language_name"),
            "language_code": obj.get("language_code"),
            "tag": obj.get("tag"),
        })

        additional_properties = {k: v for k, v in obj.items() if k not in cls.__properties}
        _obj.additional_properties = additional_properties
        return _obj