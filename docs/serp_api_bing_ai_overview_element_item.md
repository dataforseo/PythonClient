# SerpApiBingAiOverviewElementItem


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
**position** | **str** | <em>the alignment of the element in SERP</em><br>            can take the following values:<br>            <code>left</code>, <code>right</code> |[optional]|
**title** | **str** | <em>title of the result in SERP</em> |[optional]|
**text** | **str** | <em>text or description of the element in SERP</em> |[optional]|
**markdown** | **str** | <em>content of the element in markdown format</em> |[optional]|
**links** | **List[Optional[LinkElement]]** | <em>sitelinks</em><br>            the links shown below some search results<br>            if there are none, equals <code>null</code> |[optional]|
**images** | **List[Optional[AiModeImagesElementInfo]]** | <em>images of the element</em> |[optional]|
**references** | **List[Optional[AiModeAiOverviewReferenceInfo]]** | <em>references relevant to the element</em><br>            includes references to webpages that were used to generate the <code>ai_overview_element</code> |[optional]|