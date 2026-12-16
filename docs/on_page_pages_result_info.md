# OnPagePagesResultInfo


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
**crawl_progress** | **str** | status of the crawling sessionpossible values: in_progress, finished |[optional]|
**crawl_status** | **CrawlStatusInfo** | details of the crawling session |[optional]|
**search_after_token** | **str** |  |[optional]|
**current_offset** | **StrictInt** |  |[optional]|
**total_items_count** | **StrictInt** | total number of relevant items in the database |[optional]|
**items_count** | **StrictInt** | number of items in the results array |[optional]|
**items** | **List[Optional[BaseOnPageResourceItem]]** | items array |[optional]|