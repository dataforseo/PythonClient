# HotelPriceItemInfo


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
**type** | **str** | type of element |[optional]|
**title** | **str** | <em>title of the hotel</em> |[optional]|
**price** | **StrictFloat** | <em>price per night</em> |[optional]|
**currency** | **str** | <em>price currency</em><br><code>USD</code> is applied by default, unless specified in the POST array |[optional]|
**url** | **str** | third-party page url<br>URL to the third-party website page with pricing information |[optional]|
**domain** | **str** | third-party domain<br>domain of the third-party website page with pricing information |[optional]|
**is_paid** | **StrictBool** | <em>indicates a paid hotel listing</strong></em><br>if <code>true</code>, related <code>hotel_search_item</code> is a paid ad<br>if <code>false</code>, related <code>hotel_search_item</code> is an organic hotel listing |[optional]|
**official_site** | **StrictBool** |  |[optional]|
**free_cancellation_until** | **str** | date until which free cancellation is available<br>in the UTC format: “yyyy-mm-dd hh-mm-ss +00:00”<br>equals null if free cancellation is not available for the selected dates |[optional]|
**offers** | **List[Optional[HotelInfoPriceOffer]]** |  |[optional]|