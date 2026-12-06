"""Domain namespaces for the AplosClient facade.

Each namespace exposes curated, ergonomic method names over the generated
per-operation functions. Session tenant_id / user_id are auto-filled; callers
may override by passing them explicitly. Every method returns the unwrapped
`data` (typed entity or list payload) and raises AplosApiError on API errors.

This module wires a representative, high-value subset of the 75 operations
(users, tenants, subscriptions, workflow/executions). The pattern is uniform
and extends to the remaining domains (file-system, report-templates,
audit-logs, feature-flags, metrics, validations, warm-up, maintenance,
site-messages) by adding namespaces the same way.
"""

from __future__ import annotations

from typing import Any, Optional

from aplos_nca_saas_sdk._generated.api.subscriptions import (
    get_tenant_subscription_active_get,
    get_tenant_subscription_get,
    get_tenant_subscriptions_get,
)
from aplos_nca_saas_sdk._generated.api.tenants import (
    get_tenant_get,
    list_tenant_get,
    upsert_tenant_post,
)
from aplos_nca_saas_sdk._generated.api.users import (
    delete_user_delete,
    get_user_get,
    list_users_get,
    upsert_users_post,
)
from aplos_nca_saas_sdk._generated.api.workflow import (
    workflow_get_history_get,
    workflow_get_lineage_get,
    workflow_get_root_get,
    workflow_get_status_get,
)
from aplos_nca_saas_sdk._generated.api.app_settings import discover_sso_provider_post
from aplos_nca_saas_sdk._generated.api.sso_identity_providers import (
    check_sso_identity_provider_post,
    delete_sso_identity_provider_delete,
    get_sso_identity_provider_get,
    get_sso_status_get,
    list_sso_identity_providers_get,
    register_sso_identity_provider_post,
    rotate_sso_identity_provider_secret_post,
    update_sso_identity_provider_patch,
)
from aplos_nca_saas_sdk._generated.models.check_sso_identity_provider_post_body import (
    CheckSsoIdentityProviderPostBody,
)
from aplos_nca_saas_sdk._generated.models.sso_discovery_request import (
    SsoDiscoveryRequest,
)
from aplos_nca_saas_sdk._generated.models.sso_discovery_request_page import (
    SsoDiscoveryRequestPage,
)
from aplos_nca_saas_sdk._generated.models.sso_identity_provider_register_request import (
    SsoIdentityProviderRegisterRequest,
)
from aplos_nca_saas_sdk._generated.models.sso_identity_provider_secret_rotate_request import (
    SsoIdentityProviderSecretRotateRequest,
)
from aplos_nca_saas_sdk._generated.models.sso_identity_provider_update_request import (
    SsoIdentityProviderUpdateRequest,
)
from aplos_nca_saas_sdk._generated.models.sso_identity_provider_update_request_status import (
    SsoIdentityProviderUpdateRequestStatus,
)
from aplos_nca_saas_sdk._generated.models.tenant_upsert_request import (
    TenantUpsertRequest,
)
from aplos_nca_saas_sdk._generated.models.user_upsert_request import UserUpsertRequest
from aplos_nca_saas_sdk.client._base import _DomainClient


class UsersClient(_DomainClient):
    """Operations under /v3/tenants/{tenant-id}/users."""

    def get(self, user_id: str, *, tenant_id: Optional[str] = None) -> Any:
        """Get a single user by id."""
        return self._call(
            get_user_get.sync,
            tenant_id=tenant_id or self._tenant_id,
            user_id=user_id,
        )

    def list(self, *, tenant_id: Optional[str] = None) -> Any:
        """List users in the tenant (pagination envelope with `users`)."""
        return self._call(
            list_users_get.sync,
            tenant_id=tenant_id or self._tenant_id,
        )

    def upsert(
        self, body: UserUpsertRequest, *, tenant_id: Optional[str] = None
    ) -> Any:
        """Create or update a user."""
        return self._call(
            upsert_users_post.sync,
            tenant_id=tenant_id or self._tenant_id,
            body=body,
        )

    def delete(self, user_id: str, *, tenant_id: Optional[str] = None) -> Any:
        """Delete a user."""
        return self._call(
            delete_user_delete.sync,
            tenant_id=tenant_id or self._tenant_id,
            user_id=user_id,
        )


