# BingFeaturedSnippetSerpElementItem


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
**domain** | **str** | <em>domain of the ad element in SERP</em> |[optional]|
**title** | **str** | <em>title of the ad element in SERP</em> |[optional]|
**description** | **str** | <em>description of the ad element in SERP</em> |[optional]|
**url** | **str** | <em>relevant URL of the ad element in SERP</em> |[optional]|
**breadcrumb** | **str** | <em>breadcrumb of the ad element in SERP</em> |[optional]|
**featured_title** | **str** | <em>the title of the featured snippets source page</em> |[optional]|
**timestamp** | **str** | <em>date and time when the result was published</em><br>            in the UTC format: “yyyy-mm-dd hh-mm-ss +00:00”<br>            example:<br>            <code class='long-string'>2019-11-15 12:57:46 +00:00</code> |[optional]|
**images** | **List[Optional[AiModeImagesElementInfo]]** | <em>images of the element</em><br>            if there are none, equals <code>null</code> |[optional]|
**table** | **Table** | <em>results table</em><br>            if there are none, equals <code>null</code> |[optional]|