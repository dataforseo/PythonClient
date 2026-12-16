# GoogleReviewsSerpElementItem


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
**rank_group** | **StrictInt** | <em>group rank in SERP</em><br>position within a group of elements with identical <code>type</code> values;<br>positions of elements with different <code>type</code> values are omitted from <code>rank_group</code>;<br>always equals <code>0</code> for <code>desktop</code> |[optional]|
**rank_absolute** | **StrictInt** | <em>absolute rank in SERP</em><br>absolute position among all the elements in SERP<br>always equals <code>0</code> for <code>desktop</code> |[optional]|
**page** | **StrictInt** | <em>search results page number</em><br>indicates the number of the SERP page on which the element is located |[optional]|
**reviews_count** | **StrictInt** | <i>the number of reviews</i> |[optional]|
**rating** | **RatingInfo** | <em>the element's rating</em><br>the popularity rate based on reviews and displayed in SERP;<br>if there is none, equals <code>null</code> |[optional]|
**place_id** | **str** | <em>the identifier of a place</em> |[optional]|
**feature** | **str** | <i>the additional feature of the review</i> |[optional]|
**cid** | **str** | <em>google-defined client id</em> |[optional]|