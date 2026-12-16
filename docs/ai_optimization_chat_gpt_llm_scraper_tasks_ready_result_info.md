# AiOptimizationChatGptLlmScraperTasksReadyResultInfo


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
**id** | **str** | <em>task identifier of the completed task</em><br><strong>unique task identifier in our system in the <a href='https://en.wikipedia.org/wiki/Universally_unique_identifier'>UUID</a> format</strong> |[optional]|
**se** | **str** | <em>search engine specified when setting the task</em> |[optional]|
**function** | **str** | <em>funciton type</em><br>example: <code>{{low_se_type_under}}</code> |[optional]|
**date_posted** | **str** | <em>date when the task was posted (in the UTC format)</em> |[optional]|
**tag** | **str** | <em>user-defined task identifier</em> |[optional]|
**endpoint_advanced** | **str** | <em>URL for collecting the results of the Advanced task</em><br>if the Advanced function is not supported in the specified endpoint, the value will be <code>null</code> |[optional]|
**endpoint_html** | **str** | <em>URL for collecting the results of the HTML task</em><br>if the HTML function is not supported in the specified endpoint, the value will be <code>null</code> |[optional]|