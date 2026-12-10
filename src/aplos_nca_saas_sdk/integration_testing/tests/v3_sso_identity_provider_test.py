"""
Copyright 2024-2026 Aplos Analytics
All Rights Reserved.   www.aplosanalytics.com   LICENSED MATERIALS
Property of Aplos Analytics, Utah, USA
"""

import time
from typing import List, Optional

from aws_lambda_powertools import Logger

from aplos_nca_saas_sdk._generated.models.sso_identity_provider_register_request import (
    SsoIdentityProviderRegisterRequest,
)
from aplos_nca_saas_sdk._generated.models.sso_identity_provider_secret_rotate_request import (
    SsoIdentityProviderSecretRotateRequest,
)
from aplos_nca_saas_sdk._generated.types import UNSET
from aplos_nca_saas_sdk.client import AplosApiError, AplosClient
from aplos_nca_saas_sdk.integration_testing.integration_test_base import (
    IntegrationTestBase,
)
from aplos_nca_saas_sdk.integration_testing.integration_test_response import (
    IntegrationTestResponse,
)

logger = Logger(service="V3SsoIdentityProviderTest")

SECONDS_PER_DAY = 86400


class _LifecycleStepFailed(Exception):
    """A lifecycle step returned a result that must stop the remaining steps."""


class V3SsoIdentityProviderTest(IntegrationTestBase):
    """Tenant-admin SSO identity provider lifecycle (NE-2061).

    For each enabled login (which must be a tenant administrator):
    register -> check (must pass) -> enable -> rotate secret -> disable -> delete.

    Uses the ``sso_identity_provider_test`` config section and a test Azure AD
    app registration. Skipped when that section is disabled or incomplete. A
    provider this test registered is always disabled and deleted at the end,
    even when a step fails; a cleanup failure is reported as an error.
    """

    def __init__(self):
        super().__init__(name="v3-sso-identity-provider", index=15)

    def test(self) -> bool:
        self.results.clear()
        sso_config = self.config.sso_identity_providers

        for login in self.config.logins.list:
            test_response = IntegrationTestResponse()
            test_response.name = self.name

            missing = (
                sso_config.missing_settings()
                if sso_config.enabled
                else ["section disabled"]
            )
            if not login.enabled or not self.config.logins.enabled or missing:
                if missing:
                    logger.info(
                        {"message": "skipping SSO lifecycle test", "missing": missing}
                    )
                test_response.skipped = True
                test_response.success = True
                self.results.append(test_response)
                continue

            errors: List[str] = []
            provider_name: Optional[str] = None
            client: Optional[AplosClient] = None
            try:
                client = AplosClient(host=login.host)
                client.login(username=login.username, password=login.password)
                sso = client.sso_identity_providers

                expires = time.time() + sso_config.secret_expires_days * SECONDS_PER_DAY
                logger.info(
                    {
                        "message": "sso: register",
                        "provider_name": sso_config.provider_name,
                    }
                )
                provider = sso.register(
                    SsoIdentityProviderRegisterRequest(
                        azure_tenant_id=sso_config.azure_tenant_id or "",
                        client_id=sso_config.client_id or "",
                        client_secret=sso_config.client_secret or "",
                        secret_expires_utc_ts=expires,
                        provider_name=sso_config.provider_name or UNSET,
                    )
                )
                provider_name = provider.provider_name
                if provider.status.value != "disabled":
                    errors.append(
                        f"new provider status is {provider.status.value}, expected disabled"
                    )

                logger.info({"message": "sso: check", "provider": provider_name})
                check = sso.check(provider_name)
                if not check.passed:
                    # Never enable a provider whose credentials failed the check.
                    raise _LifecycleStepFailed(f"check did not pass: {check.to_dict()}")

                logger.info({"message": "sso: enable", "provider": provider_name})
                enabled = sso.enable(provider_name)
                if enabled.status.value != "enabled":
                    errors.append(f"status after enable is {enabled.status.value}")

                logger.info(
                    {"message": "sso: rotate secret", "provider": provider_name}
                )
                sso.rotate_secret(
                    provider_name,
                    SsoIdentityProviderSecretRotateRequest(
                        client_secret=sso_config.client_secret or "",
                        secret_expires_utc_ts=expires + SECONDS_PER_DAY,
                    ),
                )

                status = sso.status()
                names = [
                    item.provider_name for item in (status.identity_providers or [])
                ]
                if provider_name not in names:
                    errors.append(f"{provider_name} missing from SSO status")

            except _LifecycleStepFailed as error:
                errors.append(str(error))
            except AplosApiError as error:
                errors.append(
                    f"{error.code or 'API_ERROR'} [HTTP {error.status_code}]: {error.message}"
                )
            except Exception as error:  # pylint: disable=broad-except
                errors.append(str(error))
            finally:
                if client is not None and provider_name:
                    errors.extend(self._clean_up(client, provider_name))

            if errors:
                test_response.error = "; ".join(errors)
            else:
                test_response.success = True
            self.results.append(test_response)

        return self.success()

    @staticmethod
    def _clean_up(client: AplosClient, provider_name: str) -> List[str]:
        """Disable then delete the provider. Returns any failures."""
        sso = client.sso_identity_providers
        try:
            logger.info({"message": "sso: disable", "provider": provider_name})
            sso.disable(provider_name)
            logger.info({"message": "sso: delete", "provider": provider_name})
            sso.delete(provider_name)
        except Exception as error:  # pylint: disable=broad-except
            return [f"cleanup of {provider_name} failed, delete it manually: {error}"]
        return []
