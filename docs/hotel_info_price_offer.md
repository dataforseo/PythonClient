# HotelInfoPriceOffer


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
**type** | **str** | type of element |[optional]|
**title** | **str** | <em>title of the hotel</em> |[optional]|
**price** | **StrictFloat** | <em>price per night</em> |[optional]|
**currency** | **str** | <em>price currency</em><br><code>USD</code> is applied by default, unless specified in the POST array |[optional]|
**url** | **str** | url of the price offer<br>URL to the page of the website where price offer appears |[optional]|
**max_visitors** | **StrictInt** | the maximal number of visitors<br>the maximum number of visitors for which the price offer is valid |[optional]|
**offer_images** | **List[Optional[str]]** | price offer images<br>URLs of the images featured in the price offer |[optional]|
**free_cancellation_until** | **str** | date until free cancellation is available<br>in the UTC format: “yyyy-mm-dd hh-mm-ss +00:00”<br>equals null if free cancellation is not available for the selected dates |[optional]|