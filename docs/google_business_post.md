# GoogleBusinessPost


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
**type** | **str** | type of element |[optional]|
**rank_group** | **StrictInt** | <em>position within a group of elements with identical <code>type</code> values</em><br>positions of elements with different <code>type</code> values are omitted from <code>rank_group</code> |[optional]|
**rank_absolute** | **StrictInt** | <em>absolute rank among all the listed updates</em><br>absolute position among all present elements |[optional]|
**position** | **str** | <em>the alignment of the element in SERP</em><br>can take the following values: <code>right</code> |[optional]|
**xpath** | **str** | <em>the <a href='https://en.wikipedia.org/wiki/XPath'>XPath</a> of the element</em> |[optional]|
**author** | **str** | <em>author of the post</em> |[optional]|
**snippet** | **str** | <em>additional content of a post</em> |[optional]|
**post_text** | **str** | <em>main content of a post</em> |[optional]|
**url** | **str** | <em>url of a post</em> |[optional]|
**images_url** | **str** | <em>url of an image included in the post</em> |[optional]|
**post_date** | **str** | <em>date when a post was published</em><br>in the following format:<br><code>'mm/dd/yyyy hh:mm:ss'</code> |[optional]|
**timestamp** | **str** | <em>time when a post was published</em><br>in the UTC format: “yyyy-mm-dd hh-mm-ss +00:00”<br>example:<br>2019-11-15 12:57:46 +00:00 |[optional]|
**links** | **List[Optional[LinkElement]]** | <em>links included in the post</em> |[optional]|