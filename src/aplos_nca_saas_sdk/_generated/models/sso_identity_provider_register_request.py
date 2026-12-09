from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.sso_identity_provider_register_request_login_placement import (
    SsoIdentityProviderRegisterRequestLoginPlacement,
)
from ..models.sso_identity_provider_register_request_login_visibility import (
    SsoIdentityProviderRegisterRequestLoginVisibility,
)
from ..models.sso_identity_provider_register_request_scope import (
    SsoIdentityProviderRegisterRequestScope,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="SsoIdentityProviderRegisterRequest")


@_attrs_define
class SsoIdentityProviderRegisterRequest:
    """Register an Azure AD identity provider. It is created disabled; enable it with PATCH after testing. Issuer and
    scopes are set by the server. The provider name is generated from displayName unless a platform administrator sends
    providerName. A tenant administrator gets 403 SSO_NOT_ENTITLED (checked before the body is validated) unless the
    tenant's active subscription includes SSO (metadata.ssoEnabled); platform administrators are not limited.

        Attributes:
            azure_tenant_id (str): Azure directory (tenant) GUID.
            client_id (str):
            client_secret (str): Azure client secret value. Never returned.
            secret_expires_utc_ts (float): Secret expiry in Unix seconds; must be in the future.
            display_name (str):
            provider_name (str | Unset): Optional, platform administrators only (403 otherwise). Permanent: it appears in
                the /sso/<provider> link and in SSO usernames. 409 PROVIDER_NAME_TAKEN when already used (ignoring case).
                Generated from displayName when omitted.
            login_visibility (SsoIdentityProviderRegisterRequestLoginVisibility | Unset): Deprecated: use loginPlacement
                (listed = home, hidden = none). Do not send both. Platform administrators only choose the page (NE-2080): a
                tenant administrator's provider goes on the home page, and sending anything other than home is 403 FORBIDDEN.
                Default home.
            login_placement (SsoIdentityProviderRegisterRequestLoginPlacement | Unset): Login page that shows this
                provider's button: home (/), form (/form), both (/ and /form) or none (email-domain lookup or the
                /sso/<provider> link). NE-2069. Platform administrators only choose the page (NE-2080): a tenant administrator's
                provider goes on the home page, and sending anything other than home is 403 FORBIDDEN. Default home.
            email_domains (list[str] | Unset): Email domains that route the login page to this provider (lower-case). Unique
                per deployment. Only platform administrators can set them. NE-2069.
            auto_provision (bool | Unset): Retired (NE-1991): SSO never creates users; add each user, with their roles,
                under Users. Only false is accepted; true returns 400.
            default_roles (list[str] | Unset): Retired (NE-1991): SSO never creates users; add each user, with their roles,
                under Users. Only an empty list is accepted; anything else returns 400.
            scope (SsoIdentityProviderRegisterRequestScope | Unset): platform requires a platform administrator.
    """

    azure_tenant_id: str
    client_id: str
    client_secret: str
    secret_expires_utc_ts: float
    display_name: str
    provider_name: str | Unset = UNSET
    login_visibility: SsoIdentityProviderRegisterRequestLoginVisibility | Unset = UNSET
    login_placement: SsoIdentityProviderRegisterRequestLoginPlacement | Unset = UNSET
    email_domains: list[str] | Unset = UNSET
    auto_provision: bool | Unset = UNSET
    default_roles: list[str] | Unset = UNSET
    scope: SsoIdentityProviderRegisterRequestScope | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        azure_tenant_id = self.azure_tenant_id

        client_id = self.client_id

        client_secret = self.client_secret

        secret_expires_utc_ts = self.secret_expires_utc_ts

        display_name = self.display_name

        provider_name = self.provider_name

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

        scope: str | Unset = UNSET
        if not isinstance(self.scope, Unset):
            scope = self.scope.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "azureTenantId": azure_tenant_id,
                "clientId": client_id,
                "clientSecret": client_secret,
                "secretExpiresUtcTs": secret_expires_utc_ts,
                "displayName": display_name,
            }
        )
        if provider_name is not UNSET:
            field_dict["providerName"] = provider_name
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
        if scope is not UNSET:
            field_dict["scope"] = scope

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        azure_tenant_id = d.pop("azureTenantId")

        client_id = d.pop("clientId")

        client_secret = d.pop("clientSecret")

        secret_expires_utc_ts = d.pop("secretExpiresUtcTs")

        display_name = d.pop("displayName")

        provider_name = d.pop("providerName", UNSET)

        _login_visibility = d.pop("loginVisibility", UNSET)
        login_visibility: SsoIdentityProviderRegisterRequestLoginVisibility | Unset
        if isinstance(_login_visibility, Unset):
            login_visibility = UNSET
        else:
            login_visibility = SsoIdentityProviderRegisterRequestLoginVisibility(
                _login_visibility
            )

        _login_placement = d.pop("loginPlacement", UNSET)
        login_placement: SsoIdentityProviderRegisterRequestLoginPlacement | Unset
        if isinstance(_login_placement, Unset):
            login_placement = UNSET
        else:
            login_placement = SsoIdentityProviderRegisterRequestLoginPlacement(
                _login_placement
            )

        email_domains = cast(list[str], d.pop("emailDomains", UNSET))

        auto_provision = d.pop("autoProvision", UNSET)

        default_roles = cast(list[str], d.pop("defaultRoles", UNSET))

        _scope = d.pop("scope", UNSET)
        scope: SsoIdentityProviderRegisterRequestScope | Unset
        if isinstance(_scope, Unset):
            scope = UNSET
        else:
            scope = SsoIdentityProviderRegisterRequestScope(_scope)

        sso_identity_provider_register_request = cls(
            azure_tenant_id=azure_tenant_id,
            client_id=client_id,
            client_secret=client_secret,
            secret_expires_utc_ts=secret_expires_utc_ts,
            display_name=display_name,
            provider_name=provider_name,
            login_visibility=login_visibility,
            login_placement=login_placement,
            email_domains=email_domains,
            auto_provision=auto_provision,
            default_roles=default_roles,
            scope=scope,
        )

        sso_identity_provider_register_request.additional_properties = d
        return sso_identity_provider_register_request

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
