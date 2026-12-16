# KnowledgeGraphHotelsBookingItemSerpElementItem


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
**rank_group** | **StrictInt** | <em>group rank in SERP</em><br>position within a group of elements with identical <code>type</code> values;<br>positions of elements with different <code>type</code> values are omitted from <code>rank_group</code>;<br>always equals <code>0</code> for <code>desktop</code> |[optional]|
**rank_absolute** | **StrictInt** | <em>absolute rank in SERP</em><br>absolute position among all the elements in SERP<br>always equals <code>0</code> for <code>desktop</code> |[optional]|
**page** | **StrictInt** | <em>search results page number</em><br>indicates the number of the SERP page on which the element is located |[optional]|
**title** | **str** | <em>title of the row</em> |[optional]|
**date_from** | **str** | <em>starting date of stay</em><br>in the format 'year-month-date'<br>example:<br>2019-11-15 |[optional]|
**date_to** | **str** | <em>ending date of stay</em><br>in the format 'year-month-date'<br>example:<br>2019-11-17 |[optional]|
**data_attrid** | **str** | <em>google defined data attribute ID</em><br>example:<br><code>action:listen_artist</code> |[optional]|
**items** | **List[Optional[KnowledgeGraphHotelsBookingElement]]** | <em>contains arrays of elements available in the list</em> |[optional]|