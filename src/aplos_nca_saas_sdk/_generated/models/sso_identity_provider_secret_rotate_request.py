from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="SsoIdentityProviderSecretRotateRequest")


@_attrs_define
class SsoIdentityProviderSecretRotateRequest:
    """Store a new client secret and apply it to Cognito. Refused with 409 IAC_MANAGED for deployment-managed providers.

    Attributes:
        client_secret (str):
        secret_expires_utc_ts (float): Unix seconds; must be in the future.
    """

    client_secret: str
    secret_expires_utc_ts: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        client_secret = self.client_secret

        secret_expires_utc_ts = self.secret_expires_utc_ts

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "clientSecret": client_secret,
                "secretExpiresUtcTs": secret_expires_utc_ts,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        client_secret = d.pop("clientSecret")

        secret_expires_utc_ts = d.pop("secretExpiresUtcTs")

        sso_identity_provider_secret_rotate_request = cls(
            client_secret=client_secret,
            secret_expires_utc_ts=secret_expires_utc_ts,
        )

        sso_identity_provider_secret_rotate_request.additional_properties = d
        return sso_identity_provider_secret_rotate_request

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
