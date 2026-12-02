from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="CanManageUser")


@_attrs_define
class CanManageUser:
    """Can-manage response (NE-1895). Returned by GET /v3/tenants/{tenant-id}/users/{user-id}/can-manage. Reports whether
    the authenticated caller is permitted to manage (edit) the target user, applying the target-floor policy: a caller
    cannot manage a user holding a role at or above the caller's protected-role floor (e.g. a tenant-user-manager cannot
    edit a platform admin). The UI uses this to decide whether the user-edit screen is editable or read-only. Fields are
    returned in camelCase.

        Attributes:
            can_manage (bool): True when the caller may manage (edit) the target user; false when the target outranks the
                caller and the screen must be read-only.
            user_id (str): The id of the target user the can-manage decision was evaluated against.
    """

    can_manage: bool
    user_id: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        can_manage = self.can_manage

        user_id = self.user_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "canManage": can_manage,
                "userId": user_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        can_manage = d.pop("canManage")

        user_id = d.pop("userId")

        can_manage_user = cls(
            can_manage=can_manage,
            user_id=user_id,
        )

        can_manage_user.additional_properties = d
        return can_manage_user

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
