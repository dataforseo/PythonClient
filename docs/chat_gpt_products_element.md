# ChatGptProductsElement


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
**type** | **str** | type of element |[optional]|
**product_id** | **str** | <em>product id</em> |[optional]|
**merchants** | **str** | <em>merchant(s) offering the product</em> |[optional]|
**id_to_token_map** | **str** | <em>product identifier token</em><br>Base64-encoded token containing Google Shopping product IDs associated with the product |[optional]|
**title** | **str** | <em>title of the element</em> |[optional]|
**rating** | **RatingInfo** | <em>rating of the corresponding local business</em><br>popularity rate based on reviews as displayed in the results |[optional]|
**price** | **StrictFloat** | <em>product price</em> |[optional]|
**currency** | **str** | <em>currency of the listed price</em><br>ISO code of the currency applied to the price |[optional]|
**tag** | **str** | <em>tag text</em> |[optional]|
**url** | **str** | <em>URL</em> |[optional]|
**domain** | **str** | <em>domain</em> |[optional]|
**images** | **List[Optional[str]]** | <em>image URLs of the element</em><br>contains URLs leading to the images on the original resource or DataForSEO storage (in case the original source is not available) |[optional]|
**product_ids** | **List[Optional[ChatGptGoogleShoppingProduct]]** | <em>Google Shopping product identifiers</em><br>array of Google Shopping product IDs associated with the product |[optional]|