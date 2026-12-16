# GoogleExtendedReviewsSearch


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
**type** | **str** | type of element |[optional]|
**rank_group** | **StrictInt** | <em>position within a group of elements with identical <code>type</code> values</em><br>positions of elements with different <code>type</code> values are omitted from <code>rank_group</code> |[optional]|
**rank_absolute** | **StrictInt** | <em>absolute rank among all the listed reviews</em><br>absolute position among all reviews on the list |[optional]|
**position** | **str** | <em>the alignment of the review in SERP</em><br>can take the following values: <code>right</code> |[optional]|
**xpath** | **str** | <em>the <a href='https://en.wikipedia.org/wiki/XPath' rel='noopener noreferrer' target='_blank'>XPath</a> of the review</em> |[optional]|
**review_text** | **str** | <em>the content of the review</em> |[optional]|
**original_review_text** | **str** | <em>original content of the review</em><br>the original content of the review, no auto-translate applied |[optional]|
**time_ago** | **str** | <em>the time of publication</em><br>indicates the time (in the 'time ago' format) when the review was listed |[optional]|
**timestamp** | **str** | <em>date and time when a review was published</em><br>in the UTC format: “yyyy-mm-dd hh-mm-ss +00:00”<br>example:<br><code>2019-11-15 12:57:46 +00:00</code> |[optional]|
**rating** | **RatingInfo** | <em>the rating score submitted by the reviewer</em> |[optional]|
**reviews_count** | **StrictInt** | <em>total number of reviews submitted by the reviewer</em> |[optional]|
**photos_count** | **StrictInt** | <em>total number of photos submitted by the reviewer</em> |[optional]|
**local_guide** | **StrictBool** | <em>indicates whether the reviewer has a 'local guide' status</em> |[optional]|
**profile_name** | **str** | <em>profile name of the reviewer</em> |[optional]|
**profile_url** | **str** | <em>URL of the reviewer's profile</em> |[optional]|
**review_url** | **str** | <em>the URL of the review</em> |[optional]|
**profile_image_url** | **str** | <em>URL of the reviewer's profile image</em> |[optional]|
**owner_answer** | **str** | <em>text of the owner's response</em><br>the owner's response to the review |[optional]|
**original_owner_answer** | **str** | <em>original text of the owner's response</em><br>the original response to the review, no auto-translate applied |[optional]|
**owner_time_ago** | **str** | <em>publication time</em><br>indicates the time (in the 'time ago' format) when the owner submitted the response to the review |[optional]|
**owner_timestamp** | **str** | <em>date and time of the owner's reply to the review</em><br>in the UTC format: “yyyy-mm-dd hh-mm-ss +00:00”<br>example:<br><code>2019-11-15 12:57:46 +00:00</code> |[optional]|
**review_id** | **str** | <em>the unique identifier of a review on Google</em><br>example:<br><code>ChZDSUhNMG9nS0VJQ0FnSUMxbHFyMFlnEAE</code> |[optional]|
**images** | **List[Optional[AiModeImagesElementInfo]]** | <em>images submitted by the reviewer</em> |[optional]|
**review_highlights** | **List[Optional[ReviewHighlights]]** | <em>review highlights</em><br>contains highlighted review criteria and assessments |[optional]|
**source** | **Source** | <em>source of the review</em><br>contains information about the source where the review was posted |[optional]|