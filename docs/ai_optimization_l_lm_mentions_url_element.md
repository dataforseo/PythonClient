# AiOptimizationLLmMentionsUrlElement


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
**include_subpaths** | **StrictBool** | indicates if the subpaths of the target url will be included in the search<br>optional field<br>if set to true, all pages whose path starts with the target url path will be included in the search;<br>default value: false |[optional]|
**url** | **str** | target domain<br>required field if you don’t specify keyword<br>a domain should be specified without https:// and www. |[optional]|