# GooglePlaySearchOrganic


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
**type** | **str** | type of element |[optional]|
**rank_group** | **StrictInt** | <em>position within a group of elements with identical <code>type</code> values</em><br>positions of elements with different <code>type</code> values are omitted from <code>rank_group</code> |[optional]|
**rank_absolute** | **StrictInt** | <em>absolute rank in SERP</em><br>absolute position among all the elements in SERP |[optional]|
**position** | **str** | <em>the alignment of the element in SERP</em><br>can take the following values:<br><code>left</code>, <code>right</code> |[optional]|
**app_id** | **str** | <em>id of the app in a POST array</em> |[optional]|
**title** | **str** | <em>title of the app</em> |[optional]|
**url** | **str** | <em>URL to the app page on Google Play</em> |[optional]|
**icon** | **str** | <em>URL to the app icon</em> |[optional]|
**reviews_count** | **StrictInt** | <em>the total number of reviews of the app</em> |[optional]|
**rating** | **RatingInfo** | <em>average rating of the app</em> |[optional]|
**is_free** | **StrictBool** |  |[optional]|
**price** | **PriceInfo** |  |[optional]|
**developer** | **str** | <em>name of the app developer</em> |[optional]|
**developer_url** | **str** | <em>URL to the developer page on Google Play</em> |[optional]|