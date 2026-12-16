# DataLabsPaidSerpElementItem


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
**title** | **str** | <em>title of the result in SERP</em> |[optional]|
**domain** | **str** | <em>domain in SERP</em> |[optional]|
**description** | **str** | <em>description of the results element in SERP</em> |[optional]|
**breadcrumb** | **str** | <em>breadcrumb in SERP</em> |[optional]|
**url** | **str** | <em> relevant URL in SERP</em> |[optional]|
**checks** | **List[Optional[str]]** | <em>array of properties detected for the SERP element</em><br>lists the properties that are true for this element<br>each value in the array represents a detected property <br>example:<br>if <code>is_image</code> is present in the array, the element contains an image<br>possible values in the array:<br><code>is_image</code>, <code>is_video</code>, <code>is_featured_snippet</code>, <code>amp_version</code>, <code>is_malicious</code>, <code>is_web_story</code>, <code>is_highly_cited</code><br>equals <code>null</code> if none of the properties are detected for the element<br>learn more about the <code>checks</code> array in <a href='https://dataforseo.com/help-center/whats-a-checks-array-in-the-google-organic-serp-api' target='_blank'>this Help Center article</a> |[optional]|
**highlighted** | **List[Optional[str]]** | <em>words highlighted in bold within the results <code>description</code></em> |[optional]|
**extra** | **Dict[str, Optional[str]]** | <em>additional information about the result</em> |[optional]|
**description_rows** | **List[Optional[str]]** | <em>extended description</em><br>            if there is none, equals <code>null</code> |[optional]|
**links** | **List[Optional[AdLinkElement]]** | <em>sitelinks</em><br>            the links shown below some of Google's search results<br>            if there are none, equals <code>null</code> |[optional]|
**main_domain** | **str** | <em>primary domain name in SERP</em> |[optional]|
**relative_url** | **str** | <em>URL in SERP that does not specify the HTTPs protocol and domain name</em> |[optional]|
**etv** | **StrictFloat** | <em>estimated traffic volume</em><br>            estimated organic monthly traffic a featured URL delivers to the domain<br>            calculated as the product of CTR (click-through-rate) and search volume values of the returned keyword<br>            learn more about how the metric is calculated in <a href='https://dataforseo.com/help-center/how-is-etv-calculated' rel='noopener noreferrer' target='_blank'>this help center article</a> |[optional]|
**estimated_paid_traffic_cost** | **StrictFloat** | <em>estimated cost of converting organic search traffic into paid</em><br>            represents the estimated monthly cost of running ads for the returned keyword<br>            the metric is calculated as the product of organic <code>etv</code> and paid <code>cpc</code> values and indicates the cost of driving the estimated volume of monthly organic traffic through PPC advertising in Google Search<br>            learn more about how the metric is calculated in <a href='https://dataforseo.com/help-center/how-is-traffic-cost-calculated' rel='noopener noreferrer' target='_blank'>this help center article</a> |[optional]|
**clickstream_etv** | **StrictFloat** |  |[optional]|
**rank_changes** | **RankChanges** | <em>changes in rankings</em><br>            ranking changes of the SERP element compared to the preceding month;<br>            <strong>Note:</strong> the changes are calculated even if the preceding month is not included in a POST request |[optional]|
**backlinks_info** | **BacklinksInfo** | <em>backlinks information for the ranked website</em> |[optional]|
**rank_info** | **RankInfo** | <em>page and domain rank information</em> |[optional]|