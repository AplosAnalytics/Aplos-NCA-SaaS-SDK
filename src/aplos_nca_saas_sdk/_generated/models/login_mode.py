from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.login_mode_login_mode import LoginModeLoginMode
from ..models.login_mode_source import LoginModeSource
from ..types import UNSET, Unset

T = TypeVar("T", bound="LoginMode")


@_attrs_define
class LoginMode:
    """Deployment login mode (NE-1821). Returned by GET and PUT /v3/platform/login-mode. The mode decides which sign-in
    methods the deployment offers and overrides each user's own allowed sign-in methods. Fields are returned in
    camelCase.

        Attributes:
            login_mode (LoginModeLoginMode): password: email/password only, SSO not offered. sso: SSO only, new password
                sign-ins refused (platform administrators exempt). both: both offered.
            source (LoginModeSource): parameter when an administrator has set the mode; legacy when the deployment's
                original environment settings still apply.
            parameter_configured (bool): True when the deployment has a Parameter Store location for the mode.
            sso_configured (bool): True when users can sign in with SSO from the home page (/): the Cognito domain and
                redirect are set and the home page offers an enabled provider (button) or the email box. Counts SSO_PROVIDERS
                and the identity provider registry (NE-2077). Required before sso mode can be set (400 SSO_NOT_CONFIGURED
                otherwise).
            error (None | str | Unset): Set when a stored value could not be used and the legacy setting was applied
                instead, or registry_unavailable when the identity provider registry could not be read (ssoConfigured then
                counts only SSO_PROVIDERS).
            previous_login_mode (str | Unset): PUT only: the mode in effect before this change.
            note (str | Unset): PUT only: a change takes effect within about 60 seconds.
    """

    login_mode: LoginModeLoginMode
    source: LoginModeSource
    parameter_configured: bool
    sso_configured: bool
    error: None | str | Unset = UNSET
    previous_login_mode: str | Unset = UNSET
    note: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        login_mode = self.login_mode.value

        source = self.source.value

        parameter_configured = self.parameter_configured

        sso_configured = self.sso_configured

        error: None | str | Unset
        if isinstance(self.error, Unset):
            error = UNSET
        else:
            error = self.error

        previous_login_mode = self.previous_login_mode

        note = self.note

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "loginMode": login_mode,
                "source": source,
                "parameterConfigured": parameter_configured,
                "ssoConfigured": sso_configured,
            }
        )
        if error is not UNSET:
            field_dict["error"] = error
        if previous_login_mode is not UNSET:
            field_dict["previousLoginMode"] = previous_login_mode
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        login_mode = LoginModeLoginMode(d.pop("loginMode"))

        source = LoginModeSource(d.pop("source"))

        parameter_configured = d.pop("parameterConfigured")

        sso_configured = d.pop("ssoConfigured")

        def _parse_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error = _parse_error(d.pop("error", UNSET))

        previous_login_mode = d.pop("previousLoginMode", UNSET)

        note = d.pop("note", UNSET)

        login_mode = cls(
            login_mode=login_mode,
            source=source,
            parameter_configured=parameter_configured,
            sso_configured=sso_configured,
            error=error,
            previous_login_mode=previous_login_mode,
            note=note,
        )

        login_mode.additional_properties = d
        return login_mode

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
