# KnowledgeGraphSerpElementItem


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
**rank_group** | **StrictInt** | <em>group rank in SERP</em><br>position within a group of elements with identical <code>type</code> values<br>positions of elements with different <code>type</code> values are omitted from <code>rank_group</code> |[optional]|
**rank_absolute** | **StrictInt** | <em>absolute rank in SERP</em><br>absolute position among all the elements in SERP |[optional]|
**page** | **StrictInt** | <em>search results page number</em><br>indicates the number of the SERP page on which the element is located |[optional]|
**title** | **str** | <em>title of the result in SERP</em> |[optional]|
**subtitle** | **str** | <em>subtitle of the item</em> |[optional]|
**description** | **str** | <em>description of the results element in SERP</em> |[optional]|
**card_id** | **str** | <em>card id</em> |[optional]|
**url** | **str** | <em> relevant URL in SERP</em> |[optional]|
**image_url** | **str** | <em>URL of the image</em><br>the URL leading to the image on the original resource or DataForSEO storage (in case the original source is not available) |[optional]|
**logo_url** | **str** | <em>URL of the logo from knowledge graph</em> |[optional]|
**cid** | **str** | <em>google-defined client id</em><br>unique id of a local establishment;<br>can be used with <a href='/v3/reviews/google/overview/?php' target='_blank' rel='noopener noreferrer'>Google Reviews API</a> to get a full list of reviews |[optional]|
**items** | **List[Optional[BaseSerpApiKnowledgeGraphElementItem]]** | <em>additional items present in the element</em><br>if there are none, equals <code>null</code> |[optional]|