from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sso_identity_provider import SsoIdentityProvider


T = TypeVar("T", bound="ListSsoIdentityProvidersGetResponse200Data")


@_attrs_define
class ListSsoIdentityProvidersGetResponse200Data:
    """
    Attributes:
        count (int): Number of items in this page.
        next_key (None | str | Unset): Opaque base64 pagination token; pass as `start_key` on the next request. Null
            when no more pages remain.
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
        identity_providers (list[SsoIdentityProvider] | Unset):
    """

    count: int
    next_key: None | str | Unset = UNSET
    sso_setup_allowed: bool | Unset = UNSET
    sso_subscription_included: bool | Unset = UNSET
    sso_domain_self_service: bool | Unset = UNSET
    sso_domains_editable: bool | Unset = UNSET
    identity_providers: list[SsoIdentityProvider] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        next_key: None | str | Unset
        if isinstance(self.next_key, Unset):
            next_key = UNSET
        else:
            next_key = self.next_key

        sso_setup_allowed = self.sso_setup_allowed

        sso_subscription_included = self.sso_subscription_included

        sso_domain_self_service = self.sso_domain_self_service

        sso_domains_editable = self.sso_domains_editable

        identity_providers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.identity_providers, Unset):
            identity_providers = []
            for identity_providers_item_data in self.identity_providers:
                identity_providers_item = identity_providers_item_data.to_dict()
                identity_providers.append(identity_providers_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "count": count,
            }
        )
        if next_key is not UNSET:
            field_dict["nextKey"] = next_key
        if sso_setup_allowed is not UNSET:
            field_dict["ssoSetupAllowed"] = sso_setup_allowed
        if sso_subscription_included is not UNSET:
            field_dict["ssoSubscriptionIncluded"] = sso_subscription_included
        if sso_domain_self_service is not UNSET:
            field_dict["ssoDomainSelfService"] = sso_domain_self_service
        if sso_domains_editable is not UNSET:
            field_dict["ssoDomainsEditable"] = sso_domains_editable
        if identity_providers is not UNSET:
            field_dict["identityProviders"] = identity_providers

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.sso_identity_provider import SsoIdentityProvider

        d = dict(src_dict)
        count = d.pop("count")

        def _parse_next_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_key = _parse_next_key(d.pop("nextKey", UNSET))

        sso_setup_allowed = d.pop("ssoSetupAllowed", UNSET)

        sso_subscription_included = d.pop("ssoSubscriptionIncluded", UNSET)

        sso_domain_self_service = d.pop("ssoDomainSelfService", UNSET)

        sso_domains_editable = d.pop("ssoDomainsEditable", UNSET)

        _identity_providers = d.pop("identityProviders", UNSET)
        identity_providers: list[SsoIdentityProvider] | Unset = UNSET
        if _identity_providers is not UNSET:
            identity_providers = []
            for identity_providers_item_data in _identity_providers:
                identity_providers_item = SsoIdentityProvider.from_dict(
                    identity_providers_item_data
                )

                identity_providers.append(identity_providers_item)

        list_sso_identity_providers_get_response_200_data = cls(
            count=count,
            next_key=next_key,
            sso_setup_allowed=sso_setup_allowed,
            sso_subscription_included=sso_subscription_included,
            sso_domain_self_service=sso_domain_self_service,
            sso_domains_editable=sso_domains_editable,
            identity_providers=identity_providers,
        )

        list_sso_identity_providers_get_response_200_data.additional_properties = d
        return list_sso_identity_providers_get_response_200_data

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
