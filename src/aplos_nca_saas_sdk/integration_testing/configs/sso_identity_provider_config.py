"""
Copyright 2024-2026 Aplos Analytics
All Rights Reserved.   www.aplosanalytics.com   LICENSED MATERIALS
Property of Aplos Analytics, Utah, USA
"""

import os
from typing import Any, Dict, List, Optional

from aplos_nca_saas_sdk.integration_testing.configs._config_base import ConfigBase


class SsoIdentityProviderConfig(ConfigBase):
    """
    SSO identity provider lifecycle test settings (NE-2061).

    Points at a test Azure AD app registration. The test registers a provider
    from it, checks it, enables, rotates the secret, disables and deletes it.

    The client secret is never read from the config file: ``client_secret_env``
    names the environment variable that holds it (default
    ``APLOS_SSO_TEST_CLIENT_SECRET``). The test is skipped unless the section is
    enabled and the directory id, client id and secret are all present.
    """

    DEFAULT_SECRET_ENV = "APLOS_SSO_TEST_CLIENT_SECRET"

    def __init__(self):
        super().__init__(enabled=False)
        self.azure_tenant_id: Optional[str] = None
        self.client_id: Optional[str] = None
        self.client_secret_env: str = self.DEFAULT_SECRET_ENV
        # NE-2094: the provider name replaces the retired button label. Empty means the
        # server generates one from the tenant name.
        self.provider_name: Optional[str] = None
        self.secret_expires_days: int = 30

    @property
    def client_secret(self) -> Optional[str]:
        """The secret, read from the environment at the time it is needed."""
        return os.getenv(self.client_secret_env) or None

    def missing_settings(self) -> List[str]:
        """Names of the required settings that are not set."""
        missing = []
        if not self.azure_tenant_id:
            missing.append("azure_tenant_id")
        if not self.client_id:
            missing.append("client_id")
        if not self.client_secret:
            missing.append(f"environment variable {self.client_secret_env}")
        return missing

    def load(self, test_config: Dict[str, Any]):
        """Load from the ``sso_identity_provider_test`` section (disabled when absent)."""
        self.enabled = bool(test_config.get("enabled", False))
        self.azure_tenant_id = test_config.get("azure_tenant_id")
        self.client_id = test_config.get("client_id")
        self.client_secret_env = test_config.get("client_secret_env") or self.DEFAULT_SECRET_ENV
        self.provider_name = test_config.get("provider_name") or None
        self.secret_expires_days = int(test_config.get("secret_expires_days", self.secret_expires_days))
