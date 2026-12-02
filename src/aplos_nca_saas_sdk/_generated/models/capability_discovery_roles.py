from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.capability_discovery_roles_additional_property import (
        CapabilityDiscoveryRolesAdditionalProperty,
    )


T = TypeVar("T", bound="CapabilityDiscoveryRoles")


@_attrs_define
class CapabilityDiscoveryRoles:
    """Effective role token to capability-descriptor map. Keys are role tokens (built-in and active custom)."""

    additional_properties: dict[str, CapabilityDiscoveryRolesAdditionalProperty] = (
        _attrs_field(init=False, factory=dict)
    )

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.capability_discovery_roles_additional_property import (
            CapabilityDiscoveryRolesAdditionalProperty,
        )

        d = dict(src_dict)
        capability_discovery_roles = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = CapabilityDiscoveryRolesAdditionalProperty.from_dict(
                prop_dict
            )

            additional_properties[prop_name] = additional_property

        capability_discovery_roles.additional_properties = additional_properties
        return capability_discovery_roles

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> CapabilityDiscoveryRolesAdditionalProperty:
        return self.additional_properties[key]

    def __setitem__(
        self, key: str, value: CapabilityDiscoveryRolesAdditionalProperty
    ) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
