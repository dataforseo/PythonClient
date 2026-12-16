# AmazonReviewItem


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
**type** | **str** | type of element |[optional]|
**rank_group** | **StrictInt** | <em>position within a group of elements with identical <code>type</code> values</em><br>positions of elements with different <code>type</code> values are omitted from <code>rank_group</code> |[optional]|
**rank_absolute** | **StrictInt** | <em>absolute rank among all the listed reviews</em><br>absolute position among all reviews on the list |[optional]|
**position** | **str** | <em>the alignment of the review in SERP</em><br>can take the following values: <code>right</code> |[optional]|
**xpath** | **str** | <em>the <a href='https://en.wikipedia.org/wiki/XPath'>XPath</a> of the element</em> |[optional]|
**verified** | **StrictBool** | <em>indicates whether the review has the 'Verified Purchase' mark</em> |[optional]|
**subtitle** | **str** | <em>subtitle of the review</em> |[optional]|
**helpful_votes** | **str** | <em>helpful votes count</em><br>number of users who clicked on the 'Helpful' button under the review text |[optional]|
**images** | **List[Optional[AiModeImagesElementInfo]]** | <em>images of the product submitted by the reviewer</em> |[optional]|
**videos** | **List[Optional[VideoElement]]** | <em>videos of the product submitted by the reviewer</em> |[optional]|
**user_profile** | **UserProfileInfo** | <em>user profile of the reviewer</em> |[optional]|
**title** | **str** | <em>title of the review</em> |[optional]|
**url** | **str** |  |[optional]|
**review_text** | **str** | <em>content of the review</em> |[optional]|
**publication_date** | **str** | <em>date and time when the review was published</em><br>in the UTC format: “yyyy-mm-dd hh-mm-ss +00:00”;<br>example:<br><code>2019-11-15 12:57:46 +00:00</code> |[optional]|
**rating** | **RatingInfo** | <em>the rating score submitted by the reviewer</em> |[optional]|