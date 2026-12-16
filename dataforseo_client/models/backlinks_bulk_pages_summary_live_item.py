from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictFloat, StrictInt, StrictStr, StrictBool
from typing import Any, ClassVar, Dict, List, Optional, Union
from typing import Optional, Set, Any, Dict, List
from typing_extensions import Self




class BacklinksBulkPagesSummaryLiveItem(BaseModel):
    """
    BacklinksBulkPagesSummaryLiveItem
    """ # noqa: E501
    type: Optional[str] = Field(default=None, description=r"type of element")
    url: Optional[str] = Field(default=None, description=r"*page URL*")
    rank: Optional[StrictInt] = Field(default=None, description=r"*page rank*. rank of the page on the `target` website. `rank` is calculated based on the method for node ranking in a linked database - a principle used in the original Google PageRank algorithm. learn more about the metric and how it is calculated in [this help center article](https://dataforseo.com/help-center/what_is_rank_in_backlinks_api)")
    main_domain_rank: Optional[StrictInt] = Field(default=None, description=r"*rank of the main domain*. rank of the main domain is calculated based on the method for node ranking in a linked database - a principle used in the original Google PageRank algorithm. learn more about the metric and how it is calculated in [this help center article](https://dataforseo.com/help-center/what_is_rank_in_backlinks_api)")
    backlinks: Optional[StrictInt] = Field(default=None, description=r"*number of backlinks*")
    first_seen: Optional[str] = Field(default=None, description=r"*date and time when our crawler found a backlink to this page for the first time*. in the UTC format: 'yyyy-mm-dd hh-mm-ss +00:00'. example:. `2019-11-15 12:57:46 +00:00`")
    lost_date: Optional[str] = Field(default=None, description=r"*date and time when the last backlink to this page was lost*. indicates the date and time when our crawler visited the page and it responded with 4xx or 5xx status code or the last backlink was removed. in the UTC format: 'yyyy-mm-dd hh-mm-ss +00:00'. example:. `2017-01-24 13:20:59 +00:00`")
    backlinks_spam_score: Optional[StrictInt] = Field(default=None, description=r"*average spam score of the backlinks pointing to the page*. learn more about how the metric is calculated on [this help center page](https://dataforseo.com/help-center/what-is-spam-score-and-how-is-it-calculated)")
    broken_backlinks: Optional[StrictInt] = Field(default=None, description=r"*number of broken backlinks*. number of broken backlinks pointing to the page")
    broken_pages: Optional[StrictInt] = Field(default=None, description=r"*number of broken pages*. number of pages that respond with 4xx or 5xx status codes where backlinks are pointing to")
    referring_domains: Optional[StrictInt] = Field(default=None, description=r"*indicates the number domains referring to the page*")
    referring_domains_nofollow: Optional[StrictInt] = Field(default=None, description=r"*number of domains pointing at least one nofollow link to the `target`*")
    referring_main_domains: Optional[StrictInt] = Field(default=None, description=r"*indicates the number of referring main domains*")
    referring_main_domains_nofollow: Optional[StrictInt] = Field(default=None, description=r"")
    referring_ips: Optional[StrictInt] = Field(default=None, description=r"*number of referring IP addresses*. number of IP addresses pointing to this page")
    referring_subnets: Optional[StrictInt] = Field(default=None, description=r"*number of referring subnetworks*")
    referring_pages: Optional[StrictInt] = Field(default=None, description=r"*indicates the number of pages pointing to the relevant `url`*")
    referring_pages_nofollow: Optional[StrictInt] = Field(default=None, description=r"*number of referring pages pointing at least one nofollow link to the `target`*")
    referring_links_tld: Optional[Dict[str, Optional[StrictInt]]] = Field(default=None, description=r"*top-level domains of the referring links*. contains top level domains and referring link count per each")
    referring_links_types: Optional[Dict[str, Optional[StrictInt]]] = Field(default=None, description=r"*types of referring links*. indicates the types of the referring links and link count per each type. possible values:. `anchor`, `image`, `link`, `meta`, `canonical`, `alternate`, `redirect`")
    referring_links_attributes: Optional[Dict[str, Optional[StrictInt]]] = Field(default=None, description=r"*link attributes of the referring links*. indicates link attributes of the referring links and link count per each attribute")
    referring_links_platform_types: Optional[Dict[str, Optional[StrictInt]]] = Field(default=None, description=r"*types of referring platforms*. indicates referring platform types and and link count per each platform. possible values: `cms`, `blogs`, `ecommerce`, `message-boards`, `wikis`, `news`, `organization`")
    referring_links_semantic_locations: Optional[Dict[str, Optional[StrictInt]]] = Field(default=None, description=r"*semantic locations of the referring links*. indicates semantic elements in HTML where the referring links are located and link count per each semantic location. you can get the full list of semantic elements [here](https://www.w3schools.com/html/html5_semantic_elements.asp). examples:. `article`, `section`, `footer`")
    referring_links_countries: Optional[Dict[str, Optional[StrictInt]]] = Field(default=None, description=r"*ISO country codes of the referring links*. indicates ISO country codes of the domains where the referring links are located and the link count per each country")
    __properties: ClassVar[List[str]] = [
        "type", 
        "url", 
        "rank", 
        "main_domain_rank", 
        "backlinks", 
        "first_seen", 
        "lost_date", 
        "backlinks_spam_score", 
        "broken_backlinks", 
        "broken_pages", 
        "referring_domains", 
        "referring_domains_nofollow", 
        "referring_main_domains", 
        "referring_main_domains_nofollow", 
        "referring_ips", 
        "referring_subnets", 
        "referring_pages", 
        "referring_pages_nofollow", 
        "referring_links_tld", 
        "referring_links_types", 
        "referring_links_attributes", 
        "referring_links_platform_types", 
        "referring_links_semantic_locations", 
        "referring_links_countries", 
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

        _dict['type'] = self.type
        _dict['url'] = self.url
        _dict['rank'] = self.rank
        _dict['main_domain_rank'] = self.main_domain_rank
        _dict['backlinks'] = self.backlinks
        _dict['first_seen'] = self.first_seen
        _dict['lost_date'] = self.lost_date
        _dict['backlinks_spam_score'] = self.backlinks_spam_score
        _dict['broken_backlinks'] = self.broken_backlinks
        _dict['broken_pages'] = self.broken_pages
        _dict['referring_domains'] = self.referring_domains
        _dict['referring_domains_nofollow'] = self.referring_domains_nofollow
        _dict['referring_main_domains'] = self.referring_main_domains
        _dict['referring_main_domains_nofollow'] = self.referring_main_domains_nofollow
        _dict['referring_ips'] = self.referring_ips
        _dict['referring_subnets'] = self.referring_subnets
        _dict['referring_pages'] = self.referring_pages
        _dict['referring_pages_nofollow'] = self.referring_pages_nofollow
        _dict['referring_links_tld'] = self.referring_links_tld
        _dict['referring_links_types'] = self.referring_links_types
        _dict['referring_links_attributes'] = self.referring_links_attributes
        _dict['referring_links_platform_types'] = self.referring_links_platform_types
        _dict['referring_links_semantic_locations'] = self.referring_links_semantic_locations
        _dict['referring_links_countries'] = self.referring_links_countries
        return _dict


    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "type": obj.get("type"),
            "url": obj.get("url"),
            "rank": obj.get("rank"),
            "main_domain_rank": obj.get("main_domain_rank"),
            "backlinks": obj.get("backlinks"),
            "first_seen": obj.get("first_seen"),
            "lost_date": obj.get("lost_date"),
            "backlinks_spam_score": obj.get("backlinks_spam_score"),
            "broken_backlinks": obj.get("broken_backlinks"),
            "broken_pages": obj.get("broken_pages"),
            "referring_domains": obj.get("referring_domains"),
            "referring_domains_nofollow": obj.get("referring_domains_nofollow"),
            "referring_main_domains": obj.get("referring_main_domains"),
            "referring_main_domains_nofollow": obj.get("referring_main_domains_nofollow"),
            "referring_ips": obj.get("referring_ips"),
            "referring_subnets": obj.get("referring_subnets"),
            "referring_pages": obj.get("referring_pages"),
            "referring_pages_nofollow": obj.get("referring_pages_nofollow"),
            "referring_links_tld": obj.get("referring_links_tld"),
            "referring_links_types": obj.get("referring_links_types"),
            "referring_links_attributes": obj.get("referring_links_attributes"),
            "referring_links_platform_types": obj.get("referring_links_platform_types"),
            "referring_links_semantic_locations": obj.get("referring_links_semantic_locations"),
            "referring_links_countries": obj.get("referring_links_countries"),
        })

        additional_properties = {k: v for k, v in obj.items() if k not in cls.__properties}
        _obj.additional_properties = additional_properties
        return _obj