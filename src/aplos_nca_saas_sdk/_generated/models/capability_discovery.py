from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.capability_discovery_operations_item import (
        CapabilityDiscoveryOperationsItem,
    )
    from ..models.capability_discovery_roles import CapabilityDiscoveryRoles


T = TypeVar("T", bound="CapabilityDiscovery")


@_attrs_define
class CapabilityDiscovery:
    """Capability-discovery response (NE-1895). Returns the effective role to capability map for the tenant (built-in
    tokens plus active custom tokens) and enumerates the registered CRUDL operations (operation, required capability,
    description) so a UI can replace a static capability mirror and render a discovered operations list. Fields are
    returned in camelCase.

        Attributes:
            roles (CapabilityDiscoveryRoles): Effective role token to capability-descriptor map. Keys are role tokens
                (built-in and active custom).
            operations (list[CapabilityDiscoveryOperationsItem]): The registered CRUDL/named operations discovered from the
                registry.
            count (int): Number of role tokens in the effective role map.
    """

    roles: CapabilityDiscoveryRoles
    operations: list[CapabilityDiscoveryOperationsItem]
    count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        roles = self.roles.to_dict()

        operations = []
        for operations_item_data in self.operations:
            operations_item = operations_item_data.to_dict()
            operations.append(operations_item)

        count = self.count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "roles": roles,
                "operations": operations,
                "count": count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.capability_discovery_operations_item import (
            CapabilityDiscoveryOperationsItem,
        )
        from ..models.capability_discovery_roles import CapabilityDiscoveryRoles

        d = dict(src_dict)
        roles = CapabilityDiscoveryRoles.from_dict(d.pop("roles"))

        operations = []
        _operations = d.pop("operations")
        for operations_item_data in _operations:
            operations_item = CapabilityDiscoveryOperationsItem.from_dict(
                operations_item_data
            )

            operations.append(operations_item)

        count = d.pop("count")

        capability_discovery = cls(
            roles=roles,
            operations=operations,
            count=count,
        )

        capability_discovery.additional_properties = d
        return capability_discovery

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
