# GooglePlayInfoOrganic


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
**type** | **str** | type of element |[optional]|
**rank_group** | **StrictInt** | <em>position within a group of elements with identical <code>type</code> values</em><br>positions of elements with different <code>type</code> values are omitted from <code>rank_group</code> |[optional]|
**rank_absolute** | **StrictInt** | <em>absolute rank among all the listed apps</em><br>absolute position among all apps on the list |[optional]|
**position** | **str** | <em>the alignment of the element in SERP</em><br>can take the following values: <code>left</code> |[optional]|
**app_id** | **str** | <em>ID of the app</em> |[optional]|
**title** | **str** | <em>title of the app</em> |[optional]|
**url** | **str** | <em>URL to the app page on Google Play</em> |[optional]|
**icon** | **str** | <em>URL to the app icon</em> |[optional]|
**description** | **str** | <em>description of the app</em> |[optional]|
**reviews_count** | **StrictInt** | <em>the total number of reviews the app has</em> |[optional]|
**rating** | **RatingInfo** | <em>average rating of the app</em> |[optional]|
**price** | **PriceInfo** | <em>price of the app</em> |[optional]|
**is_free** | **StrictBool** | <em>indicates whether the app is free</em> |[optional]|
**main_category** | **str** | <em>main category of the app</em> |[optional]|
**installs** | **str** | <em>number of installs of the app</em><br>approximate number of installs as displayed on the app page |[optional]|
**installs_count** | **StrictInt** | <em>number of installs of the app</em><br>the exact number of installs of the app |[optional]|
**developer** | **str** | <em>name of the app developer</em> |[optional]|
**developer_id** | **str** | <em>ID of the app developer</em> |[optional]|
**developer_url** | **str** | <em>URL to the developer page on Google Play</em> |[optional]|
**developer_email** | **str** | <em>email address of the developer</em> |[optional]|
**developer_address** | **str** | <em>physical address of the developer</em> |[optional]|
**developer_website** | **str** | <em>official website of the developer</em> |[optional]|
**version** | **str** | <em>current version of the app</em> |[optional]|
**minimum_os_version** | **str** | <em>minimum OS version required to install the app</em> |[optional]|
**size** | **str** | <em>size of the app</em> |[optional]|
**released_date** | **str** | <em>date and time when the app was released</em><br>in the UTC format: “yyyy-mm-dd hh-mm-ss +00:00”;<br>example:<br><code>2019-11-15 12:57:46 +00:00</code> |[optional]|
**last_update_date** | **str** | <em>date and time when the app was last updated</em><br>in the UTC format: “yyyy-mm-dd hh-mm-ss +00:00”;<br>example:<br><code>2019-11-15 12:57:46 +00:00</code> |[optional]|
**update_notes** | **str** | <em>update notes</em><br>contains the latest update notes from the developer |[optional]|
**images** | **List[Optional[str]]** | <em>app images</em><br>contains URLs to the images published on the app page on Google Play |[optional]|
**videos** | **List[Optional[str]]** | <em>app videos</em><br>contains URLs to the video published on the app page on Google Play |[optional]|
**similar_apps** | **List[Optional[AppsInfo]]** | <em>similar apps</em><br>displays apps similar to the app in a POST request |[optional]|
**more_apps_by_developer** | **List[Optional[AppsInfo]]** | <em>similar apps</em><br>information about apps built by the same developer |[optional]|
**genres** | **List[Optional[str]]** | <em>app genres</em><br>contains relevant app categories |[optional]|
**tags** | **List[Optional[str]]** | <em>app tags</em><br>contains relevant app tags |[optional]|