"""Offline tests for AplosClient.sso_identity_providers (NE-2061).

Uses httpx.MockTransport: checks the method, URL and body of each call, that
success envelopes are unwrapped, that API error codes surface as
AplosApiError, and that the client secret is only sent in the request body.
"""

from __future__ import annotations

import json
import logging
from typing import Any, Dict, List

import httpx
import pytest

from aplos_nca_saas_sdk._generated.client import AuthenticatedClient
from aplos_nca_saas_sdk._generated.models.sso_identity_provider_register_request import (
    SsoIdentityProviderRegisterRequest,
)
from aplos_nca_saas_sdk._generated.models.sso_identity_provider_secret_rotate_request import (
    SsoIdentityProviderSecretRotateRequest,
)
from aplos_nca_saas_sdk._generated.models.sso_identity_provider_update_request import (
    SsoIdentityProviderUpdateRequest,
)
from aplos_nca_saas_sdk.client import AplosApiError, AplosClient

HOST = "api.test.aplos-nca.com"
BASE = f"https://{HOST}/v3/tenants/t-1/sso"
SECRET = "super-secret-value-123"
PROVIDER = {
    "providerName": "AzureAD-contoso",
    "aplosTenantId": "t-1",
    "status": "disabled",
    "managedBy": "api",
}


def _envelope(data: Any, status: int = 200) -> Dict[str, Any]:
    return {
        "success": True,
        "statusCode": status,
        "timestamp": "2026-01-01T00:00:00Z",
        "data": data,
    }


def _error(code: str, message: str, status: int) -> Dict[str, Any]:
    return {
        "success": False,
        "statusCode": status,
        "timestamp": "2026-01-01T00:00:00Z",
        "error": {"message": message, "code": code},
    }


class _Recorder:
    """MockTransport handler that records requests and replays one response."""

    def __init__(self, status: int, body: Any) -> None:
        self.status = status
        self.body = body
        self.requests: List[httpx.Request] = []

    def __call__(self, request: httpx.Request) -> httpx.Response:
        self.requests.append(request)
        return httpx.Response(self.status, json=self.body)

    @property
    def last(self) -> httpx.Request:
        return self.requests[-1]

    def last_json(self) -> Any:
        return json.loads(self.last.content) if self.last.content else None


def _client(recorder: _Recorder) -> AplosClient:
    client = AplosClient(host=HOST, token="test.jwt", tenant_id="t-1", user_id="u-1")
    client._transport = AuthenticatedClient(
        base_url=f"https://{HOST}",
        token="test.jwt",
        httpx_args={"transport": httpx.MockTransport(recorder)},
    )
    return client


def _register_body() -> SsoIdentityProviderRegisterRequest:
    return SsoIdentityProviderRegisterRequest(
        azure_tenant_id="11111111-2222-3333-4444-555555555555",
        client_id="client-abc",
        client_secret=SECRET,
        secret_expires_utc_ts=1893456000,
        provider_name="AzureAD-contoso",
    )


def test_list_unwraps_identity_providers():
    recorder = _Recorder(
        200, _envelope({"identityProviders": [PROVIDER], "count": 1, "nextKey": None})
    )
    payload = _client(recorder).sso_identity_providers.list()

    assert recorder.last.method == "GET"
    assert str(recorder.last.url) == f"{BASE}/identity-providers"
    assert payload.count == 1
    assert payload.identity_providers[0].provider_name == "AzureAD-contoso"


def test_list_reads_whether_setup_is_allowed():
    """NE-2076: the list says whether the caller may add a provider."""
    recorder = _Recorder(
        200,
        _envelope(
            {
                "identityProviders": [],
                "count": 0,
                "nextKey": None,
                "ssoSetupAllowed": False,
            }
        ),
    )
    payload = _client(recorder).sso_identity_providers.list()

    assert payload.sso_setup_allowed is False


