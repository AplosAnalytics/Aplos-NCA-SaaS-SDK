from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.discover_sso_provider_post_response_200 import (
    DiscoverSsoProviderPostResponse200,
)
from ...models.error_envelope import ErrorEnvelope
from ...models.sso_discovery_request import SsoDiscoveryRequest
from ...types import Response


def _get_kwargs(
    *,
    body: SsoDiscoveryRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v3/app/sso/discover",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DiscoverSsoProviderPostResponse200 | ErrorEnvelope | None:
    if response.status_code == 200:
        response_200 = DiscoverSsoProviderPostResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorEnvelope.from_dict(response.json())

        return response_400

    if response.status_code == 500:
        response_500 = ErrorEnvelope.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DiscoverSsoProviderPostResponse200 | ErrorEnvelope]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SsoDiscoveryRequest,
) -> Response[DiscoverSsoProviderPostResponse200 | ErrorEnvelope]:
    """SSO: Find the identity provider for an email domain on the login page (public, NE-2069)

    Args:
        body (SsoDiscoveryRequest): Email typed on the login page (NE-2069). Used only to read its
            domain; never stored or logged.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DiscoverSsoProviderPostResponse200 | ErrorEnvelope]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: SsoDiscoveryRequest,
) -> DiscoverSsoProviderPostResponse200 | ErrorEnvelope | None:
    """SSO: Find the identity provider for an email domain on the login page (public, NE-2069)

    Args:
        body (SsoDiscoveryRequest): Email typed on the login page (NE-2069). Used only to read its
            domain; never stored or logged.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DiscoverSsoProviderPostResponse200 | ErrorEnvelope
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SsoDiscoveryRequest,
) -> Response[DiscoverSsoProviderPostResponse200 | ErrorEnvelope]:
    """SSO: Find the identity provider for an email domain on the login page (public, NE-2069)

    Args:
        body (SsoDiscoveryRequest): Email typed on the login page (NE-2069). Used only to read its
            domain; never stored or logged.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DiscoverSsoProviderPostResponse200 | ErrorEnvelope]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: SsoDiscoveryRequest,
) -> DiscoverSsoProviderPostResponse200 | ErrorEnvelope | None:
    """SSO: Find the identity provider for an email domain on the login page (public, NE-2069)

    Args:
        body (SsoDiscoveryRequest): Email typed on the login page (NE-2069). Used only to read its
            domain; never stored or logged.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DiscoverSsoProviderPostResponse200 | ErrorEnvelope
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
