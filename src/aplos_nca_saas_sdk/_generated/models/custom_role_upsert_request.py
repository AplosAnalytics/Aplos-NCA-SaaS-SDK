from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.custom_role_upsert_request_status import CustomRoleUpsertRequestStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="CustomRoleUpsertRequest")


@_attrs_define
class CustomRoleUpsertRequest:
    """Request body to create or update a per-tenant custom role. On create (POST to the collection, no {role-token} in the
    path) roleToken is required and must not name a built-in role token. On update (POST to the item with {role-token}
    in the path) only provided fields change (fetch-then-merge). Every capability must be a legal token in the
    registered vocabulary; unknown tokens are rejected. A free seat (consumesSeat=false) is platform-admin-only.

        Attributes:
            role_token (str | Unset): The custom role token to create. Must NOT be a built-in role token. Ignored on update
                (taken from the path). Example: tenant_reviewer.
            display_name (str | Unset): Human-readable label for the UI.
            capabilities (list[str] | Unset): Capability/permission string tokens this role grants, drawn from the single
                registered vocabulary.
            consumes_seat (bool | Unset): Whether holding this role consumes a billing seat. Stored explicitly. A free seat
                (false) is platform-admin-only.
            status (CustomRoleUpsertRequestStatus | Unset): Set inactive to disable the role without deleting it.
    """

    role_token: str | Unset = UNSET
    display_name: str | Unset = UNSET
    capabilities: list[str] | Unset = UNSET
    consumes_seat: bool | Unset = UNSET
    status: CustomRoleUpsertRequestStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        role_token = self.role_token

        display_name = self.display_name

        capabilities: list[str] | Unset = UNSET
        if not isinstance(self.capabilities, Unset):
            capabilities = self.capabilities

        consumes_seat = self.consumes_seat

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if role_token is not UNSET:
            field_dict["roleToken"] = role_token
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if capabilities is not UNSET:
            field_dict["capabilities"] = capabilities
        if consumes_seat is not UNSET:
            field_dict["consumesSeat"] = consumes_seat
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        role_token = d.pop("roleToken", UNSET)

        display_name = d.pop("displayName", UNSET)

        capabilities = cast(list[str], d.pop("capabilities", UNSET))

        consumes_seat = d.pop("consumesSeat", UNSET)

        _status = d.pop("status", UNSET)
        status: CustomRoleUpsertRequestStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = CustomRoleUpsertRequestStatus(_status)

        custom_role_upsert_request = cls(
            role_token=role_token,
            display_name=display_name,
            capabilities=capabilities,
            consumes_seat=consumes_seat,
            status=status,
        )

        custom_role_upsert_request.additional_properties = d
        return custom_role_upsert_request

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
