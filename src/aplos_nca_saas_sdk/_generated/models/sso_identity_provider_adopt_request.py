from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.sso_identity_provider_adopt_request_login_placement import (
    SsoIdentityProviderAdoptRequestLoginPlacement,
)
from ..models.sso_identity_provider_adopt_request_login_visibility import (
    SsoIdentityProviderAdoptRequestLoginVisibility,
)
from ..models.sso_identity_provider_adopt_request_scope import (
    SsoIdentityProviderAdoptRequestScope,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="SsoIdentityProviderAdoptRequest")


@_attrs_define
class SsoIdentityProviderAdoptRequest:
    """Adopt an existing identity provider into the registry. Nothing changes in Cognito or Secrets Manager; the current
    secret stays as it is.

        Attributes:
            aplos_tenant_id (str | Unset): Aplos tenant that owns the provider. Required when no record exists yet.
            scope (SsoIdentityProviderAdoptRequestScope | Unset):  Default: SsoIdentityProviderAdoptRequestScope.PLATFORM.
            display_name (str | Unset): Sign-in button label. Default: 'Microsoft'.
            login_visibility (SsoIdentityProviderAdoptRequestLoginVisibility | Unset): Deprecated: use loginPlacement
                (listed = home, hidden = none). Do not send both.
            login_placement (SsoIdentityProviderAdoptRequestLoginPlacement | Unset): Login page that shows this provider's
                button: home (/), form (/form), both (/ and /form) or none (email-domain lookup or the /sso/<provider> link).
                NE-2069. Default: what the record already implies, else home.
            secret_path (str | Unset): Secrets Manager name of the existing client secret. Defaults to the deployment's
                recorded path. Must exist and be under this deployment's SSO prefix.
            secret_expires_utc_ts (float | Unset): When the existing secret expires (Unix seconds), so expiry warnings work.
            dry_run (bool | Unset): true returns what would be written without writing it. Default: True.
    """

    aplos_tenant_id: str | Unset = UNSET
    scope: SsoIdentityProviderAdoptRequestScope | Unset = (
        SsoIdentityProviderAdoptRequestScope.PLATFORM
    )
    display_name: str | Unset = "Microsoft"
    login_visibility: SsoIdentityProviderAdoptRequestLoginVisibility | Unset = UNSET
    login_placement: SsoIdentityProviderAdoptRequestLoginPlacement | Unset = UNSET
    secret_path: str | Unset = UNSET
    secret_expires_utc_ts: float | Unset = UNSET
    dry_run: bool | Unset = True

    def to_dict(self) -> dict[str, Any]:
        aplos_tenant_id = self.aplos_tenant_id

        scope: str | Unset = UNSET
        if not isinstance(self.scope, Unset):
            scope = self.scope.value

        display_name = self.display_name

        login_visibility: str | Unset = UNSET
        if not isinstance(self.login_visibility, Unset):
            login_visibility = self.login_visibility.value

        login_placement: str | Unset = UNSET
        if not isinstance(self.login_placement, Unset):
            login_placement = self.login_placement.value

        secret_path = self.secret_path

        secret_expires_utc_ts = self.secret_expires_utc_ts

        dry_run = self.dry_run

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if aplos_tenant_id is not UNSET:
            field_dict["aplosTenantId"] = aplos_tenant_id
        if scope is not UNSET:
            field_dict["scope"] = scope
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if login_visibility is not UNSET:
            field_dict["loginVisibility"] = login_visibility
        if login_placement is not UNSET:
            field_dict["loginPlacement"] = login_placement
        if secret_path is not UNSET:
            field_dict["secretPath"] = secret_path
        if secret_expires_utc_ts is not UNSET:
            field_dict["secretExpiresUtcTs"] = secret_expires_utc_ts
        if dry_run is not UNSET:
            field_dict["dryRun"] = dry_run

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        aplos_tenant_id = d.pop("aplosTenantId", UNSET)

        _scope = d.pop("scope", UNSET)
        scope: SsoIdentityProviderAdoptRequestScope | Unset
        if isinstance(_scope, Unset):
            scope = UNSET
        else:
            scope = SsoIdentityProviderAdoptRequestScope(_scope)

        display_name = d.pop("displayName", UNSET)

        _login_visibility = d.pop("loginVisibility", UNSET)
        login_visibility: SsoIdentityProviderAdoptRequestLoginVisibility | Unset
        if isinstance(_login_visibility, Unset):
            login_visibility = UNSET
        else:
            login_visibility = SsoIdentityProviderAdoptRequestLoginVisibility(
                _login_visibility
            )

        _login_placement = d.pop("loginPlacement", UNSET)
        login_placement: SsoIdentityProviderAdoptRequestLoginPlacement | Unset
        if isinstance(_login_placement, Unset):
            login_placement = UNSET
        else:
            login_placement = SsoIdentityProviderAdoptRequestLoginPlacement(
                _login_placement
            )

        secret_path = d.pop("secretPath", UNSET)

        secret_expires_utc_ts = d.pop("secretExpiresUtcTs", UNSET)

        dry_run = d.pop("dryRun", UNSET)

        sso_identity_provider_adopt_request = cls(
            aplos_tenant_id=aplos_tenant_id,
            scope=scope,
            display_name=display_name,
            login_visibility=login_visibility,
            login_placement=login_placement,
            secret_path=secret_path,
            secret_expires_utc_ts=secret_expires_utc_ts,
            dry_run=dry_run,
        )

        return sso_identity_provider_adopt_request
