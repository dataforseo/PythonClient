from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictFloat, StrictInt, StrictStr, StrictBool
from typing import Any, ClassVar, Dict, List, Optional, Union
from typing import Optional, Set, Any, Dict, List
from typing_extensions import Self




class SerpGoogleOrganicTaskPostRequestInfo(BaseModel):
    """
    SerpGoogleOrganicTaskPostRequestInfo
    """ # noqa: E501
    keyword: Optional[str] = Field(default=None, description=r"*keyword*. **required field**. you can specify **up to 700 characters** in the `keyword` field. all %## will be decoded (plus character ‘+’ will be decoded to a space character). if you need to use the “%” character for your `keyword`, please specify it as “%25”;. if you need to use the “+” character for your `keyword`, please specify it as “%2B”;. if this field contains such parameters as *‘allinanchor:’, ‘allintext:’, ‘allintitle:’, ‘allinurl:’, ‘cache:’, ‘define:’, ‘filetype:’, ‘id:’, ‘inanchor:’, ‘info:’, ‘intext:’, ‘intitle:’, ‘inurl:’, ‘link:’, ‘site:’, **the charge per task will be multiplied by 5***. learn more about rules and limitations of `keyword` and `keywords` fields in DataForSEO APIs in this [Help Center article](https://dataforseo.com/help-center/rules-and-limitations-of-keyword-and-keywords-fields-in-dataforseo-apis)")
    location_code: Optional[StrictInt] = Field(default=None, description=r"*search engine location code*. **required field if you don't specify** `location_name` or `location_coordinate`. **if you use this field, you don't need to specify `location_name` or `location_coordinate`**. you can receive the list of available locations of the search engines with their `location_code` by making a separate request to the `https://api.dataforseo.com/v3/serp/google/locations`. example:. `2840`")
    language_code: Optional[str] = Field(default=None, description=r"*search engine language code*. **required field if you don't specify** `language_name`. **if you use this field, you don't need to specify `language_name`**. you can receive the list of available languages of the search engine with their `language_code` by making a separate request to the `https://api.dataforseo.com/v3/serp/google/languages`**example:**`en`")
    depth: Optional[StrictInt] = Field(default=None, description=r"*parsing depth*. optional field. number of results in SERP. **default value: `10`**. max value: `700`. **Your account will be billed per each SERP containing up to 10 results;**. Setting depth above 10 may result in additional charges [if the search engine returns more than 10 results](https://dataforseo.com/help-center/how-many-results-scraped);. The cost can be calculated on the [Pricing](https://dataforseo.com/pricing/serp/google-organic-serp-api) page.")
    device: Optional[str] = Field(default=None, description=r"*device type*. optional field. return results for a specific device type. can take the values:`desktop`, `mobile`. default value: `desktop`")
    load_async_ai_overview: Optional[StrictBool] = Field(default=None, description=r"*load asynchronous ai overview*. optional field. set to `true` to obtain `ai_overview` items is SERPs even if they are loaded asynchronously;. if set to `false`, you will only obtain `ai_overview` items from cache;. default value: `false`. **Note:** you will be charged extra $0.0006 for using this parameter;. if the element is absent or contains `'asynchronous_ai_overview': false`, all extra charges will be returned to your account balance")
    resolve_poisoned_results: Optional[StrictBool] = Field(default=None, description=r"*resolve poisoned SERP results*. optional field. set to `true` to detect and resolve poisoned SERPs;. restored organic results are marked with the `from_web` value in the `checks` array;. default value: `false`;. **Note:** if set to `true`, the cost of the task is increased by the price of one SERP page;. the cost can be calculated on the [Pricing](https://dataforseo.com/pricing/serp/google-organic-serp-api) page;. **Note#2:** this parameter cannot be used together with `udm=web` or `udm=14` in the `url` or `search_param` fields;. **Note#3:** starting December 21, 2026, this parameter will be set to `true` by default")
    pingback_url: Optional[str] = Field(default=None, description=r"*notification URL of a completed task*. optional field. when a task is completed we will notify you by GET request sent to the URL you have specified. you can use the ‘$id’ string as a `$id` variable and ‘$tag’ as urlencoded `$tag` variable. We will set the necessary values before sending the request.. example:. `http://your-server.com/pingscript?id=$id`. `http://your-server.com/pingscript?id=$id&tag=$tag`. **Note:** special characters in `pingback_url` will be urlencoded;. i.a., the `#` character will be encoded into `%23`. learn more on our [Help Center](https://dataforseo.com/help-center/pingbacks-postbacks-with-dataforseo-api)")
    postback_url: Optional[str] = Field(default=None, description=r"*URL for sending task results*. optional field. once the task is completed, we will send a POST request with its results compressed in the `gzip` format to the `postback_url` you specified. you can use the ‘$id’ string as a `$id` variable and ‘$tag’ as urlencoded `$tag` variable. We will set the necessary values before sending the request. example:. `http://your-server.com/postbackscript?id=$id`. `http://your-server.com/postbackscript?id=$id&tag=$tag`. **Note:** special characters in `postback_url` will be urlencoded;. i.a., the `#` character will be encoded into `%23`. learn more on our [Help Center](https://dataforseo.com/help-center/pingbacks-postbacks-with-dataforseo-api)")
    postback_data: Optional[str] = Field(default=None, description=r"*postback_url datatype*. **required field if you specify `postback_url`**. corresponds to the datatype that will be sent to your server. possible values:. `regular`, `advanced`, `html`")
    priority: Optional[StrictInt] = Field(default=None, description=r"*task priority*. optional field. can take the following values:. 1 – normal execution priority (set by default);. 2 – high execution priority. You will be additionally charged for the tasks with high execution priority.. The cost can be calculated on the [Pricing](https://dataforseo.com/pricing/serp/google-organic-serp-api) page.")
    resolve_goto_urls: Optional[StrictBool] = Field(default=None, description=r"*resolve goto redirect URLs*. optional field. set to `true` to resolve goto redirect URLs in SERPs for tasks with high execution priority. default value for tasks with `priority: 1` is `true`. default value for tasks with `priority: 2` is `false`. **Note:** this parameter adds up to 40 seconds to the turnaround time of high-priority tasks, with a maximum turnaround time of 260 seconds")
    location_name: Optional[str] = Field(default=None, description=r"*full name of search engine location*. **required field if you don't specify** `location_code` or `location_coordinate`. **if you use this field, you don't need to specify `location_code` or `location_coordinate`**. you can receive the list of available locations of the search engine with their `location_name` by making a separate request to the `https://api.dataforseo.com/v3/serp/google/locations`. example:. `London,England,United Kingdom`")
    location_coordinate: Optional[str] = Field(default=None, description=r"*GPS coordinates of a location*. **required field if you don't specify** `location_name` or `location_code`. **if you use this field, you don't need to specify `location_name` or `location_code`**. `location_coordinate` parameter should be specified in the *'latitude,longitude,radius'* format. the maximum number of decimal digits for *'latitude'* and *'longitude'*: 7. the minimum value for *'radius'*: 199 (mm). the maximum value for *'radius'*: 199999 (mm). example:. `53.476225,-2.243572,200`")
    language_name: Optional[str] = Field(default=None, description=r"*full name of search engine language*. **required field if you don't specify** `language_code`. **if you use this field, you don't need to specify `language_code`**. you can receive the list of available languages of the search engine with their `language_name` by making a separate request to the `https://api.dataforseo.com/v3/serp/google/languages`. example:. `English`")
    tag: Optional[str] = Field(default=None, description=r"*user-defined task identifier*. optional field. *the character limit is 255*. you can use this parameter to identify the task and match it with the result. you will find the specified `tag` value in the `data` object of the response")
    os: Optional[str] = Field(default=None, description=r"*device operating system*. optional field. if you specify `desktop` in the `device` field, choose from the following values: `windows`, `macos`. default value: `windows`. if you specify `mobile` in the `device` field, choose from the following values: `android`, `ios`. default value: `android`")
    max_crawl_pages: Optional[StrictInt] = Field(default=None, description=r"*page crawl limit*. optional field. number of search results pages to crawl. max value: `100`. **Note:** you will be charged for each page crawled (10 organic results per page);. learn more about pricing on our [Pricing](https://dataforseo.com/pricing/serp/google-organic-serp-api) page;. **Note#2:** the `max_crawl_pages` and `depth` parameters complement each other;. learn more at [our help center](https://dataforseo.com/help-center/what-is-max-crawl-pages-and-how-does-it-work)")
    search_param: Optional[str] = Field(default=None, description=r"*additional parameters of the search query*. optional field. [get the list of available parameters and additional details here](https://dataforseo.com/help-center/google-search-engine-parameters-and-how-to-use-them). **Note:** the following search engine parameters are not supported and will be automatically unset if specified: `lr`, `cr`, `as_qdr`, `as_sitesearch`, `as_occt`, `as_filetype`.")
    remove_from_url: Optional[List[Optional[str]]] = Field(default=None, description=r"*remove specific parameters from URLs*. optional field. using this field, you can specify up to 10 parameters to remove from URLs in the result. example:. `'remove_from_url': ['srsltid']`")
    expand_ai_overview: Optional[StrictBool] = Field(default=None, description=r"*expand ai overview*. optional field. set to `true` to expand the `ai_overview` item;. default value: `false`;. **Note:** this parameter applies only to [HTML task results](/v3/serp/google/organic/task_get/html/?bash)")
    people_also_ask_click_depth: Optional[StrictInt] = Field(default=None, description=r"*clicks on the corresponding element*. optional field. specify the click depth on the `people_also_ask` element to get additional `people_also_ask_element` items;. **Note** your account will be billed $0.00015 extra for each click regardless of task priority;. if the element is absent or we perform fewer clicks than you specified, all extra charges will be returned to your account balance. possible values: from `1` to `4`")
    group_organic_results: Optional[StrictBool] = Field(default=None, description=r"*display related results*. optional field. if set to `true`, the `related_result` element in the response will be provided as a snippet of its parent organic result;. if set to `false`, the `related_result` element will be provided as a separate organic result;. default value: `true`")
    calculate_rectangles: Optional[StrictBool] = Field(default=None, description=r"*calcualte pixel rankings for SERP elements in advanced results*. optional field. pixel ranking refers to the distance between the result snippet and top left corner of the screen;. [Visit Help Center to learn more>>](https://dataforseo.com/help-center/pixel-ranking-in-serp-api). by default, the parameter is set to `false`. **Note:** you will be charged extra $0.0006 for using this parameter")
    browser_screen_width: Optional[StrictInt] = Field(default=None, description=r"*browser screen width*. optional field. you can set a custom browser screen width to calculate pixel rankings for a particular device;. can be specified within the following range: `240-9999`;. by default, the parameter is set to:. `1920` for `desktop`;. `360` for `mobile` on `android`;. `375` for `mobile` on `iOS`;. **Note:** to use this parameter, set `calculate_rectangles` to `true`")
    browser_screen_height: Optional[StrictInt] = Field(default=None, description=r"*browser screen height*. optional field. you can set a custom browser screen height to calculate pixel rankings for a particular device;. can be specified within the following range: `240-9999`;. by default, the parameter is set to:. `1080` for `desktop`;. `640` for `mobile` on `android`;. `812` for `mobile` on `iOS`;. **Note:** to use this parameter, set `calculate_rectangles` to `true`")
    browser_screen_resolution_ratio: Optional[StrictInt] = Field(default=None, description=r"*browser screen resolution ratio*. optional field. you can set a custom browser screen resolution ratio to calculate pixel rankings for a particular device;. can be specified within the following range: `0.5-3`;. by default, the parameter is set to:. `1` for `desktop`;. `3` for `mobile` on `android`;. `3` for `mobile` on `iOS`;. **Note:** to use this parameter, set `calculate_rectangles` to `true`")
    url: Optional[str] = Field(default=None, description=r"*direct URL of the search query*. optional field. you can specify a direct URL and we will sort it out to the necessary fields. Note that this method is the most difficult for our API to process and also requires you to specify the exact language and location in the URL. In most cases, we wouldn’t recommend using this method.. example:. `https://www.google.co.uk/search?q=%20rank%20tracker%20api&hl=en&gl=GB&uule=w+CAIQIFISCXXeIa8LoNhHEZkq1d1aOpZS`. **Note:** the following search engine parameters are not supported and will be automatically unset if specified in the URL: `lr`, `cr`, `as_qdr`, `as_sitesearch`, `as_occt`, `as_filetype`.")
    se_domain: Optional[str] = Field(default=None, description=r"*search engine domain*. optional field. we choose the relevant search engine domain automatically according to the location and language you specify. however, you can set a custom search engine domain in this field. example:. `google.co.uk, google.com.au, google.de`, etc.")
    __properties: ClassVar[List[str]] = [
        "keyword", 
        "location_code", 
        "language_code", 
        "depth", 
        "device", 
        "load_async_ai_overview", 
        "resolve_poisoned_results", 
        "pingback_url", 
        "postback_url", 
        "postback_data", 
        "priority", 
        "resolve_goto_urls", 
        "location_name", 
        "location_coordinate", 
        "language_name", 
        "tag", 
        "os", 
        "max_crawl_pages", 
        "search_param", 
        "remove_from_url", 
        "expand_ai_overview", 
        "people_also_ask_click_depth", 
        "group_organic_results", 
        "calculate_rectangles", 
        "browser_screen_width", 
        "browser_screen_height", 
        "browser_screen_resolution_ratio", 
        "url", 
        "se_domain", 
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
        _dict['depth'] = self.depth
        _dict['device'] = self.device
        _dict['load_async_ai_overview'] = self.load_async_ai_overview
        _dict['resolve_poisoned_results'] = self.resolve_poisoned_results
        _dict['pingback_url'] = self.pingback_url
        _dict['postback_url'] = self.postback_url
        _dict['postback_data'] = self.postback_data
        _dict['priority'] = self.priority
        _dict['resolve_goto_urls'] = self.resolve_goto_urls
        _dict['location_name'] = self.location_name
        _dict['location_coordinate'] = self.location_coordinate
        _dict['language_name'] = self.language_name
        _dict['tag'] = self.tag
        _dict['os'] = self.os
        _dict['max_crawl_pages'] = self.max_crawl_pages
        _dict['search_param'] = self.search_param
        _dict['remove_from_url'] = self.remove_from_url
        _dict['expand_ai_overview'] = self.expand_ai_overview
        _dict['people_also_ask_click_depth'] = self.people_also_ask_click_depth
        _dict['group_organic_results'] = self.group_organic_results
        _dict['calculate_rectangles'] = self.calculate_rectangles
        _dict['browser_screen_width'] = self.browser_screen_width
        _dict['browser_screen_height'] = self.browser_screen_height
        _dict['browser_screen_resolution_ratio'] = self.browser_screen_resolution_ratio
        _dict['url'] = self.url
        _dict['se_domain'] = self.se_domain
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
            "depth": obj.get("depth"),
            "device": obj.get("device"),
            "load_async_ai_overview": obj.get("load_async_ai_overview"),
            "resolve_poisoned_results": obj.get("resolve_poisoned_results"),
            "pingback_url": obj.get("pingback_url"),
            "postback_url": obj.get("postback_url"),
            "postback_data": obj.get("postback_data"),
            "priority": obj.get("priority"),
            "resolve_goto_urls": obj.get("resolve_goto_urls"),
            "location_name": obj.get("location_name"),
            "location_coordinate": obj.get("location_coordinate"),
            "language_name": obj.get("language_name"),
            "tag": obj.get("tag"),
            "os": obj.get("os"),
            "max_crawl_pages": obj.get("max_crawl_pages"),
            "search_param": obj.get("search_param"),
            "remove_from_url": obj.get("remove_from_url"),
            "expand_ai_overview": obj.get("expand_ai_overview"),
            "people_also_ask_click_depth": obj.get("people_also_ask_click_depth"),
            "group_organic_results": obj.get("group_organic_results"),
            "calculate_rectangles": obj.get("calculate_rectangles"),
            "browser_screen_width": obj.get("browser_screen_width"),
            "browser_screen_height": obj.get("browser_screen_height"),
            "browser_screen_resolution_ratio": obj.get("browser_screen_resolution_ratio"),
            "url": obj.get("url"),
            "se_domain": obj.get("se_domain"),
        })

        additional_properties = {k: v for k, v in obj.items() if k not in cls.__properties}
        _obj.additional_properties = additional_properties
        return _obj