# MerchantAmazonSellersTaskGetAdvancedResultInfo


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
**asin** | **str** | <em><code>asin</code> received in a POST array</em><br>learn more about ASINs in <a href='https://dataforseo.com/help-center/asin-in-amazon-api' rel='noopener noreferrer' target='_blank'>this help center guide</a> |[optional]|
**type** | **str** | type of element |[optional]|
**se_domain** | **str** | <em>search engine domain received in a POST array</em> |[optional]|
**location_code** | **StrictInt** | <em>location code received in a POST array</em> |[optional]|
**language_code** | **str** | <em>language code received in a POST array</em> |[optional]|
**check_url** | **str** | <em>direct URL to Amazon results</em><br>you can use it to make sure the provided results are accurate |[optional]|
**datetime** | **str** | <em>date and time when the result was received</em><br>in the UTC format: “yyyy-mm-dd hh-mm-ss +00:00”<br>example:<br><code class='long-string'>2019-11-15 12:57:46 +00:00</code> |[optional]|
**title** | **str** | <em>product title</em><br>title of the product relevant to the <code>asin</code> received in a POST array |[optional]|
**image** | **str** | <em>product image url</em><br>image URL of the product relevant to the <code>asin</code> received in a POST array |[optional]|
**item_types** | **List[Optional[str]]** | <em>types of search results found in Amazon Sellers SERP</em><br>contains types of all search results (<code>items</code>) found in the returned SERP<br>possible item types:<br><code>amazon_seller_main_item</code>, <code>amazon_seller_item</code> |[optional]|
**items_count** | **StrictInt** | <em>the number of results returned in the <strong><code>items</code></strong> array</em> |[optional]|
**items** | **List[Optional[BaseMerchantAmazonSellersElementItem]]** | <em>items in SERP</em> |[optional]|