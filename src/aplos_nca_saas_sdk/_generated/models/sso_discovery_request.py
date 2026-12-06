from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.sso_discovery_request_page import SsoDiscoveryRequestPage
from ..types import UNSET, Unset

T = TypeVar("T", bound="SsoDiscoveryRequest")


@_attrs_define
class SsoDiscoveryRequest:
    """Email typed on the login page (NE-2069). Used only to read its domain; never stored or logged.

    Attributes:
        email (str):
        page (SsoDiscoveryRequestPage | Unset): The login page asking (home = /, form = /form). Only a provider usable
            from that page is returned: one pinned to it (or to both pages), or one set to none. Omitted by older UIs, in
            which case any placement matches. Any other value is 400.
    """

    email: str
    page: SsoDiscoveryRequestPage | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        email = self.email

        page: str | Unset = UNSET
        if not isinstance(self.page, Unset):
            page = self.page.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "email": email,
            }
        )
        if page is not UNSET:
            field_dict["page"] = page

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        email = d.pop("email")

        _page = d.pop("page", UNSET)
        page: SsoDiscoveryRequestPage | Unset
        if isinstance(_page, Unset):
            page = UNSET
        else:
            page = SsoDiscoveryRequestPage(_page)

        sso_discovery_request = cls(
            email=email,
            page=page,
        )

        sso_discovery_request.additional_properties = d
        return sso_discovery_request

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