class TenantsClient(_DomainClient):
    """Operations under /v3/tenants."""

    def get(self, tenant_id: Optional[str] = None) -> Any:
        """Get a single tenant (defaults to the session tenant)."""
        return self._call(get_tenant_get.sync, tenant_id=tenant_id or self._tenant_id)

    def list(self) -> Any:
        """List tenants (pagination envelope with `tenants`)."""
        return self._call(list_tenant_get.sync)

    def upsert(
        self, body: TenantUpsertRequest, *, tenant_id: Optional[str] = None
    ) -> Any:
        """Create or update a tenant."""
        return self._call(
            upsert_tenant_post.sync,
            tenant_id=tenant_id or self._tenant_id,
            body=body,
        )


class SubscriptionsClient(_DomainClient):
    """Operations under /v3/tenants/{tenant-id}/subscriptions."""

    def list(self, *, tenant_id: Optional[str] = None) -> Any:
        """List the tenant's subscriptions."""
        return self._call(
            get_tenant_subscriptions_get.sync, tenant_id=tenant_id or self._tenant_id
        )

    def get(self, subscription_id: str, *, tenant_id: Optional[str] = None) -> Any:
        """Get a single subscription by id."""
        return self._call(
            get_tenant_subscription_get.sync,
            tenant_id=tenant_id or self._tenant_id,
            subscription_id=subscription_id,
        )

    def active(self, *, tenant_id: Optional[str] = None) -> Any:
        """Get the tenant's active subscription."""
        return self._call(
            get_tenant_subscription_active_get.sync,
            tenant_id=tenant_id or self._tenant_id,
        )


class WorkflowClient(_DomainClient):
    """Analysis execution operations under /v3/tenants/{t}/users/{u}/executions."""

    def status(
        self,
        execution_id: str,
        *,
        tenant_id: Optional[str] = None,
        user_id: Optional[str] = None,
    ) -> Any:
        """Get an execution's current status/summary (typed Execution)."""
        return self._call(
            workflow_get_status_get.sync,
            tenant_id=tenant_id or self._tenant_id,
            user_id=user_id or self._user_id,
            execution_id=execution_id,
        )

    def root(
        self,
        execution_id: str,
        *,
        tenant_id: Optional[str] = None,
        user_id: Optional[str] = None,
    ) -> Any:
        """Get the root execution for a given execution."""
        return self._call(
            workflow_get_root_get.sync,
            tenant_id=tenant_id or self._tenant_id,
            user_id=user_id or self._user_id,
            execution_id=execution_id,
        )

    def lineage(
        self,
        execution_id: str,
        *,
        tenant_id: Optional[str] = None,
        user_id: Optional[str] = None,
    ) -> Any:
        """Get the execution lineage (ancestor chain)."""
        return self._call(
            workflow_get_lineage_get.sync,
            tenant_id=tenant_id or self._tenant_id,
            user_id=user_id or self._user_id,
            execution_id=execution_id,
        )

    def history(
        self, *, tenant_id: Optional[str] = None, user_id: Optional[str] = None
    ) -> Any:
        """List execution history (pagination envelope with `executions`)."""
        return self._call(
            workflow_get_history_get.sync,
            tenant_id=tenant_id or self._tenant_id,
            user_id=user_id or self._user_id,
        )


