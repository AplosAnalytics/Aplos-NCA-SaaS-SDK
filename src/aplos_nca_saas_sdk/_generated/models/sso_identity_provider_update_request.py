from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.sso_identity_provider_update_request_login_placement import (
    SsoIdentityProviderUpdateRequestLoginPlacement,
)
from ..models.sso_identity_provider_update_request_login_visibility import (
    SsoIdentityProviderUpdateRequestLoginVisibility,
)
from ..models.sso_identity_provider_update_request_status import (
    SsoIdentityProviderUpdateRequestStatus,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="SsoIdentityProviderUpdateRequest")


@_attrs_define
class SsoIdentityProviderUpdateRequest:
    """Change an identity provider. Any other field is rejected with 400.

    Attributes:
        display_name (str | Unset):
        client_id (str | Unset): Not allowed for managedBy=iac.
        secret_expires_utc_ts (float | Unset): Record a corrected secret expiry (Unix seconds, in the future) without
            changing the secret. Allowed for deployment-managed providers too. To replace the secret, use rotate-secret.
        login_visibility (SsoIdentityProviderUpdateRequestLoginVisibility | Unset): Deprecated: use loginPlacement
            (listed = home, hidden = none). Do not send both. Platform administrators only (NE-2080): a tenant administrator
            may only resend the current placement; a different one is 403 FORBIDDEN and nothing changes.
        login_placement (SsoIdentityProviderUpdateRequestLoginPlacement | Unset): Login page that shows this provider's
            button: home (/), form (/form), both (/ and /form) or none (email-domain lookup or the /sso/<provider> link).
            NE-2069. Platform administrators only (NE-2080): a tenant administrator may only resend the current placement; a
            different one is 403 FORBIDDEN and nothing changes.
        email_domains (list[str] | Unset): Email domains that route the login page to this provider (lower-case). Unique
            per deployment. Only platform administrators can set them. NE-2069. Send the full list; [] removes all.
        auto_provision (bool | Unset): Retired (NE-1991): SSO never creates users; add each user, with their roles,
            under Users. Only false is accepted; true returns 400.
        default_roles (list[str] | Unset): Retired (NE-1991): SSO never creates users; add each user, with their roles,
            under Users. Only an empty list is accepted; anything else returns 400.
        status (SsoIdentityProviderUpdateRequestStatus | Unset): enabled adds the provider to the login app client;
            disabled removes it.
    """

    display_name: str | Unset = UNSET
    client_id: str | Unset = UNSET
    secret_expires_utc_ts: float | Unset = UNSET
    login_visibility: SsoIdentityProviderUpdateRequestLoginVisibility | Unset = UNSET
    login_placement: SsoIdentityProviderUpdateRequestLoginPlacement | Unset = UNSET
    email_domains: list[str] | Unset = UNSET
    auto_provision: bool | Unset = UNSET
    default_roles: list[str] | Unset = UNSET
    status: SsoIdentityProviderUpdateRequestStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        display_name = self.display_name

        client_id = self.client_id

        secret_expires_utc_ts = self.secret_expires_utc_ts

        login_visibility: str | Unset = UNSET
        if not isinstance(self.login_visibility, Unset):
            login_visibility = self.login_visibility.value

        login_placement: str | Unset = UNSET
        if not isinstance(self.login_placement, Unset):
            login_placement = self.login_placement.value

        email_domains: list[str] | Unset = UNSET
        if not isinstance(self.email_domains, Unset):
            email_domains = self.email_domains

        auto_provision = self.auto_provision

        default_roles: list[str] | Unset = UNSET
        if not isinstance(self.default_roles, Unset):
            default_roles = self.default_roles

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if client_id is not UNSET:
            field_dict["clientId"] = client_id
        if secret_expires_utc_ts is not UNSET:
            field_dict["secretExpiresUtcTs"] = secret_expires_utc_ts
        if login_visibility is not UNSET:
            field_dict["loginVisibility"] = login_visibility
        if login_placement is not UNSET:
            field_dict["loginPlacement"] = login_placement
        if email_domains is not UNSET:
            field_dict["emailDomains"] = email_domains
        if auto_provision is not UNSET:
            field_dict["autoProvision"] = auto_provision
        if default_roles is not UNSET:
            field_dict["defaultRoles"] = default_roles
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        display_name = d.pop("displayName", UNSET)

        client_id = d.pop("clientId", UNSET)

        secret_expires_utc_ts = d.pop("secretExpiresUtcTs", UNSET)

        _login_visibility = d.pop("loginVisibility", UNSET)
        login_visibility: SsoIdentityProviderUpdateRequestLoginVisibility | Unset
        if isinstance(_login_visibility, Unset):
            login_visibility = UNSET
        else:
            login_visibility = SsoIdentityProviderUpdateRequestLoginVisibility(
                _login_visibility
            )

        _login_placement = d.pop("loginPlacement", UNSET)
        login_placement: SsoIdentityProviderUpdateRequestLoginPlacement | Unset
        if isinstance(_login_placement, Unset):
            login_placement = UNSET
        else:
            login_placement = SsoIdentityProviderUpdateRequestLoginPlacement(
                _login_placement
            )

        email_domains = cast(list[str], d.pop("emailDomains", UNSET))

        auto_provision = d.pop("autoProvision", UNSET)

        default_roles = cast(list[str], d.pop("defaultRoles", UNSET))

        _status = d.pop("status", UNSET)
        status: SsoIdentityProviderUpdateRequestStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = SsoIdentityProviderUpdateRequestStatus(_status)

        sso_identity_provider_update_request = cls(
            display_name=display_name,
            client_id=client_id,
            secret_expires_utc_ts=secret_expires_utc_ts,
            login_visibility=login_visibility,
            login_placement=login_placement,
            email_domains=email_domains,
            auto_provision=auto_provision,
            default_roles=default_roles,
            status=status,
        )

        sso_identity_provider_update_request.additional_properties = d
        return sso_identity_provider_update_request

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
