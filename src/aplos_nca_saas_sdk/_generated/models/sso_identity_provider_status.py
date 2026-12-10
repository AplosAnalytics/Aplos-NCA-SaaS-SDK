from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.sso_identity_provider_status_login_placement import (
    SsoIdentityProviderStatusLoginPlacement,
)
from ..models.sso_identity_provider_status_managed_by import (
    SsoIdentityProviderStatusManagedBy,
)
from ..models.sso_identity_provider_status_scope import SsoIdentityProviderStatusScope
from ..models.sso_identity_provider_status_secret_status import (
    SsoIdentityProviderStatusSecretStatus,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="SsoIdentityProviderStatus")


@_attrs_define
class SsoIdentityProviderStatus:
    """Secret expiry status of one SSO identity provider (NE-1991).

    Attributes:
        provider_name (str):
        secret_status (SsoIdentityProviderStatusSecretStatus): warning: 60 days or less; critical: 7 days or less;
            unknown: no expiry recorded.
        aplos_tenant_id (str | Unset):
        display_name (str | Unset):
        status (str | Unset):
        managed_by (SsoIdentityProviderStatusManagedBy | Unset):
        scope (SsoIdentityProviderStatusScope | Unset):
        tenant_locked (bool | Unset): true: signs in only the owning tenant's users. false: each user signs in to their
            own tenant.
        login_placement (SsoIdentityProviderStatusLoginPlacement | Unset): Login page that shows this provider's button:
            home (/), form (/form), both (/ and /form) or none (email-domain lookup or the /sso/<provider> link). NE-2069.
        email_domains (list[str] | Unset): Email domains that route the login page to this provider (lower-case). Unique
            per deployment. Only platform administrators can set them. NE-2069.
        replaced_by (None | str | Unset): The provider that took over when this one was replaced under a new name
            (NE-2063); null otherwise.
        days_until_expiry (int | None | Unset):
        secret_expires_utc_ts (float | None | Unset):
    """

    provider_name: str
    secret_status: SsoIdentityProviderStatusSecretStatus
    aplos_tenant_id: str | Unset = UNSET
    display_name: str | Unset = UNSET
    status: str | Unset = UNSET
    managed_by: SsoIdentityProviderStatusManagedBy | Unset = UNSET
    scope: SsoIdentityProviderStatusScope | Unset = UNSET
    tenant_locked: bool | Unset = UNSET
    login_placement: SsoIdentityProviderStatusLoginPlacement | Unset = UNSET
    email_domains: list[str] | Unset = UNSET
    replaced_by: None | str | Unset = UNSET
    days_until_expiry: int | None | Unset = UNSET
    secret_expires_utc_ts: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        provider_name = self.provider_name

        secret_status = self.secret_status.value

        aplos_tenant_id = self.aplos_tenant_id

        display_name = self.display_name

        status = self.status

        managed_by: str | Unset = UNSET
        if not isinstance(self.managed_by, Unset):
            managed_by = self.managed_by.value

        scope: str | Unset = UNSET
        if not isinstance(self.scope, Unset):
            scope = self.scope.value

        tenant_locked = self.tenant_locked

        login_placement: str | Unset = UNSET
        if not isinstance(self.login_placement, Unset):
            login_placement = self.login_placement.value

        email_domains: list[str] | Unset = UNSET
        if not isinstance(self.email_domains, Unset):
            email_domains = self.email_domains

        replaced_by: None | str | Unset
        if isinstance(self.replaced_by, Unset):
            replaced_by = UNSET
        else:
            replaced_by = self.replaced_by

        days_until_expiry: int | None | Unset
        if isinstance(self.days_until_expiry, Unset):
            days_until_expiry = UNSET
        else:
            days_until_expiry = self.days_until_expiry

        secret_expires_utc_ts: float | None | Unset
        if isinstance(self.secret_expires_utc_ts, Unset):
            secret_expires_utc_ts = UNSET
        else:
            secret_expires_utc_ts = self.secret_expires_utc_ts

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "providerName": provider_name,
                "secretStatus": secret_status,
            }
        )
        if aplos_tenant_id is not UNSET:
            field_dict["aplosTenantId"] = aplos_tenant_id
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if status is not UNSET:
            field_dict["status"] = status
        if managed_by is not UNSET:
            field_dict["managedBy"] = managed_by
        if scope is not UNSET:
            field_dict["scope"] = scope
        if tenant_locked is not UNSET:
            field_dict["tenantLocked"] = tenant_locked
        if login_placement is not UNSET:
            field_dict["loginPlacement"] = login_placement
        if email_domains is not UNSET:
            field_dict["emailDomains"] = email_domains
        if replaced_by is not UNSET:
            field_dict["replacedBy"] = replaced_by
        if days_until_expiry is not UNSET:
            field_dict["daysUntilExpiry"] = days_until_expiry
        if secret_expires_utc_ts is not UNSET:
            field_dict["secretExpiresUtcTs"] = secret_expires_utc_ts

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        provider_name = d.pop("providerName")

        secret_status = SsoIdentityProviderStatusSecretStatus(d.pop("secretStatus"))

        aplos_tenant_id = d.pop("aplosTenantId", UNSET)

        display_name = d.pop("displayName", UNSET)

        status = d.pop("status", UNSET)

        _managed_by = d.pop("managedBy", UNSET)
        managed_by: SsoIdentityProviderStatusManagedBy | Unset
        if isinstance(_managed_by, Unset):
            managed_by = UNSET
        else:
            managed_by = SsoIdentityProviderStatusManagedBy(_managed_by)

        _scope = d.pop("scope", UNSET)
        scope: SsoIdentityProviderStatusScope | Unset
        if isinstance(_scope, Unset):
            scope = UNSET
        else:
            scope = SsoIdentityProviderStatusScope(_scope)

        tenant_locked = d.pop("tenantLocked", UNSET)

        _login_placement = d.pop("loginPlacement", UNSET)
        login_placement: SsoIdentityProviderStatusLoginPlacement | Unset
        if isinstance(_login_placement, Unset):
            login_placement = UNSET
        else:
            login_placement = SsoIdentityProviderStatusLoginPlacement(_login_placement)

        email_domains = cast(list[str], d.pop("emailDomains", UNSET))

        def _parse_replaced_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        replaced_by = _parse_replaced_by(d.pop("replacedBy", UNSET))

        def _parse_days_until_expiry(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        days_until_expiry = _parse_days_until_expiry(d.pop("daysUntilExpiry", UNSET))

        def _parse_secret_expires_utc_ts(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        secret_expires_utc_ts = _parse_secret_expires_utc_ts(
            d.pop("secretExpiresUtcTs", UNSET)
        )

        sso_identity_provider_status = cls(
            provider_name=provider_name,
            secret_status=secret_status,
            aplos_tenant_id=aplos_tenant_id,
            display_name=display_name,
            status=status,
            managed_by=managed_by,
            scope=scope,
            tenant_locked=tenant_locked,
            login_placement=login_placement,
            email_domains=email_domains,
            replaced_by=replaced_by,
            days_until_expiry=days_until_expiry,
            secret_expires_utc_ts=secret_expires_utc_ts,
        )

        sso_identity_provider_status.additional_properties = d
        return sso_identity_provider_status

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
