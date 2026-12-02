"""Offline tests for the SSO identity provider integration test (NE-2061).

Covers config loading, the skip path, the full lifecycle against a mock API,
and that a provider is always cleaned up when a step fails.
"""

from __future__ import annotations

import json
from typing import Any, Dict, List

import httpx
import pytest

from aplos_nca_saas_sdk._generated.client import AuthenticatedClient
from aplos_nca_saas_sdk.client import AplosClient
from aplos_nca_saas_sdk.integration_testing.configs.sso_identity_provider_config import (
    SsoIdentityProviderConfig,
)
from aplos_nca_saas_sdk.integration_testing.integration_test_configurations import (
    TestConfiguration,
)
from aplos_nca_saas_sdk.integration_testing.tests.v3_sso_identity_provider_test import (
    V3SsoIdentityProviderTest,
)

SECRET_ENV = "APLOS_SSO_TEST_CLIENT_SECRET"
PROVIDER_NAME = "AzureAD-sdk-integration-test"


def _envelope(data: Any, status: int = 200) -> Dict[str, Any]:
    return {
        "success": True,
        "statusCode": status,
        "timestamp": "2026-01-01T00:00:00Z",
        "data": data,
    }


def _provider(status: str) -> Dict[str, Any]:
    return {"providerName": PROVIDER_NAME, "aplosTenantId": "t-1", "status": status}


class _FakeSsoApi:
    """Minimal stateful stand-in for the tenant SSO routes."""

    def __init__(self, check_passes: bool = True) -> None:
        self.check_passes = check_passes
        self.calls: List[str] = []
        self.status = "none"

    def __call__(self, request: httpx.Request) -> httpx.Response:
        path = request.url.path
        self.calls.append(f"{request.method} {path.split('/sso/')[-1]}")
        body = json.loads(request.content) if request.content else {}
        if request.method == "POST" and path.endswith("/identity-providers"):
            self.status = "disabled"
            return httpx.Response(201, json=_envelope(_provider("disabled"), 201))
        if path.endswith("/check"):
            return httpx.Response(
                200,
                json=_envelope(
                    {
                        "providerName": PROVIDER_NAME,
                        "passed": self.check_passes,
                        "steps": [],
                    }
                ),
            )
        if request.method == "PATCH":
            self.status = body["status"]
            return httpx.Response(200, json=_envelope(_provider(self.status)))
        if path.endswith("/secret"):
            return httpx.Response(200, json=_envelope(_provider(self.status)))
        if path.endswith("/status"):
            return httpx.Response(
                200,
                json=_envelope(
                    {
                        "identityProviders": [
                            {"providerName": PROVIDER_NAME, "secretStatus": "ok"}
                        ],
                        "count": 1,
                        "nextKey": None,
                    }
                ),
            )
        if request.method == "DELETE":
            self.status = "deleted"
            return httpx.Response(
                200, json=_envelope({"providerName": PROVIDER_NAME, "deleted": True})
            )
        return httpx.Response(404, json={"message": "unexpected route"})


def _config(enabled: bool = True) -> TestConfiguration:
    config = TestConfiguration()
    config.logins.add(
        username="admin@example.com", password="pw", host="api.test.aplos-nca.com"
    )
    config.sso_identity_providers.load(
        {
            "enabled": enabled,
            "azure_tenant_id": "11111111-2222-3333-4444-555555555555",
            "client_id": "client-abc",
        }
    )
    return config


@pytest.fixture
def fake_login(monkeypatch):
    """Make AplosClient.login use a mock transport instead of Cognito."""
    api = _FakeSsoApi()

    def login(self: AplosClient, username: str, password: str) -> AplosClient:
        self._token = "test.jwt"
        self._tenant_id = "t-1"
        self._user_id = "u-1"
        self._transport = AuthenticatedClient(
            base_url="https://api.test.aplos-nca.com",
            token="test.jwt",
            httpx_args={"transport": httpx.MockTransport(api)},
        )
        return self

    monkeypatch.setattr(AplosClient, "login", login)
    return api


def _run(config: TestConfiguration) -> V3SsoIdentityProviderTest:
    test = V3SsoIdentityProviderTest()
    test.config = config
    test.test()
    return test


def test_config_is_disabled_when_section_absent():
    config = SsoIdentityProviderConfig()
    config.load({})
    assert config.enabled is False


def test_config_reads_secret_from_named_env_var(monkeypatch):
    monkeypatch.setenv("MY_SECRET", "s3cret")
    config = SsoIdentityProviderConfig()
    config.load({"client_secret_env": "MY_SECRET"})
    assert config.client_secret == "s3cret"


def test_config_reports_missing_settings(monkeypatch):
    monkeypatch.delenv(SECRET_ENV, raising=False)
    config = SsoIdentityProviderConfig()
    config.load({"enabled": True})
    assert config.missing_settings() == [
        "azure_tenant_id",
        "client_id",
        f"environment variable {SECRET_ENV}",
    ]


def test_skipped_without_secret(monkeypatch, fake_login):
    monkeypatch.delenv(SECRET_ENV, raising=False)
    test = _run(_config())
    assert test.skipped_count() == 1
    assert test.success() is True
    assert fake_login.calls == []


def test_skipped_when_disabled(monkeypatch, fake_login):
    monkeypatch.setenv(SECRET_ENV, "s3cret")
    test = _run(_config(enabled=False))
    assert test.skipped_count() == 1
    assert fake_login.calls == []


def test_full_lifecycle_passes_and_cleans_up(monkeypatch, fake_login):
    monkeypatch.setenv(SECRET_ENV, "s3cret")
    test = _run(_config())

    assert test.errors() == []
    assert test.success() is True
    provider_path = f"identity-providers/{PROVIDER_NAME}"
    assert fake_login.calls == [
        "POST identity-providers",
        f"POST {provider_path}/check",
        f"PATCH {provider_path}",
        f"POST {provider_path}/secret",
        "GET status",
        f"PATCH {provider_path}",
        f"DELETE {provider_path}",
    ]
    assert fake_login.status == "deleted"


def test_failed_check_is_an_error_and_still_cleans_up(monkeypatch, fake_login):
    monkeypatch.setenv(SECRET_ENV, "s3cret")
    fake_login.check_passes = False
    test = _run(_config())

    assert test.success() is False
    assert "check did not pass" in test.errors()[0]
    provider_path = f"identity-providers/{PROVIDER_NAME}"
    # No enable or rotate after a failed check; straight to cleanup.
    assert fake_login.calls == [
        "POST identity-providers",
        f"POST {provider_path}/check",
        f"PATCH {provider_path}",
        f"DELETE {provider_path}",
    ]
    assert fake_login.status == "deleted"
