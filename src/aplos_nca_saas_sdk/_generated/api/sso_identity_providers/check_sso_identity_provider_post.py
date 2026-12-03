from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.check_sso_identity_provider_post_body import (
    CheckSsoIdentityProviderPostBody,
)
from ...models.check_sso_identity_provider_post_response_201 import (
    CheckSsoIdentityProviderPostResponse201,
)
from ...models.error_envelope import ErrorEnvelope
from ...types import Response


def _get_kwargs(
    tenant_id: str,
    provider_name: str,
    *,
    body: CheckSsoIdentityProviderPostBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v3/tenants/{tenant_id}/sso/identity-providers/{provider_name}/check".format(
            tenant_id=quote(str(tenant_id), safe=""),
            provider_name=quote(str(provider_name), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CheckSsoIdentityProviderPostResponse201 | ErrorEnvelope | None:
    if response.status_code == 201:
        response_201 = CheckSsoIdentityProviderPostResponse201.from_dict(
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
) -> Response[CheckSsoIdentityProviderPostResponse201 | ErrorEnvelope]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    tenant_id: str,
    provider_name: str,
    *,
    client: AuthenticatedClient,
    body: CheckSsoIdentityProviderPostBody,
) -> Response[CheckSsoIdentityProviderPostResponse201 | ErrorEnvelope]:
    """SSO (NE-1991): Check SSO Identity Provider credentials with Azure AD

    Args:
        tenant_id (str):
        provider_name (str):
        body (CheckSsoIdentityProviderPostBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CheckSsoIdentityProviderPostResponse201 | ErrorEnvelope]
    """

    kwargs = _get_kwargs(
        tenant_id=tenant_id,
        provider_name=provider_name,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    tenant_id: str,
    provider_name: str,
    *,
    client: AuthenticatedClient,
    body: CheckSsoIdentityProviderPostBody,
) -> CheckSsoIdentityProviderPostResponse201 | ErrorEnvelope | None:
    """SSO (NE-1991): Check SSO Identity Provider credentials with Azure AD

    Args:
        tenant_id (str):
        provider_name (str):
        body (CheckSsoIdentityProviderPostBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CheckSsoIdentityProviderPostResponse201 | ErrorEnvelope
    """

    return sync_detailed(
        tenant_id=tenant_id,
        provider_name=provider_name,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    tenant_id: str,
    provider_name: str,
    *,
    client: AuthenticatedClient,
    body: CheckSsoIdentityProviderPostBody,
) -> Response[CheckSsoIdentityProviderPostResponse201 | ErrorEnvelope]:
    """SSO (NE-1991): Check SSO Identity Provider credentials with Azure AD

    Args:
        tenant_id (str):
        provider_name (str):
        body (CheckSsoIdentityProviderPostBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CheckSsoIdentityProviderPostResponse201 | ErrorEnvelope]
    """

    kwargs = _get_kwargs(
        tenant_id=tenant_id,
        provider_name=provider_name,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    tenant_id: str,
    provider_name: str,
    *,
    client: AuthenticatedClient,
    body: CheckSsoIdentityProviderPostBody,
) -> CheckSsoIdentityProviderPostResponse201 | ErrorEnvelope | None:
    """SSO (NE-1991): Check SSO Identity Provider credentials with Azure AD

    Args:
        tenant_id (str):
        provider_name (str):
        body (CheckSsoIdentityProviderPostBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CheckSsoIdentityProviderPostResponse201 | ErrorEnvelope
    """

    return (
        await asyncio_detailed(
            tenant_id=tenant_id,
            provider_name=provider_name,
            client=client,
            body=body,
        )
    ).parsed
