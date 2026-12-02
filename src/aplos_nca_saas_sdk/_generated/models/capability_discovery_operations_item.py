from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="CapabilityDiscoveryOperationsItem")


@_attrs_define
class CapabilityDiscoveryOperationsItem:
    """
    Attributes:
        operation_id (str | Unset):  Example: role.create.
        verb (str | Unset):  Example: create.
        entity (str | Unset):  Example: role.
        required_permission (str | Unset):  Example: manage_roles.
        description (str | Unset):
        route (None | str | Unset):
        method (None | str | Unset):
        consumes_seat (bool | Unset):
    """

    operation_id: str | Unset = UNSET
    verb: str | Unset = UNSET
    entity: str | Unset = UNSET
    required_permission: str | Unset = UNSET
    description: str | Unset = UNSET
    route: None | str | Unset = UNSET
    method: None | str | Unset = UNSET
    consumes_seat: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        operation_id = self.operation_id

        verb = self.verb

        entity = self.entity

        required_permission = self.required_permission

        description = self.description

        route: None | str | Unset
        if isinstance(self.route, Unset):
            route = UNSET
        else:
            route = self.route

        method: None | str | Unset
        if isinstance(self.method, Unset):
            method = UNSET
        else:
            method = self.method

        consumes_seat = self.consumes_seat

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if operation_id is not UNSET:
            field_dict["operationId"] = operation_id
        if verb is not UNSET:
            field_dict["verb"] = verb
        if entity is not UNSET:
            field_dict["entity"] = entity
        if required_permission is not UNSET:
            field_dict["requiredPermission"] = required_permission
        if description is not UNSET:
            field_dict["description"] = description
        if route is not UNSET:
            field_dict["route"] = route
        if method is not UNSET:
            field_dict["method"] = method
        if consumes_seat is not UNSET:
            field_dict["consumesSeat"] = consumes_seat

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        operation_id = d.pop("operationId", UNSET)

        verb = d.pop("verb", UNSET)

        entity = d.pop("entity", UNSET)

        required_permission = d.pop("requiredPermission", UNSET)

        description = d.pop("description", UNSET)

        def _parse_route(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        route = _parse_route(d.pop("route", UNSET))

        def _parse_method(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        method = _parse_method(d.pop("method", UNSET))

        consumes_seat = d.pop("consumesSeat", UNSET)

        capability_discovery_operations_item = cls(
            operation_id=operation_id,
            verb=verb,
            entity=entity,
            required_permission=required_permission,
            description=description,
            route=route,
            method=method,
            consumes_seat=consumes_seat,
        )

        capability_discovery_operations_item.additional_properties = d
        return capability_discovery_operations_item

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
