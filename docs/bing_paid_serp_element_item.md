# BingPaidSerpElementItem


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
**domain** | **str** | <em>domain of the ad element in SERP</em> |[optional]|
**title** | **str** | <em>title of the ad element in SERP</em> |[optional]|
**description** | **str** | <em>description of the ad element in SERP</em> |[optional]|
**url** | **str** | <em>relevant URL of the ad element in SERP</em> |[optional]|
**breadcrumb** | **str** | <em>breadcrumb of the ad element in SERP</em> |[optional]|
**website_name** | **str** | <em>website name in SERP</em> |[optional]|
**is_image** | **StrictBool** | <em>indicates whether the element contains an <code class='prettyprint'>image</code></em> |[optional]|
**is_video** | **StrictBool** | <em>indicates whether the element contains a <code class='prettyprint'>video</code></em> |[optional]|
**checks** | **List[Optional[str]]** |  |[optional]|
**images** | **List[Optional[AiModeImagesElementInfo]]** | <em>images of the element</em><br>            if there are none, equals <code>null</code> |[optional]|
**highlighted** | **List[Optional[str]]** | <em>words highlighted in bold within the results <code>description</code></em> |[optional]|
**extra** | **Dict[str, Optional[str]]** | <em>additional information about the result</em> |[optional]|
**description_rows** | **List[Optional[str]]** | <em>extended description</em><br>            if there is none, equals <code>null</code> |[optional]|
**links** | **List[Optional[AdLinkElement]]** | <em>links featured in the organic result</em> |[optional]|
**price** | **PriceInfo** | <em>price of booking a place for the specified dates of stay</em> |[optional]|
**rating** | **RatingInfo** | <em>the item's rating </em><br>            the popularity rate based on reviews and displayed in SERP |[optional]|