from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_envelope import ErrorEnvelope
from ...models.replace_sso_identity_provider_post_response_200 import (
    ReplaceSsoIdentityProviderPostResponse200,
)
from ...models.sso_identity_provider_replace_request import (
    SsoIdentityProviderReplaceRequest,
)
from ...types import Response


def _get_kwargs(
    provider_name: str,
    *,
    body: SsoIdentityProviderReplaceRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v3/platform/sso/identity-providers/{provider_name}/replace".format(
            provider_name=quote(str(provider_name), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorEnvelope | ReplaceSsoIdentityProviderPostResponse200 | None:
    if response.status_code == 200:
        response_200 = ReplaceSsoIdentityProviderPostResponse200.from_dict(
            response.json()
        )

        return response_200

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
) -> Response[ErrorEnvelope | ReplaceSsoIdentityProviderPostResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    provider_name: str,
    *,
    client: AuthenticatedClient,
    body: SsoIdentityProviderReplaceRequest,
) -> Response[ErrorEnvelope | ReplaceSsoIdentityProviderPostResponse200]:
    """SSO: Replace an identity provider under a new name (or restore the one it replaced); dry run by
    default (platform admins). NE-2063

    Args:
        provider_name (str):
        body (SsoIdentityProviderReplaceRequest): Re-create an identity provider under a new name
            (provider names cannot be changed). The new provider gets the old one's Azure directory,
            client id, client secret, owner, placement, email domains and status. When the new name is
            the provider this one replaced, that provider is restored instead (round trip). NE-2063.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorEnvelope | ReplaceSsoIdentityProviderPostResponse200]
    """

    kwargs = _get_kwargs(
        provider_name=provider_name,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    provider_name: str,
    *,
    client: AuthenticatedClient,
    body: SsoIdentityProviderReplaceRequest,
) -> ErrorEnvelope | ReplaceSsoIdentityProviderPostResponse200 | None:
    """SSO: Replace an identity provider under a new name (or restore the one it replaced); dry run by
    default (platform admins). NE-2063

    Args:
        provider_name (str):
        body (SsoIdentityProviderReplaceRequest): Re-create an identity provider under a new name
            (provider names cannot be changed). The new provider gets the old one's Azure directory,
            client id, client secret, owner, placement, email domains and status. When the new name is
            the provider this one replaced, that provider is restored instead (round trip). NE-2063.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorEnvelope | ReplaceSsoIdentityProviderPostResponse200
    """

    return sync_detailed(
        provider_name=provider_name,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    provider_name: str,
    *,
    client: AuthenticatedClient,
    body: SsoIdentityProviderReplaceRequest,
) -> Response[ErrorEnvelope | ReplaceSsoIdentityProviderPostResponse200]:
    """SSO: Replace an identity provider under a new name (or restore the one it replaced); dry run by
    default (platform admins). NE-2063

    Args:
        provider_name (str):
        body (SsoIdentityProviderReplaceRequest): Re-create an identity provider under a new name
            (provider names cannot be changed). The new provider gets the old one's Azure directory,
            client id, client secret, owner, placement, email domains and status. When the new name is
            the provider this one replaced, that provider is restored instead (round trip). NE-2063.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorEnvelope | ReplaceSsoIdentityProviderPostResponse200]
    """

    kwargs = _get_kwargs(
        provider_name=provider_name,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    provider_name: str,
    *,
    client: AuthenticatedClient,
    body: SsoIdentityProviderReplaceRequest,
) -> ErrorEnvelope | ReplaceSsoIdentityProviderPostResponse200 | None:
    """SSO: Replace an identity provider under a new name (or restore the one it replaced); dry run by
    default (platform admins). NE-2063

    Args:
        provider_name (str):
        body (SsoIdentityProviderReplaceRequest): Re-create an identity provider under a new name
            (provider names cannot be changed). The new provider gets the old one's Azure directory,
            client id, client secret, owner, placement, email domains and status. When the new name is
            the provider this one replaced, that provider is restored instead (round trip). NE-2063.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorEnvelope | ReplaceSsoIdentityProviderPostResponse200
    """

    return (
        await asyncio_detailed(
            provider_name=provider_name,
            client=client,
            body=body,
        )
    ).parsed
