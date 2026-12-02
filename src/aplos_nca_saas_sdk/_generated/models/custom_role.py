from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.custom_role_status import CustomRoleStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="CustomRole")


@_attrs_define
class CustomRole:
    """A per-tenant custom role (NE-1895). A custom role is defined in DynamoDB so new roles with limited or extended
    abilities can be added without a code deploy. Its capabilities are composed from the single registered
    capability/permission vocabulary; built-in role tokens are immutable and cannot be redefined as custom roles. Fields
    are returned in camelCase.

        Attributes:
            tenant_id (str): Owning tenant.
            role_token (str): The custom role token (e.g. tenant_reviewer). Must NOT be a built-in role token. Example:
                tenant_reviewer.
            capabilities (list[str]): Capability/permission string tokens this role grants, drawn from the single registered
                vocabulary. Unknown tokens are dropped on read.
            consumes_seat (bool): Whether holding this role consumes a billing seat. Stored explicitly (never inferred).
            display_name (None | str | Unset): Human-readable label for the UI.
            is_custom (bool | Unset): Marker — always true for a custom role. Example: True.
            status (CustomRoleStatus | Unset): An inactive role is excluded from the resolved overlay (lets a role be
                disabled without deletion). Example: active.
            created_utc (None | str | Unset): ISO-8601 creation timestamp.
            updated_utc (None | str | Unset): ISO-8601 last-update timestamp.
            created_by (None | str | Unset): Audit identity of the creator.
            updated_by (None | str | Unset): Audit identity of the last updater.
    """

    tenant_id: str
    role_token: str
    capabilities: list[str]
    consumes_seat: bool
    display_name: None | str | Unset = UNSET
    is_custom: bool | Unset = UNSET
    status: CustomRoleStatus | Unset = UNSET
    created_utc: None | str | Unset = UNSET
    updated_utc: None | str | Unset = UNSET
    created_by: None | str | Unset = UNSET
    updated_by: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tenant_id = self.tenant_id

        role_token = self.role_token

        capabilities = self.capabilities

        consumes_seat = self.consumes_seat

        display_name: None | str | Unset
        if isinstance(self.display_name, Unset):
            display_name = UNSET
        else:
            display_name = self.display_name

        is_custom = self.is_custom

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        created_utc: None | str | Unset
        if isinstance(self.created_utc, Unset):
            created_utc = UNSET
        else:
            created_utc = self.created_utc

        updated_utc: None | str | Unset
        if isinstance(self.updated_utc, Unset):
            updated_utc = UNSET
        else:
            updated_utc = self.updated_utc

        created_by: None | str | Unset
        if isinstance(self.created_by, Unset):
            created_by = UNSET
        else:
            created_by = self.created_by

        updated_by: None | str | Unset
        if isinstance(self.updated_by, Unset):
            updated_by = UNSET
        else:
            updated_by = self.updated_by

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "tenantId": tenant_id,
                "roleToken": role_token,
                "capabilities": capabilities,
                "consumesSeat": consumes_seat,
            }
        )
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if is_custom is not UNSET:
            field_dict["isCustom"] = is_custom
        if status is not UNSET:
            field_dict["status"] = status
        if created_utc is not UNSET:
            field_dict["createdUtc"] = created_utc
        if updated_utc is not UNSET:
            field_dict["updatedUtc"] = updated_utc
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if updated_by is not UNSET:
            field_dict["updatedBy"] = updated_by

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        tenant_id = d.pop("tenantId")

        role_token = d.pop("roleToken")

        capabilities = cast(list[str], d.pop("capabilities"))

        consumes_seat = d.pop("consumesSeat")

        def _parse_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display_name = _parse_display_name(d.pop("displayName", UNSET))

        is_custom = d.pop("isCustom", UNSET)

        _status = d.pop("status", UNSET)
        status: CustomRoleStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = CustomRoleStatus(_status)

        def _parse_created_utc(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_utc = _parse_created_utc(d.pop("createdUtc", UNSET))

        def _parse_updated_utc(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        updated_utc = _parse_updated_utc(d.pop("updatedUtc", UNSET))

        def _parse_created_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_by = _parse_created_by(d.pop("createdBy", UNSET))

        def _parse_updated_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        updated_by = _parse_updated_by(d.pop("updatedBy", UNSET))

        custom_role = cls(
            tenant_id=tenant_id,
            role_token=role_token,
            capabilities=capabilities,
            consumes_seat=consumes_seat,
            display_name=display_name,
            is_custom=is_custom,
            status=status,
            created_utc=created_utc,
            updated_utc=updated_utc,
            created_by=created_by,
            updated_by=updated_by,
        )

        custom_role.additional_properties = d
        return custom_role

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
