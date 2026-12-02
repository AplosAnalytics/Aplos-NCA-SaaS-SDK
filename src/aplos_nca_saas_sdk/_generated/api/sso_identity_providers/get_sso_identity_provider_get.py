from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_envelope import ErrorEnvelope
from ...models.get_sso_identity_provider_get_response_200 import (
    GetSsoIdentityProviderGetResponse200,
)
from ...types import Response


def _get_kwargs(
    tenant_id: str,
    provider_name: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v3/tenants/{tenant_id}/sso/identity-providers/{provider_name}".format(
            tenant_id=quote(str(tenant_id), safe=""),
            provider_name=quote(str(provider_name), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorEnvelope | GetSsoIdentityProviderGetResponse200 | None:
    if response.status_code == 200:
        response_200 = GetSsoIdentityProviderGetResponse200.from_dict(response.json())

        return response_200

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
) -> Response[ErrorEnvelope | GetSsoIdentityProviderGetResponse200]:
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
) -> Response[ErrorEnvelope | GetSsoIdentityProviderGetResponse200]:
    """SSO (NE-1991): Get SSO Identity Provider

    Args:
        tenant_id (str):
        provider_name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorEnvelope | GetSsoIdentityProviderGetResponse200]
    """

    kwargs = _get_kwargs(
        tenant_id=tenant_id,
        provider_name=provider_name,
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
) -> ErrorEnvelope | GetSsoIdentityProviderGetResponse200 | None:
    """SSO (NE-1991): Get SSO Identity Provider

    Args:
        tenant_id (str):
        provider_name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorEnvelope | GetSsoIdentityProviderGetResponse200
    """

    return sync_detailed(
        tenant_id=tenant_id,
        provider_name=provider_name,
        client=client,
    ).parsed


async def asyncio_detailed(
    tenant_id: str,
    provider_name: str,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorEnvelope | GetSsoIdentityProviderGetResponse200]:
    """SSO (NE-1991): Get SSO Identity Provider

    Args:
        tenant_id (str):
        provider_name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorEnvelope | GetSsoIdentityProviderGetResponse200]
    """

    kwargs = _get_kwargs(
        tenant_id=tenant_id,
        provider_name=provider_name,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    tenant_id: str,
    provider_name: str,
    *,
    client: AuthenticatedClient,
) -> ErrorEnvelope | GetSsoIdentityProviderGetResponse200 | None:
    """SSO (NE-1991): Get SSO Identity Provider

    Args:
        tenant_id (str):
        provider_name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorEnvelope | GetSsoIdentityProviderGetResponse200
    """

    return (
        await asyncio_detailed(
            tenant_id=tenant_id,
            provider_name=provider_name,
            client=client,
        )
    ).parsed