class SsoIdentityProvidersClient(_DomainClient):
    """Single sign-on identity providers under /v3/tenants/{tenant-id}/sso.

    Requires a tenant administrator (the ``manage_sso`` capability). New
    providers start disabled: register, ``check``, then ``enable``.

    The client secret is only ever sent in a request body. The API never
    returns it, and this client never logs it; avoid logging the request
    models yourself, since their ``repr`` includes the secret.
    """

    def list(self, *, tenant_id: Optional[str] = None) -> Any:
        """List the tenant's providers (envelope with ``identity_providers``)."""
        return self._call(
            list_sso_identity_providers_get.sync, tenant_id=tenant_id or self._tenant_id
        )

    def get(self, provider_name: str, *, tenant_id: Optional[str] = None) -> Any:
        """Get one provider by name (e.g. ``AzureAD-contoso``)."""
        return self._call(
            get_sso_identity_provider_get.sync,
            tenant_id=tenant_id or self._tenant_id,
            provider_name=provider_name,
        )

    def register(
        self,
        body: SsoIdentityProviderRegisterRequest,
        *,
        tenant_id: Optional[str] = None,
    ) -> Any:
        """Register an Azure AD provider. It is created disabled."""
        return self._call(
            register_sso_identity_provider_post.sync,
            tenant_id=tenant_id or self._tenant_id,
            body=body,
        )

    def update(
        self,
        provider_name: str,
        body: SsoIdentityProviderUpdateRequest,
        *,
        tenant_id: Optional[str] = None,
    ) -> Any:
        """Change display name, client id, visibility, provisioning or status."""
        return self._call(
            update_sso_identity_provider_patch.sync,
            tenant_id=tenant_id or self._tenant_id,
            provider_name=provider_name,
            body=body,
        )

    def enable(self, provider_name: str, *, tenant_id: Optional[str] = None) -> Any:
        """Enable a provider so it is offered at sign-in."""
        return self.update(
            provider_name,
            SsoIdentityProviderUpdateRequest(
                status=SsoIdentityProviderUpdateRequestStatus.ENABLED
            ),
            tenant_id=tenant_id,
        )

    def disable(self, provider_name: str, *, tenant_id: Optional[str] = None) -> Any:
        """Disable a provider; its users can no longer sign in with it."""
        return self.update(
            provider_name,
            SsoIdentityProviderUpdateRequest(
                status=SsoIdentityProviderUpdateRequestStatus.DISABLED
            ),
            tenant_id=tenant_id,
        )

    def rotate_secret(
        self,
        provider_name: str,
        body: SsoIdentityProviderSecretRotateRequest,
        *,
        tenant_id: Optional[str] = None,
    ) -> Any:
        """Replace the client secret and its expiry."""
        return self._call(
            rotate_sso_identity_provider_secret_post.sync,
            tenant_id=tenant_id or self._tenant_id,
            provider_name=provider_name,
            body=body,
        )

    def check(self, provider_name: str, *, tenant_id: Optional[str] = None) -> Any:
        """Check the directory id, client id and secret with Azure AD.

        No user is created. Returns the check result with per-step outcomes.
        """
        return self._call(
            check_sso_identity_provider_post.sync,
            tenant_id=tenant_id or self._tenant_id,
            provider_name=provider_name,
            body=CheckSsoIdentityProviderPostBody(),
        )

    def delete(self, provider_name: str, *, tenant_id: Optional[str] = None) -> Any:
        """Delete a disabled provider (an enabled one is refused)."""
        return self._call(
            delete_sso_identity_provider_delete.sync,
            tenant_id=tenant_id or self._tenant_id,
            provider_name=provider_name,
        )

    def status(self, *, tenant_id: Optional[str] = None) -> Any:
        """Secret expiry and health for each provider (envelope with ``identity_providers``)."""
        return self._call(
            get_sso_status_get.sync, tenant_id=tenant_id or self._tenant_id
        )

    def discover_provider(
        self, email: str, page: Optional[str] = None
    ) -> Optional[str]:
        """The provider the login page would use for ``email``, or ``None`` (NE-2069).

        Calls the public ``POST /v3/app/sso/discover`` route, which matches the
        email's domain against the providers' email domains. ``page`` (``"home"``
        or ``"form"``) asks as that login page does: only a provider usable from
        it is returned. Without ``page`` any placement matches. Every kind of miss
        returns ``None``; a malformed email raises ``AplosApiError`` (400) and an
        unknown ``page`` raises ``ValueError`` before any call is made.
        """
        body = SsoDiscoveryRequest(email=email)
        if page is not None:
            body = SsoDiscoveryRequest(email=email, page=SsoDiscoveryRequestPage(page))
        data = self._call(discover_sso_provider_post.sync, body=body)
        provider_name = getattr(data, "provider_name", None)
        if provider_name is None and isinstance(data, dict):
            provider_name = data.get("providerName")
        return provider_name or None
