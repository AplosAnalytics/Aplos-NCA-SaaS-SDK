# Aplos NCA SaaS SDK for python

Welcome to the Aplos NCA SaaS SDK for automating your PK Analysis.  A secure set of API's to connect to our Cloud System and automate your PK analysis.

This SDK works for our
- Trial Accounts (Multi Tenancy)
- Academic Accounts (Multi Tenancy)
- Professional Accounts (Multi Tenancy)
- Team Accounts (Single Tenancy)
- Enterprise Accounts (Single Tenancy)

## Use 🐍 python to perform an NCA Analysis with the Aplos NCA SaaS Solution.  
If you can make HTTPS 🔐 request 🛜 - you can automation your PK Analysis Workflow Systems.

## 👉 We use this for our demos 🚀🚀 👈
> We'll keep this maintained as we use it for our customer demo as well as Integration Testings.  
> So keep coming back for new features.
>
> If you're not sure how to get started, kick off the Integration Test Suite, set some break points
> and you'll see a wide range of example use cases.

## API Settings 🛑 A valid Aplos NCA Account is required. 🛑


> In order to run the executions and connect to our system, you will need a valid account with an active subscription (reach out for a trial subscription if you are evaluating our solutions).
>
> You'll need your username (email address and a password), a Cognito Client Id
> which allows the USER_PASSWORD_AUTH flow, and your API URL.
>
> Technically if you have your API Domain (from your account), you can use this to query for your Cognito Client Id  
> 
> Otherwise, the Client Id (aka Cognito Client Key) and API URL can be found in your user account.
>
> Your username is your email address and your password would have been provided to you during your
> onboarding or with a "forgot password" request and reset.


## API
You can use the API to integrate the Aplos NCA SaaS Cloud Solution into your workflow.
You can perform:
- Logins
- File Uploads
- PK Analysis Executions
- PK Analysis Results
- File Downloads
- PK Validations (run validations against our calculations engine)
- Tenant & User Management (for Team & Enterprise Accounts)
- Single sign-on (Azure AD) setup and secret rotation (for Team & Enterprise Accounts)
- and more...

### Single sign-on identity providers
Tenant administrators can add their own Azure AD (Microsoft Entra ID) directory for single sign-on.
A new provider starts **disabled**: register it, check it, then enable it.

```python
import time
from aplos_nca_saas_sdk.client import AplosClient, AplosApiError
from aplos_nca_saas_sdk._generated.models.sso_identity_provider_register_request import (
    SsoIdentityProviderRegisterRequest,
)
from aplos_nca_saas_sdk._generated.models.sso_identity_provider_secret_rotate_request import (
    SsoIdentityProviderSecretRotateRequest,
)

client = AplosClient(host="api.<your-domain>.aplos-nca.com")
client.login(username="admin@example.com", password="...")
sso = client.sso_identity_providers

provider = sso.register(SsoIdentityProviderRegisterRequest(
    azure_tenant_id="<directory (tenant) id>",
    client_id="<application (client) id>",
    client_secret="<client secret value>",          # never returned by the API
    secret_expires_utc_ts=time.time() + 180 * 86400,  # when the Azure secret expires
    display_name="Contoso",
))
name = provider.provider_name                       # e.g. "AzureAD-contoso"

result = sso.check(name)                            # checks the ids and secret with Azure; creates no user
if result.passed:
    sso.enable(name)                                # now offered at sign-in

sso.status()                                        # secret expiry per provider
sso.rotate_secret(name, SsoIdentityProviderSecretRotateRequest(
    client_secret="<new secret>", secret_expires_utc_ts=time.time() + 180 * 86400,
))

sso.disable(name)
try:
    sso.delete(name)                                # only a disabled provider can be deleted
except AplosApiError as error:
    print(error.code, error.status_code)            # e.g. IDP_ENABLED 409
```

Errors raise `AplosApiError` with the API's `code` (for example `VALIDATION_ERROR`,
`IDP_LIMIT_REACHED`, `IAC_MANAGED`, `IDP_ENABLED`) and the HTTP status.
Do not log the request objects: their `repr` includes the client secret.


## API Integration Testing
You can use the integration testing to test your environment. You can also use the Integration Testing modules
to learn how to use the API.

## Source
Full source code can also be found on [GitHub](https://github.com/AplosAnalytics/Aplos-NCA-SaaS-SDK)

## Documentation
[The Docs](https://docs.aplosanalytics.com/)

## Corporate Home Page
[Aplos Analytics](https://aplosanalytics.com/)




