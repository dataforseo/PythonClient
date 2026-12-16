# GoogleBusinessQuestionItem


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
**type** | **str** | type of element |[optional]|
**rank_group** | **StrictInt** | <em>position within a group of elements with identical <code>type</code> values</em><br>positions of elements with different <code>type</code> values are omitted from <code>rank_group</code> |[optional]|
**rank_absolute** | **StrictInt** | <em>absolute rank among all the elements</em> |[optional]|
**question_id** | **str** | <em>ID of the question</em> |[optional]|
**url** | **str** | <em>URL of the question</em> |[optional]|
**profile_image_url** | **str** | <em>URL of the user's profile image</em> |[optional]|
**profile_url** | **str** | <em>URL of the user's profile</em> |[optional]|
**profile_name** | **str** | <em>displayed name of the user</em> |[optional]|
**question_text** | **str** | <em>current text of the question</em> |[optional]|
**original_question_text** | **str** | <em>original text of the question</em> |[optional]|
**time_ago** | **str** | <em>estimated time when the question was posted</em> |[optional]|
**timestamp** | **str** | <em>exact time when the question was posted</em> |[optional]|
**items** | **List[Optional[GoogleBusinessAnswerElement]]** | <em>array of items</em><br>items within <code>google_business_question_item</code> |[optional]|