# AiOptimizationLlmMentionsMultiTargetMetricsLiveItem


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
**key** | **str** | grouping keythe specific identifier for the group dimension |[optional]|
**location** | **List[Optional[AggregatedMetricsItemInfo]]** | location-based groupingarray of objects containing mention metrics segmented by geographical location |[optional]|
**language** | **List[Optional[AggregatedMetricsItemInfo]]** | language-based groupingarray of objects containing mention metrics segmented by content language |[optional]|
**platform** | **List[Optional[AggregatedMetricsItemInfo]]** | platform-based groupingarray of group elements containing mention metrics segmented by AI platform |[optional]|
**sources_domain** | **List[Optional[AggregatedMetricsItemInfo]]** | found top source domains relevant to the targetarray of objects containing data on top domains that are cited as sources in LLM responseslearn more about the sources and how to retrieve LLM citation data at our Help Center |[optional]|
**search_results_domain** | **List[Optional[AggregatedMetricsItemInfo]]** | found top search results domains relevant to the targetarray of objects containing data on top domains that appear in search results related to LLM queries;Note: available only for chat_gpt |[optional]|
**brand_entities_title** | **List[Optional[AggregatedMetricsItemInfo]]** | data on brand entities relevant to the targetarray of objects containing data on brand entity titles that appear in search results related to LLM queriesNote: available only for chat_gpt |[optional]|
**brand_entities_category** | **List[Optional[AggregatedMetricsItemInfo]]** | data on brand entities relevant to the targetarray of objects containing data on brand entity categories that appear in search results related to LLM queries;Note: available only for chat_gpt |[optional]|
**total** | **AggregatedMetricsInfoTotalInfo** | data on total mentions and search volume for the target |[optional]|