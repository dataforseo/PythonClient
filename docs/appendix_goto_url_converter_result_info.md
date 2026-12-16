# AppendixGotoUrlConverterResultInfo


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
**goto** | **str** | <em>the original goto redirect URL you specified in the task</em> |[optional]|
**url** | **str** | <em>the final destination URL the goto redirect points to</em><br>if the redirect cannot be resolved (for example, the link has expired), the field returns <code>null</code> |[optional]|