def test_get_uses_provider_name_and_explicit_tenant():
    recorder = _Recorder(200, _envelope(PROVIDER))
    provider = _client(recorder).sso_identity_providers.get(
        "AzureAD-contoso", tenant_id="t-9"
    )

    assert (
        str(recorder.last.url)
        == f"https://{HOST}/v3/tenants/t-9/sso/identity-providers/AzureAD-contoso"
    )
    assert provider.provider_name == "AzureAD-contoso"


def test_register_posts_body_and_returns_provider():
    recorder = _Recorder(201, _envelope(PROVIDER, 201))
    provider = _client(recorder).sso_identity_providers.register(_register_body())

    assert recorder.last.method == "POST"
    assert str(recorder.last.url) == f"{BASE}/identity-providers"
    sent = recorder.last_json()
    assert sent["clientId"] == "client-abc"
    assert sent["clientSecret"] == SECRET
    assert sent["azureTenantId"] == "11111111-2222-3333-4444-555555555555"
    assert sent["providerName"] == "AzureAD-contoso"
    assert "displayName" not in sent
    assert provider.provider_name == "AzureAD-contoso"


@pytest.mark.parametrize(
    "method_name, expected_status", [("enable", "enabled"), ("disable", "disabled")]
)
def test_enable_and_disable_patch_status(method_name, expected_status):
    recorder = _Recorder(200, _envelope({**PROVIDER, "status": expected_status}))
    provider = getattr(_client(recorder).sso_identity_providers, method_name)(
        "AzureAD-contoso"
    )

    assert recorder.last.method == "PATCH"
    assert str(recorder.last.url) == f"{BASE}/identity-providers/AzureAD-contoso"
    assert recorder.last_json() == {"status": expected_status}
    assert provider.status.value == expected_status


def test_update_sends_only_given_fields():
    recorder = _Recorder(200, _envelope({**PROVIDER, "clientId": "client-2"}))
    _client(recorder).sso_identity_providers.update(
        "AzureAD-contoso", SsoIdentityProviderUpdateRequest(client_id="client-2")
    )
    assert recorder.last_json() == {"clientId": "client-2"}


def test_rotate_secret_returns_provider_on_200():
    """The handler returns 200 (not the POST default 201); data must not be dropped."""
    recorder = _Recorder(200, _envelope(PROVIDER))
    provider = _client(recorder).sso_identity_providers.rotate_secret(
        "AzureAD-contoso",
        SsoIdentityProviderSecretRotateRequest(
            client_secret=SECRET, secret_expires_utc_ts=1893456000
        ),
    )

    assert recorder.last.method == "POST"
    assert str(recorder.last.url) == f"{BASE}/identity-providers/AzureAD-contoso/secret"
    assert recorder.last_json() == {
        "clientSecret": SECRET,
        "secretExpiresUtcTs": 1893456000,
    }
    assert provider is not None
    assert provider.provider_name == "AzureAD-contoso"


def test_check_posts_empty_body_and_returns_result():
    result_data = {"providerName": "AzureAD-contoso", "passed": True, "steps": []}
    recorder = _Recorder(
        201, _envelope(result_data, 201)
    )  # POST success default in the handlers
    result = _client(recorder).sso_identity_providers.check("AzureAD-contoso")

    assert recorder.last.method == "POST"
    assert str(recorder.last.url) == f"{BASE}/identity-providers/AzureAD-contoso/check"
    assert recorder.last_json() == {}
    assert result.passed is True
    assert result.provider_name == "AzureAD-contoso"


def test_delete_returns_none_on_204():
    """The handlers answer a successful DELETE with 204."""
    recorder = _Recorder(204, None)
    result = _client(recorder).sso_identity_providers.delete("AzureAD-contoso")

    assert recorder.last.method == "DELETE"
    assert str(recorder.last.url) == f"{BASE}/identity-providers/AzureAD-contoso"
    assert result is None


