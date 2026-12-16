# DictionarySerpElementItem


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
**rank_group** | **StrictInt** | <em>group rank in SERP</em><br><br>            position within a group of elements with identical <code>type</code> values<br><br>            positions of elements with different <code>type</code> values are omitted from <code>rank_group</code> |[optional]|
**rank_absolute** | **StrictInt** | <em>absolute rank in SERP</em><br><br>            absolute position among all the elements in SERP |[optional]|
**page** | **StrictInt** | <em>search results page number</em><br><br>            indicates the number of the SERP page on which the element is located |[optional]|
**title** | **str** | <em>title of the result in SERP</em> |[optional]|
**url** | **str** | <em> relevant URL of the Ad element in SERP</em> |[optional]|
**domain** | **str** | <em>domain in SERP</em> |[optional]|
**breadcrumb** | **str** | <em>breadcrumb of the Ad element in SERP</em> |[optional]|
**keyword** | **str** | <em>keyword highlighted in the result</em> |[optional]|
**snippet** | **str** | <em>snippet of the element</em> |[optional]|
**text** | **str** | <em>description of the results element in SERP</em> |[optional]|
**links** | **List[Optional[LinkElement]]** | <em>sitelinks</em><br><br>            the links shown below some of search results<br><br>            if there are none, equals <code>null</code> |[optional]|