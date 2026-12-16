from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictFloat, StrictInt, StrictStr, StrictBool
from typing import Any, ClassVar, Dict, List, Optional, Union
from typing import Optional, Set, Any, Dict, List
from typing_extensions import Self




class OnPagePagesByResourceRequestInfo(BaseModel):
    """
    OnPagePagesByResourceRequestInfo
    """ # noqa: E501
    id: Optional[str] = Field(default=None, description=r"*ID of the task*. **required field**. you can get this ID in the response of the [Task POST](/v3/on_page/task_post/) endpoint. example:. '07131248-1535-0216-1000-17384017ad04'")
    url: Optional[str] = Field(default=None, description=r"*resource URL*. **required field**. you can get this URL in the response of the [Resources](/v3/on_page/resources/) endpoint. example:. `https://ajax.googleapis.com/ajax/libs/jquery/1.12.4/jquery.min.js`")
    limit: Optional[StrictInt] = Field(default=None, description=r"*the maximum number of returned pages*. optional field. default value: `100`. maximum value: `1000`")
    offset: Optional[StrictInt] = Field(default=None, description=r"*offset in the results array of returned pages*. optional field. default value: `0`. maximum value: `2000000`. if you specify the `10` value, the first ten pages in the results array will be omitted and the data will be provided for the successive pages")
    filters: Optional[List[Optional[Any]]] = Field(default=None, description=r"*array of results filtering parameters*. optional field. **you can add several filters at once (8 filters maximum)**. you should set a logical operator `and`, `or` between the conditions. the following operators are supported:. `regex`, `not_regex`, ``, `>=`, `=`, `<>`, `in`, `not_in`, `like`, `not_like`. you can use the `%` operator with `like` and `not_like` to match any string of zero or more characters. example:. `['meta.external_links_count','<=',50]``['url','like','https://dataforseo.com/apis/dataforseo-labs-api']`. `[['checks.high_waiting_time','=',false],'and',['resource_type','=','html']]`. `[['page_timing.duration_time','<',100],'and',[['checks.large_page_size','=',false],'or',['checks.high_waiting_time','=',false]]]`. The full list of possible filters is available [by this link.](/v3/on_page/filters_and_thresholds/?bash)")
    order_by: Optional[List[Optional[str]]] = Field(default=None, description=r"*results sorting rules*. optional field. you can use the same values as in the `filters` array to sort the results. possible sorting types:. `asc` - results will be sorted in the ascending order. `desc` - results will be sorted in the descending order. you should use a comma to set up a sorting type. example:. `['meta.external_links_count,desc']`. **note that you can set no more than three sorting rules in a single request**. you should use a comma to separate several sorting rules. example:. `['page_timing.dom_complete,asc','size,desc']`")
    tag: Optional[str] = Field(default=None, description=r"*user-defined task identifier*. optional field. *the character limit is 255*. you can use this parameter to identify the task and match it with the result. you will find the specified `tag` value in the `data` object of the response")
    __properties: ClassVar[List[str]] = [
        "id", 
        "url", 
        "limit", 
        "offset", 
        "filters", 
        "order_by", 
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

        _dict['id'] = self.id
        _dict['url'] = self.url
        _dict['limit'] = self.limit
        _dict['offset'] = self.offset
        _dict['filters'] = self.filters
        _dict['order_by'] = self.order_by
        _dict['tag'] = self.tag
        return _dict


    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "id": obj.get("id"),
            "url": obj.get("url"),
            "limit": obj.get("limit"),
            "offset": obj.get("offset"),
            "filters": obj.get("filters"),
            "order_by": obj.get("order_by"),
            "tag": obj.get("tag"),
        })

        additional_properties = {k: v for k, v in obj.items() if k not in cls.__properties}
        _obj.additional_properties = additional_properties
        return _obj