def test_check_still_parsed_if_answered_with_200():
    """The fallback keeps a mismatched success code from dropping the result."""
    recorder = _Recorder(
        200, _envelope({"providerName": "AzureAD-contoso", "passed": True, "steps": []})
    )
    result = _client(recorder).sso_identity_providers.check("AzureAD-contoso")
    assert result == {"providerName": "AzureAD-contoso", "passed": True, "steps": []}


def test_status_unwraps_identity_providers():
    status_item = {
        "providerName": "AzureAD-contoso",
        "secretStatus": "ok",
        "managedBy": "api",
    }
    recorder = _Recorder(
        200,
        _envelope({"identityProviders": [status_item], "count": 1, "nextKey": None}),
    )
    payload = _client(recorder).sso_identity_providers.status()

    assert str(recorder.last.url) == f"{BASE}/status"
    assert payload.identity_providers[0].secret_status.value == "ok"


@pytest.mark.parametrize(
    "status, code",
    [
        (409, "IAC_MANAGED"),
        (409, "IDP_ENABLED"),
        (409, "IDP_LIMIT_REACHED"),
        (400, "VALIDATION_ERROR"),
        (403, "FORBIDDEN"),
        (404, "NOT_FOUND"),
    ],
)
def test_api_errors_raise_with_code_and_status(status, code):
    recorder = _Recorder(status, _error(code, "refused", status))
    with pytest.raises(AplosApiError) as exc_info:
        _client(recorder).sso_identity_providers.delete("AzureAD-Aplos")
    assert exc_info.value.code == code
    assert exc_info.value.status_code == status


def test_secret_is_not_in_url_headers_or_logs(caplog):
    recorder = _Recorder(201, _envelope(PROVIDER, 201))
    with caplog.at_level(logging.DEBUG):
        _client(recorder).sso_identity_providers.register(_register_body())

    request = recorder.last
    assert SECRET not in str(request.url)
    assert all(SECRET not in value for value in request.headers.values())
    assert SECRET not in caplog.text


def test_error_does_not_echo_request_secret():
    recorder = _Recorder(
        400, _error("VALIDATION_ERROR", "clientSecret is too short", 400)
    )
    with pytest.raises(AplosApiError) as exc_info:
        _client(recorder).sso_identity_providers.register(_register_body())
    assert SECRET not in str(exc_info.value)
    assert SECRET not in repr(exc_info.value.details)


def test_discover_provider_posts_the_email_and_returns_the_name():
    recorder = _Recorder(200, _envelope({"providerName": "AzureAD-contoso"}))
    name = _client(recorder).sso_identity_providers.discover_provider(
        "jane@contoso.com"
    )

    assert recorder.last.method == "POST"
    assert str(recorder.last.url) == f"https://{HOST}/v3/app/sso/discover"
    assert recorder.last_json() == {"email": "jane@contoso.com"}
    assert name == "AzureAD-contoso"


def test_discover_provider_sends_the_page_when_given():
    recorder = _Recorder(200, _envelope({"providerName": None}))
    name = _client(recorder).sso_identity_providers.discover_provider(
        "eric@aplosanalytics.com", page="home"
    )

    assert recorder.last_json() == {"email": "eric@aplosanalytics.com", "page": "home"}
    assert name is None


def test_discover_provider_rejects_an_unknown_page_before_calling():
    recorder = _Recorder(200, _envelope({"providerName": None}))
    with pytest.raises(ValueError):
        _client(recorder).sso_identity_providers.discover_provider(
            "eric@aplosanalytics.com", page="admin"
        )


def test_discover_provider_miss_returns_none():
    recorder = _Recorder(200, _envelope({"providerName": None}))
    assert (
        _client(recorder).sso_identity_providers.discover_provider("jane@unknown.com")
        is None
    )


def test_discover_provider_bad_email_raises():
    recorder = _Recorder(
        400, _error("VALIDATION_ERROR", "A valid email address is required.", 400)
    )
    with pytest.raises(AplosApiError) as raised:
        _client(recorder).sso_identity_providers.discover_provider("not-an-email")
    assert raised.value.status_code == 400
