from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sso_unregistered_identity_provider import (
        SsoUnregisteredIdentityProvider,
    )


T = TypeVar("T", bound="ListUnregisteredSsoIdentityProvidersGetResponse200Data")


@_attrs_define
class ListUnregisteredSsoIdentityProvidersGetResponse200Data:
    """
    Attributes:
        count (int): Number of items in this page.
        next_key (None | str | Unset): Opaque base64 pagination token; pass as `start_key` on the next request. Null
            when no more pages remain.
        identity_providers (list[SsoUnregisteredIdentityProvider] | Unset):
    """

    count: int
    next_key: None | str | Unset = UNSET
    identity_providers: list[SsoUnregisteredIdentityProvider] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        next_key: None | str | Unset
        if isinstance(self.next_key, Unset):
            next_key = UNSET
        else:
            next_key = self.next_key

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
        if identity_providers is not UNSET:
            field_dict["identityProviders"] = identity_providers

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.sso_unregistered_identity_provider import (
            SsoUnregisteredIdentityProvider,
        )

        d = dict(src_dict)
        count = d.pop("count")

        def _parse_next_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_key = _parse_next_key(d.pop("nextKey", UNSET))

        _identity_providers = d.pop("identityProviders", UNSET)
        identity_providers: list[SsoUnregisteredIdentityProvider] | Unset = UNSET
        if _identity_providers is not UNSET:
            identity_providers = []
            for identity_providers_item_data in _identity_providers:
                identity_providers_item = SsoUnregisteredIdentityProvider.from_dict(
                    identity_providers_item_data
                )

                identity_providers.append(identity_providers_item)

        list_unregistered_sso_identity_providers_get_response_200_data = cls(
            count=count,
            next_key=next_key,
            identity_providers=identity_providers,
        )

        list_unregistered_sso_identity_providers_get_response_200_data.additional_properties = d
        return list_unregistered_sso_identity_providers_get_response_200_data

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
