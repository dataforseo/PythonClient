# TrustpilotSearchOrganic


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
**type** | **str** | type of element |[optional]|
**rank_group** | **StrictInt** | <em>position within a group of elements with identical <code>type</code> values</em><br>positions of elements with different <code>type</code> values are omitted from <code>rank_group</code> |[optional]|
**rank_absolute** | **StrictInt** | <em>absolute rank among all the listed reviews</em><br>absolute position among all reviews on the list |[optional]|
**title** | **str** | <em>title of the establishment</em> |[optional]|
**domain** | **str** | <em>domain of the establishment</em> |[optional]|
**url** | **str** | <em>URL to the establishment</em> |[optional]|
**reviews_count** | **StrictInt** | <em>the total number of reviews</em> |[optional]|
**rating** | **RatingInfo** | <em>the rating score of the establishment submitted by reviewers</em> |[optional]|