# AppendixUserDataResultInfo


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
**login** | **str** | <em>your login</em> |[optional]|
**timezone** | **str** | <em>your time zone</em><br><strong>can be set in your profile settings</strong> |[optional]|
**rates** | **AppendixRatesData** | <em>your API rates</em> |[optional]|
**money** | **AppendixMoneyData** | <em>section of your spending, USD</em> |[optional]|
**price** | **AppendixPriceData** | <em>pricing</em> |[optional]|
**backlinks_subscription_expiry_date** | **str** | <em>expiry date of the backlinks api subscription</em><br><strong>Note:</strong> the Backlinks API subscription format was removed, and this field is deprecated |[optional]|
**llm_mentions_subscription_expiry_date** | **str** | <em>expiry date of the llm mentions api subscription</em><br><strong>Note:</strong> the LLM Mentions API subscription format was removed, and this field is deprecated |[optional]|