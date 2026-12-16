# AppendixGotoUrlConverterRequestInfo


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
**goto_urls** | **List[Optional[str]]** | <em>goto redirect URLs to resolve</em><br><strong>required field</strong><br>an array of Google goto redirect URLs you want to convert into final destination URLs<br><strong>Note:</strong> you can specify up to 100 URLs in this array;<br>goto redirect URLs that cannot be resolved (for example, expired links) are returned in the results with the <code>null</code> value in the <code>url</code> field |[optional]|
**tag** | **str** | <p><em>user-defined task identifier</em><p>optional field<p><em>the character limit is 255</em><p>you can use this parameter to identify the task and match it with the result<p>you will find the specified <code>tag</code> value in the <code>data</code> object of the response</p> |[optional]|