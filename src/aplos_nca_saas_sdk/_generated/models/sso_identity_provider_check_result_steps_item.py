from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.sso_identity_provider_check_result_steps_item_name import (
    SsoIdentityProviderCheckResultStepsItemName,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="SsoIdentityProviderCheckResultStepsItem")


@_attrs_define
class SsoIdentityProviderCheckResultStepsItem:
    """
    Attributes:
        name (SsoIdentityProviderCheckResultStepsItemName | Unset):
        passed (bool | Unset):
        code (str | Unset): OK, DIRECTORY_NOT_FOUND, ISSUER_MISMATCH, APPLICATION_NOT_FOUND, INVALID_CLIENT_SECRET,
            CLIENT_SECRET_EXPIRED, CLOCK_SKEW, CREDENTIALS_REJECTED or AZURE_UNREACHABLE
        message (str | Unset):
    """

    name: SsoIdentityProviderCheckResultStepsItemName | Unset = UNSET
    passed: bool | Unset = UNSET
    code: str | Unset = UNSET
    message: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name: str | Unset = UNSET
        if not isinstance(self.name, Unset):
            name = self.name.value

        passed = self.passed

        code = self.code

        message = self.message

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if passed is not UNSET:
            field_dict["passed"] = passed
        if code is not UNSET:
            field_dict["code"] = code
        if message is not UNSET:
            field_dict["message"] = message

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _name = d.pop("name", UNSET)
        name: SsoIdentityProviderCheckResultStepsItemName | Unset
        if isinstance(_name, Unset):
            name = UNSET
        else:
            name = SsoIdentityProviderCheckResultStepsItemName(_name)

        passed = d.pop("passed", UNSET)

        code = d.pop("code", UNSET)

        message = d.pop("message", UNSET)

        sso_identity_provider_check_result_steps_item = cls(
            name=name,
            passed=passed,
            code=code,
            message=message,
        )

        sso_identity_provider_check_result_steps_item.additional_properties = d
        return sso_identity_provider_check_result_steps_item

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
