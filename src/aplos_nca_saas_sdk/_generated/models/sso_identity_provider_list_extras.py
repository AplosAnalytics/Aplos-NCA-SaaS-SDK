from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="SsoIdentityProviderListExtras")


@_attrs_define
class SsoIdentityProviderListExtras:
    """Fields returned with the tenant's identity provider list (NE-2076).

    Attributes:
        sso_setup_allowed (bool | Unset): Whether the caller may add an identity provider for this tenant. Always true
            for platform administrators. For tenant administrators it is true only when the tenant's active subscription
            includes SSO (metadata.ssoEnabled). Existing providers keep working either way. Absent from servers older than
            NE-2076.
        sso_subscription_included (bool | Unset): Whether the tenant's active subscription includes SSO
            (metadata.ssoEnabled), whatever the caller's role. Lets a platform administrator see that a tenant lacks the
            option. Absent from servers older than NE-2076.
        sso_domain_self_service (bool | Unset): Whether the tenant's active subscription has SSO domain self-service
            (metadata.ssoDomainSelfService), whatever the caller's role. NE-2087. Absent from older servers.
        sso_domains_editable (bool | Unset): Whether this caller may set email domains: always for platform
            administrators; for tenant administrators and user managers only with domain self-service. NE-2087. Absent from
            older servers.
    """

    sso_setup_allowed: bool | Unset = UNSET
    sso_subscription_included: bool | Unset = UNSET
    sso_domain_self_service: bool | Unset = UNSET
    sso_domains_editable: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sso_setup_allowed = self.sso_setup_allowed

        sso_subscription_included = self.sso_subscription_included

        sso_domain_self_service = self.sso_domain_self_service

        sso_domains_editable = self.sso_domains_editable

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if sso_setup_allowed is not UNSET:
            field_dict["ssoSetupAllowed"] = sso_setup_allowed
        if sso_subscription_included is not UNSET:
            field_dict["ssoSubscriptionIncluded"] = sso_subscription_included
        if sso_domain_self_service is not UNSET:
            field_dict["ssoDomainSelfService"] = sso_domain_self_service
        if sso_domains_editable is not UNSET:
            field_dict["ssoDomainsEditable"] = sso_domains_editable

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        sso_setup_allowed = d.pop("ssoSetupAllowed", UNSET)

        sso_subscription_included = d.pop("ssoSubscriptionIncluded", UNSET)

        sso_domain_self_service = d.pop("ssoDomainSelfService", UNSET)

        sso_domains_editable = d.pop("ssoDomainsEditable", UNSET)

        sso_identity_provider_list_extras = cls(
            sso_setup_allowed=sso_setup_allowed,
            sso_subscription_included=sso_subscription_included,
            sso_domain_self_service=sso_domain_self_service,
            sso_domains_editable=sso_domains_editable,
        )

        sso_identity_provider_list_extras.additional_properties = d
        return sso_identity_provider_list_extras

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
