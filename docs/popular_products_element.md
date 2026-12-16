# PopularProductsElement


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
**type** | **str** | type of element |[optional]|
**title** | **str** | <em>title of a given link element</em> |[optional]|
**url** | **str** | <em>source URL</em> |[optional]|
**domain** | **str** | <em>domain where a link points</em> |[optional]|
**description** | **str** | <em>link description</em> |[optional]|
**more_sellers** | **StrictBool** | <em>indicates whether the product is sold by multiple sellers</em> |[optional]|
**seller** | **str** | <em>seller of the product</em> |[optional]|
**group_title** | **str** | <em>title of the hotel listing's group</em> |[optional]|
**group_source** | **str** | <em>domain or brand name of the hotel listing's group</em> |[optional]|
**image_url** | **str** | <em>URL of the image</em><br>the URL leading to the image on the original resource or DataForSEO storage (in case the original source is not available) |[optional]|
**price** | **PriceInfo** | <em>price indicated in the element</em> |[optional]|
**rating** | **RatingInfo** | <em>the item's rating </em><br>the popularity rate based on reviews and displayed in SERP;<br>if there is none, equals <code>null</code> |[optional]|
**product_identifiers** | **ProductIdentifiers** | <em>identifiers of the product</em><br>can include the following identifiers: <code>product_id</code>, <code>data_docid</code>, <code>gid</code> |[optional]|