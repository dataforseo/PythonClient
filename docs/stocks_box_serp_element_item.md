# StocksBoxSerpElementItem


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
**rank_group** | **StrictInt** | <em>group rank in SERP</em><br>position within a group of elements with identical <code>type</code> values;<br>positions of elements with different <code>type</code> values are omitted from <code>rank_group</code>;<br>always equals <code>0</code> for <code>desktop</code> |[optional]|
**rank_absolute** | **StrictInt** | <em>absolute rank in SERP</em><br>absolute position among all the elements in SERP<br>always equals <code>0</code> for <code>desktop</code> |[optional]|
**page** | **StrictInt** | <em>search results page number</em><br>indicates the number of the SERP page on which the element is located |[optional]|
**title** | **str** | <em>title of the row</em> |[optional]|
**source** | **str** | <i>source of the element</i><br>indicates the source of information included in the <code>recipes_element</code> |[optional]|
**snippet** | **str** | <em>text alongside the link title</em> |[optional]|
**price** | **PriceInfo** | <em>price indicated in the element</em> |[optional]|
**url** | **str** | <i>URL of the third-party review source</i> |[optional]|
**domain** | **str** | <em>domain of the website hosting the video</em> |[optional]|
**table** | **Table** | <em>table present in the element</em><br>the header and content of the table present in the element |[optional]|
**graph** | **Graph** | <em>contains data provided in the graph of the element</em> |[optional]|