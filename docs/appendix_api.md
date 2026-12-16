# AppendixApi

All URIs are relative to *https://api.dataforseo.com*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
[**userData**](AppendixApi.md#userData) | **GET**  /v3/appendix/user_data  |
[**errors**](AppendixApi.md#errors) | **GET**  /v3/appendix/errors  |
[**webhookResend**](AppendixApi.md#webhookResend) | **POST**  /v3/appendix/webhook_resend  |
[**appendixStatus**](AppendixApi.md#appendixStatus) | **GET**  /v3/appendix/status  |
[**gotoUrlConverter**](AppendixApi.md#gotoUrlConverter) | **POST**  /v3/appendix/goto_url_converter  |

<a id="userData"></a>
# **userData**
> AppendixUserDataResponseInfo userData()


### Example
```python
from dataforseo_client import configuration as dfs_config, api_client as dfs_api_provider
from dataforseo_client.api.appendix_api import AppendixApi
from dataforseo_client.rest import ApiException

from pprint import pprint
try:
    # Configure HTTP basic authorization: basicAuth
    configuration = dfs_config.Configuration(username='USERNAME',password='PASSWORD')



    with dfs_api_provider.ApiClient(configuration) as api_client:
        # Create an instance of the API class
        appendix_api = AppendixApi(api_client)

        response = appendix_api.user_data()
except ApiException as e:
    print("Exception: %s\n" % e)
```

### Parameters


    
        This endpoint does not need any parameter.
    


### Return type

[**AppendixUserDataResponseInfo**](AppendixUserDataResponseInfo.md)

### Authorization

[basicAuth](../README.md#basicAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful operation |  -  |

<a id="errors"></a>
# **errors**
> AppendixErrorsResponseInfo errors()


### Example
```python
from dataforseo_client import configuration as dfs_config, api_client as dfs_api_provider
from dataforseo_client.api.appendix_api import AppendixApi
from dataforseo_client.rest import ApiException

from pprint import pprint
try:
    # Configure HTTP basic authorization: basicAuth
    configuration = dfs_config.Configuration(username='USERNAME',password='PASSWORD')



    with dfs_api_provider.ApiClient(configuration) as api_client:
        # Create an instance of the API class
        appendix_api = AppendixApi(api_client)

        response = appendix_api.errors()
except ApiException as e:
    print("Exception: %s\n" % e)
```

### Parameters


    
        This endpoint does not need any parameter.
    


### Return type

[**AppendixErrorsResponseInfo**](AppendixErrorsResponseInfo.md)

### Authorization

[basicAuth](../README.md#basicAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful operation |  -  |

<a id="webhookResend"></a>
# **webhookResend**
> AppendixWebhookResendResponseInfo webhookResend()


### Example
```python
from dataforseo_client import configuration as dfs_config, api_client as dfs_api_provider
from dataforseo_client.api.appendix_api import AppendixApi
from dataforseo_client.rest import ApiException
from dataforseo_client.models.list_optional_appendix_webhook_resend_request_info import List[Optional[AppendixWebhookResendRequestInfo]]

from pprint import pprint
try:
    # Configure HTTP basic authorization: basicAuth
    configuration = dfs_config.Configuration(username='USERNAME',password='PASSWORD')



    with dfs_api_provider.ApiClient(configuration) as api_client:
        # Create an instance of the API class
        appendix_api = AppendixApi(api_client)

        response = appendix_api.webhook_resend([AppendixWebhookResendRequestInfo(
            id="08161139-0001-0066-1000-06491d097ed5",
        )]
        )
except ApiException as e:
    print("Exception: %s\n" % e)
```

### Parameters

    | Name | Type | Description  | Notes |
    |------------- | ------------- | ------------- | -------------|
    | **** | [**List&lt;List[Optional[AppendixWebhookResendRequestInfo]]&gt;**](List[Optional[AppendixWebhookResendRequestInfo]].md)|  | [optional] |



### Return type

[**AppendixWebhookResendResponseInfo**](AppendixWebhookResendResponseInfo.md)

### Authorization

[basicAuth](../README.md#basicAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful operation |  -  |

<a id="appendixStatus"></a>
# **appendixStatus**
> AppendixStatusResponseInfo appendixStatus()


### Example
```python
from dataforseo_client import configuration as dfs_config, api_client as dfs_api_provider
from dataforseo_client.api.appendix_api import AppendixApi
from dataforseo_client.rest import ApiException

from pprint import pprint
try:
    # Configure HTTP basic authorization: basicAuth
    configuration = dfs_config.Configuration(username='USERNAME',password='PASSWORD')



    with dfs_api_provider.ApiClient(configuration) as api_client:
        # Create an instance of the API class
        appendix_api = AppendixApi(api_client)

        response = appendix_api.appendix_status()
except ApiException as e:
    print("Exception: %s\n" % e)
```

### Parameters


    
        This endpoint does not need any parameter.
    


### Return type

[**AppendixStatusResponseInfo**](AppendixStatusResponseInfo.md)

### Authorization

[basicAuth](../README.md#basicAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful operation |  -  |

<a id="gotoUrlConverter"></a>
# **gotoUrlConverter**
> AppendixGotoUrlConverterResponseInfo gotoUrlConverter()


### Example
```python
from dataforseo_client import configuration as dfs_config, api_client as dfs_api_provider
from dataforseo_client.api.appendix_api import AppendixApi
from dataforseo_client.rest import ApiException
from dataforseo_client.models.list_optional_appendix_goto_url_converter_request_info import List[Optional[AppendixGotoUrlConverterRequestInfo]]

from pprint import pprint
try:
    # Configure HTTP basic authorization: basicAuth
    configuration = dfs_config.Configuration(username='USERNAME',password='PASSWORD')



    with dfs_api_provider.ApiClient(configuration) as api_client:
        # Create an instance of the API class
        appendix_api = AppendixApi(api_client)

        response = appendix_api.goto_url_converter([AppendixGotoUrlConverterRequestInfo(
            goto_urls=[
                "https://google.com/goto?url=CAESzQEBxCJF16V04Pb-tcXAl05OtigBoKA1J3lVpfpzf09QOcqcQEvdCKlf94UJ6F4o_7naFKGaLy05DLlzRwmDBACWmsRwtv9Gn1XrwC_cB-4PVBvXlbtrrTHvgzoGDEK86Wx6vnACdTlQBORXRigBVXFH0HWFf3BKDOvZ47xsJiqRVhw-kP-w5jutgPFB74b9dXASP7NX2WuNgmlrsD2-URUlzOpeg86_xxPSzy9aazBdu_DLBbmNQIdmv5jO2QNZ9cjyxasjYoVTEJLllXxC&gsessionid=SudRKTC2r02VMqz3G2elfb71GwWNS_XTjKR0nEs9IXj1MD7drIatdg",
            ],
        )]
        )
except ApiException as e:
    print("Exception: %s\n" % e)
```

### Parameters

    | Name | Type | Description  | Notes |
    |------------- | ------------- | ------------- | -------------|
    | **** | [**List&lt;List[Optional[AppendixGotoUrlConverterRequestInfo]]&gt;**](List[Optional[AppendixGotoUrlConverterRequestInfo]].md)|  | [optional] |



### Return type

[**AppendixGotoUrlConverterResponseInfo**](AppendixGotoUrlConverterResponseInfo.md)

### Authorization

[basicAuth](../README.md#basicAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful operation |  -  |