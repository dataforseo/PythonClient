from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictFloat, StrictInt, StrictStr, StrictBool
from typing import Any, ClassVar, Dict, List, Optional, Union
from typing import Optional, Set, Any, Dict, List
from typing_extensions import Self




class KeywordProperties(BaseModel):
    """
    KeywordProperties
    """ # noqa: E501
    se_type: Optional[str] = Field(default=None, description=r"*search engine type*")
    core_keyword: Optional[str] = Field(default=None, description=r"*main keyword in a group*. contains the main keyword in a group determined by the synonym clustering algorithm. if the value is `null`, our database does not contain any keywords the corresponding algorithm could identify as synonymous with `keyword`")
    synonym_clustering_algorithm: Optional[str] = Field(default=None, description=r"*the algorithm used to identify synonyms*. possible values:. `keyword_metrics` - indicates the algorithm based on `keyword_info` parameters. `text_processing` - indicates the text-based algorithm. if the value is `null`, our database does not contain any keywords the corresponding algorithm could identify as synonymous with `keyword`")
    keyword_difficulty: Optional[StrictInt] = Field(default=None, description=r"*difficulty of ranking in the first top-10 organic results for a keyword*. indicates the chance of getting in top-10 organic results for a keyword on a logarithmic scale from 0 to 100;. calculated by analysing, among other parameters, link profiles of the first 10 pages in SERP;. learn more about the metric in [this help center guide](https://dataforseo.com/help-center/what-is-keyword-difficulty-and-how-is-it-calculated)")
    detected_language: Optional[str] = Field(default=None, description=r"*detected language of the keyword*. indicates the language of the keyword as identified by our system")
    is_another_language: Optional[StrictBool] = Field(default=None, description=r"*detected language of the keyword is different from the set language*. if `true`, the language set in the request does not match the language determined by our system for a given keyword")
    words_count: Optional[StrictInt] = Field(default=None, description=r"*number of words in the keyword*. indicates how many words the keyword consists of")
    __properties: ClassVar[List[str]] = [
        "se_type", 
        "core_keyword", 
        "synonym_clustering_algorithm", 
        "keyword_difficulty", 
        "detected_language", 
        "is_another_language", 
        "words_count", 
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
        _dict['core_keyword'] = self.core_keyword
        _dict['synonym_clustering_algorithm'] = self.synonym_clustering_algorithm
        _dict['keyword_difficulty'] = self.keyword_difficulty
        _dict['detected_language'] = self.detected_language
        _dict['is_another_language'] = self.is_another_language
        _dict['words_count'] = self.words_count
        return _dict


    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "se_type": obj.get("se_type"),
            "core_keyword": obj.get("core_keyword"),
            "synonym_clustering_algorithm": obj.get("synonym_clustering_algorithm"),
            "keyword_difficulty": obj.get("keyword_difficulty"),
            "detected_language": obj.get("detected_language"),
            "is_another_language": obj.get("is_another_language"),
            "words_count": obj.get("words_count"),
        })

        additional_properties = {k: v for k, v in obj.items() if k not in cls.__properties}
        _obj.additional_properties = additional_properties
        return _obj