from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="CapabilityDiscoveryRolesAdditionalProperty")


@_attrs_define
class CapabilityDiscoveryRolesAdditionalProperty:
    """
    Attributes:
        capabilities (list[str] | Unset): The capability tokens this role grants.
        consumes_seat (bool | Unset): Whether holding this role consumes a billing seat.
        is_custom (bool | Unset): False for built-in roles, true for per-tenant custom roles.
        display_name (None | str | Unset): Human-readable label (custom roles only).
    """

    capabilities: list[str] | Unset = UNSET
    consumes_seat: bool | Unset = UNSET
    is_custom: bool | Unset = UNSET
    display_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        capabilities: list[str] | Unset = UNSET
        if not isinstance(self.capabilities, Unset):
            capabilities = self.capabilities

        consumes_seat = self.consumes_seat

        is_custom = self.is_custom

        display_name: None | str | Unset
        if isinstance(self.display_name, Unset):
            display_name = UNSET
        else:
            display_name = self.display_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if capabilities is not UNSET:
            field_dict["capabilities"] = capabilities
        if consumes_seat is not UNSET:
            field_dict["consumesSeat"] = consumes_seat
        if is_custom is not UNSET:
            field_dict["isCustom"] = is_custom
        if display_name is not UNSET:
            field_dict["displayName"] = display_name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        capabilities = cast(list[str], d.pop("capabilities", UNSET))

        consumes_seat = d.pop("consumesSeat", UNSET)

        is_custom = d.pop("isCustom", UNSET)

        def _parse_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display_name = _parse_display_name(d.pop("displayName", UNSET))

        capability_discovery_roles_additional_property = cls(
            capabilities=capabilities,
            consumes_seat=consumes_seat,
            is_custom=is_custom,
            display_name=display_name,
        )

        capability_discovery_roles_additional_property.additional_properties = d
        return capability_discovery_roles_additional_property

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
