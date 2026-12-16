# MerchantGoogleSellersTasksReadyResultInfo


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
**id** | **str** | <em>task identifier of the completed task</em><br><strong>unique task identifier in our system in the <a href='https://en.wikipedia.org/wiki/Universally_unique_identifier'>UUID</a> format</strong> |[optional]|
**se** | **str** | <em>search engine specified when setting the task</em> |[optional]|
**se_type** | **str** | <em>type of search engine</em><br>can take the following values: <code>shopping</code> |[optional]|
**date_posted** | **str** | <em>date when the task was posted (in the UTC format)</em> |[optional]|
**tag** | **str** | <em>user-defined task identifier</em> |[optional]|
**endpoint_advanced** | **str** | <em>URL for collecting the results of Google Shopping Sellers Advanced task</em> |[optional]|
**endpoint_html** | **str** | <em>URL for collecting the results of Google Shopping Sellers HTML task</em> |[optional]|