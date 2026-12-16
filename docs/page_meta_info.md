# PageMetaInfo


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
**title** | **str** | page title |[optional]|
**charset** | **StrictInt** | code pageexample: 65001 |[optional]|
**follow** | **StrictBool** | indicates whether a page's 'meta robots' allows crawlers to follow the links on the pageif false, the page's 'meta robots' tag contains 'nofollow' parameter instructing crawlers not to follow the links on the page |[optional]|
**generator** | **str** | meta tag generator |[optional]|
**htags** | **Dict[str, Optional[List[Optional[str]]]]** | HTML header tags |[optional]|
**description** | **str** | content of the meta description tag |[optional]|
**favicon** | **str** | favicon of the page |[optional]|
**meta_keywords** | **str** | content of the keywords meta tag |[optional]|
**canonical** | **str** | canonical page |[optional]|
**internal_links_count** | **StrictInt** | number of internal links on the page |[optional]|
**external_links_count** | **StrictInt** | number of external links on the page |[optional]|
**inbound_links_count** | **StrictInt** | number of internal links pointing at the page |[optional]|
**images_count** | **StrictInt** | number of images on the page |[optional]|
**images_size** | **StrictInt** | total size of images on the page measured in bytes |[optional]|
**scripts_count** | **StrictInt** | number of scripts on the page |[optional]|
**scripts_size** | **StrictInt** | total size of scripts on the page measured in bytes |[optional]|
**stylesheets_count** | **StrictInt** | number of stylesheets on the page |[optional]|
**stylesheets_size** | **StrictInt** | total size of stylesheets on the page measured in bytes |[optional]|
**title_length** | **StrictInt** | length of the title tag in characters |[optional]|
**description_length** | **StrictInt** | length of the description tag in characters |[optional]|
**render_blocking_scripts_count** | **StrictInt** | number of scripts on the page that block page rendering |[optional]|
**render_blocking_stylesheets_count** | **StrictInt** | number of CSS styles on the page that block page rendering |[optional]|
**cumulative_layout_shift** | **StrictFloat** | Core Web Vitals metric measuring the layout stability of the pagemeasures the sum total of all individual layout shift scores for every unexpected layout shift that occurs during the entire lifespan of the page. Learn more. |[optional]|
**meta_title** | **str** | meta title of the pagemeta tag in the head section of an HTML document that defines the title of a page |[optional]|
**content** | **HtmlContentInfo** | overall information about content of the page |[optional]|
**deprecated_tags** | **List[Optional[str]]** | deprecated tags on the page |[optional]|
**duplicate_meta_tags** | **List[Optional[str]]** | duplicate meta tags on the page |[optional]|
**spell** | **HunspellInfo** | spellcheckhunspell spellcheck errors |[optional]|
**social_media_tags** | **Dict[str, Optional[str]]** | object of social media tags found on the pagecontains social media tags and their contentsupported tags include but are not limited to Open Graph and Twitter card |[optional]|
**broken_html** | **OnPageResourceIssueInfo** | resource errors and warnings |[optional]|