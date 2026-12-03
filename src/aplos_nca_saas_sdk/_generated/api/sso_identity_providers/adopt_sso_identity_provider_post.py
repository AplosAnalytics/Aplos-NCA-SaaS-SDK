from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.adopt_sso_identity_provider_post_response_200 import (
    AdoptSsoIdentityProviderPostResponse200,
)
from ...models.error_envelope import ErrorEnvelope
from ...models.sso_identity_provider_adopt_request import (
    SsoIdentityProviderAdoptRequest,
)
from ...types import Response


def _get_kwargs(
    provider_name: str,
    *,
    body: SsoIdentityProviderAdoptRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v3/platform/sso/identity-providers/{provider_name}/adopt".format(
            provider_name=quote(str(provider_name), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AdoptSsoIdentityProviderPostResponse200 | ErrorEnvelope | None:
    if response.status_code == 200:
        response_200 = AdoptSsoIdentityProviderPostResponse200.from_dict(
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
) -> Response[AdoptSsoIdentityProviderPostResponse200 | ErrorEnvelope]:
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
    body: SsoIdentityProviderAdoptRequest,
) -> Response[AdoptSsoIdentityProviderPostResponse200 | ErrorEnvelope]:
    """SSO: Adopt an existing identity provider into the registry; dry run by default (platform admins)

    Args:
        provider_name (str):
        body (SsoIdentityProviderAdoptRequest): Adopt an existing identity provider into the
            registry. Nothing changes in Cognito or Secrets Manager; the current secret stays as it
            is.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdoptSsoIdentityProviderPostResponse200 | ErrorEnvelope]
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
    body: SsoIdentityProviderAdoptRequest,
) -> AdoptSsoIdentityProviderPostResponse200 | ErrorEnvelope | None:
    """SSO: Adopt an existing identity provider into the registry; dry run by default (platform admins)

    Args:
        provider_name (str):
        body (SsoIdentityProviderAdoptRequest): Adopt an existing identity provider into the
            registry. Nothing changes in Cognito or Secrets Manager; the current secret stays as it
            is.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdoptSsoIdentityProviderPostResponse200 | ErrorEnvelope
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
    body: SsoIdentityProviderAdoptRequest,
) -> Response[AdoptSsoIdentityProviderPostResponse200 | ErrorEnvelope]:
    """SSO: Adopt an existing identity provider into the registry; dry run by default (platform admins)

    Args:
        provider_name (str):
        body (SsoIdentityProviderAdoptRequest): Adopt an existing identity provider into the
            registry. Nothing changes in Cognito or Secrets Manager; the current secret stays as it
            is.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdoptSsoIdentityProviderPostResponse200 | ErrorEnvelope]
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
    body: SsoIdentityProviderAdoptRequest,
) -> AdoptSsoIdentityProviderPostResponse200 | ErrorEnvelope | None:
    """SSO: Adopt an existing identity provider into the registry; dry run by default (platform admins)

    Args:
        provider_name (str):
        body (SsoIdentityProviderAdoptRequest): Adopt an existing identity provider into the
            registry. Nothing changes in Cognito or Secrets Manager; the current secret stays as it
            is.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdoptSsoIdentityProviderPostResponse200 | ErrorEnvelope
    """

    return (
        await asyncio_detailed(
            provider_name=provider_name,
            client=client,
            body=body,
        )
    ).parsed
