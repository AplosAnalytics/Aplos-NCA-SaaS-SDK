from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.login_mode_update_request_login_mode import (
    LoginModeUpdateRequestLoginMode,
)

T = TypeVar("T", bound="LoginModeUpdateRequest")


@_attrs_define
class LoginModeUpdateRequest:
    """Request body to change the deployment login mode (platform administrators only).

    Attributes:
        login_mode (LoginModeUpdateRequestLoginMode): The new mode. sso is refused with 400 SSO_NOT_CONFIGURED when no
            SSO provider is configured.
    """

    login_mode: LoginModeUpdateRequestLoginMode
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        login_mode = self.login_mode.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "loginMode": login_mode,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        login_mode = LoginModeUpdateRequestLoginMode(d.pop("loginMode"))

        login_mode_update_request = cls(
            login_mode=login_mode,
        )

        login_mode_update_request.additional_properties = d
        return login_mode_update_request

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
