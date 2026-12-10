from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_envelope import ErrorEnvelope
from ...models.register_sso_identity_provider_post_response_201 import (
    RegisterSsoIdentityProviderPostResponse201,
)
from ...models.sso_identity_provider_register_request import (
    SsoIdentityProviderRegisterRequest,
)
from ...types import Response


def _get_kwargs(
    tenant_id: str,
    *,
    body: SsoIdentityProviderRegisterRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v3/tenants/{tenant_id}/sso/identity-providers".format(
            tenant_id=quote(str(tenant_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorEnvelope | RegisterSsoIdentityProviderPostResponse201 | None:
    if response.status_code == 201:
        response_201 = RegisterSsoIdentityProviderPostResponse201.from_dict(
            response.json()
        )

        return response_201

    if response.status_code == 400:
        response_400 = ErrorEnvelope.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorEnvelope.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ErrorEnvelope.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ErrorEnvelope.from_dict(response.json())

        return response_404

    if response.status_code == 500:
        response_500 = ErrorEnvelope.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorEnvelope | RegisterSsoIdentityProviderPostResponse201]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    tenant_id: str,
    *,
    client: AuthenticatedClient,
    body: SsoIdentityProviderRegisterRequest,
) -> Response[ErrorEnvelope | RegisterSsoIdentityProviderPostResponse201]:
    """SSO (NE-1991): Register SSO Identity Provider

    Args:
        tenant_id (str):
        body (SsoIdentityProviderRegisterRequest): Register an Azure AD identity provider. It is
            created disabled; enable it with PATCH after testing. Issuer and scopes are set by the
            server. A tenant administrator gets 403 SSO_NOT_ENTITLED (checked before the body is
            validated) unless the tenant's active subscription includes SSO (metadata.ssoEnabled);
            platform administrators are not limited. The login button text comes from the provider
            type ('Microsoft'); a displayName from older clients is ignored (NE-2094).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorEnvelope | RegisterSsoIdentityProviderPostResponse201]
    """

    kwargs = _get_kwargs(
        tenant_id=tenant_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    tenant_id: str,
    *,
    client: AuthenticatedClient,
    body: SsoIdentityProviderRegisterRequest,
) -> ErrorEnvelope | RegisterSsoIdentityProviderPostResponse201 | None:
    """SSO (NE-1991): Register SSO Identity Provider

    Args:
        tenant_id (str):
        body (SsoIdentityProviderRegisterRequest): Register an Azure AD identity provider. It is
            created disabled; enable it with PATCH after testing. Issuer and scopes are set by the
            server. A tenant administrator gets 403 SSO_NOT_ENTITLED (checked before the body is
            validated) unless the tenant's active subscription includes SSO (metadata.ssoEnabled);
            platform administrators are not limited. The login button text comes from the provider
            type ('Microsoft'); a displayName from older clients is ignored (NE-2094).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorEnvelope | RegisterSsoIdentityProviderPostResponse201
    """

    return sync_detailed(
        tenant_id=tenant_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    tenant_id: str,
    *,
    client: AuthenticatedClient,
    body: SsoIdentityProviderRegisterRequest,
) -> Response[ErrorEnvelope | RegisterSsoIdentityProviderPostResponse201]:
    """SSO (NE-1991): Register SSO Identity Provider

    Args:
        tenant_id (str):
        body (SsoIdentityProviderRegisterRequest): Register an Azure AD identity provider. It is
            created disabled; enable it with PATCH after testing. Issuer and scopes are set by the
            server. A tenant administrator gets 403 SSO_NOT_ENTITLED (checked before the body is
            validated) unless the tenant's active subscription includes SSO (metadata.ssoEnabled);
            platform administrators are not limited. The login button text comes from the provider
            type ('Microsoft'); a displayName from older clients is ignored (NE-2094).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorEnvelope | RegisterSsoIdentityProviderPostResponse201]
    """

    kwargs = _get_kwargs(
        tenant_id=tenant_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    tenant_id: str,
    *,
    client: AuthenticatedClient,
    body: SsoIdentityProviderRegisterRequest,
) -> ErrorEnvelope | RegisterSsoIdentityProviderPostResponse201 | None:
    """SSO (NE-1991): Register SSO Identity Provider

    Args:
        tenant_id (str):
        body (SsoIdentityProviderRegisterRequest): Register an Azure AD identity provider. It is
            created disabled; enable it with PATCH after testing. Issuer and scopes are set by the
            server. A tenant administrator gets 403 SSO_NOT_ENTITLED (checked before the body is
            validated) unless the tenant's active subscription includes SSO (metadata.ssoEnabled);
            platform administrators are not limited. The login button text comes from the provider
            type ('Microsoft'); a displayName from older clients is ignored (NE-2094).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorEnvelope | RegisterSsoIdentityProviderPostResponse201
    """

    return (
        await asyncio_detailed(
            tenant_id=tenant_id,
            client=client,
            body=body,
        )
    ).parsed
