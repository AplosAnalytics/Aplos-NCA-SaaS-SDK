from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="SsoUnregisteredIdentityProvider")


@_attrs_define
class SsoUnregisteredIdentityProvider:
    """An identity provider on the user pool that has no registry record yet, typically one the deployment created. Shows
    what adoption would record. The secret value is never returned.

        Attributes:
            provider_name (str):
            on_app_client (bool): Whether the provider is on the login app client (offered at sign-in).
            adoptable (bool):
            provider_type (None | str | Unset):
            client_id (None | str | Unset):
            issuer (None | str | Unset):
            azure_tenant_id (None | str | Unset): Azure AD directory id, when the issuer is an Azure AD v2.0 issuer.
            defined_by_deployment (bool | Unset): Whether the deployment's configuration defines this provider.
            default_secret_path (None | str | Unset): Secrets Manager name adoption records unless another path is given.
            default_secret_exists (bool | None | Unset):
            note (None | str | Unset):
            error (None | str | Unset): Why the provider could not be described.
    """

    provider_name: str
    on_app_client: bool
    adoptable: bool
    provider_type: None | str | Unset = UNSET
    client_id: None | str | Unset = UNSET
    issuer: None | str | Unset = UNSET
    azure_tenant_id: None | str | Unset = UNSET
    defined_by_deployment: bool | Unset = UNSET
    default_secret_path: None | str | Unset = UNSET
    default_secret_exists: bool | None | Unset = UNSET
    note: None | str | Unset = UNSET
    error: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        provider_name = self.provider_name

        on_app_client = self.on_app_client

        adoptable = self.adoptable

        provider_type: None | str | Unset
        if isinstance(self.provider_type, Unset):
            provider_type = UNSET
        else:
            provider_type = self.provider_type

        client_id: None | str | Unset
        if isinstance(self.client_id, Unset):
            client_id = UNSET
        else:
            client_id = self.client_id

        issuer: None | str | Unset
        if isinstance(self.issuer, Unset):
            issuer = UNSET
        else:
            issuer = self.issuer

        azure_tenant_id: None | str | Unset
        if isinstance(self.azure_tenant_id, Unset):
            azure_tenant_id = UNSET
        else:
            azure_tenant_id = self.azure_tenant_id

        defined_by_deployment = self.defined_by_deployment

        default_secret_path: None | str | Unset
        if isinstance(self.default_secret_path, Unset):
            default_secret_path = UNSET
        else:
            default_secret_path = self.default_secret_path

        default_secret_exists: bool | None | Unset
        if isinstance(self.default_secret_exists, Unset):
            default_secret_exists = UNSET
        else:
            default_secret_exists = self.default_secret_exists

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        error: None | str | Unset
        if isinstance(self.error, Unset):
            error = UNSET
        else:
            error = self.error

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "providerName": provider_name,
                "onAppClient": on_app_client,
                "adoptable": adoptable,
            }
        )
        if provider_type is not UNSET:
            field_dict["providerType"] = provider_type
        if client_id is not UNSET:
            field_dict["clientId"] = client_id
        if issuer is not UNSET:
            field_dict["issuer"] = issuer
        if azure_tenant_id is not UNSET:
            field_dict["azureTenantId"] = azure_tenant_id
        if defined_by_deployment is not UNSET:
            field_dict["definedByDeployment"] = defined_by_deployment
        if default_secret_path is not UNSET:
            field_dict["defaultSecretPath"] = default_secret_path
        if default_secret_exists is not UNSET:
            field_dict["defaultSecretExists"] = default_secret_exists
        if note is not UNSET:
            field_dict["note"] = note
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        provider_name = d.pop("providerName")

        on_app_client = d.pop("onAppClient")

        adoptable = d.pop("adoptable")

        def _parse_provider_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        provider_type = _parse_provider_type(d.pop("providerType", UNSET))

        def _parse_client_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        client_id = _parse_client_id(d.pop("clientId", UNSET))

        def _parse_issuer(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        issuer = _parse_issuer(d.pop("issuer", UNSET))

        def _parse_azure_tenant_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        azure_tenant_id = _parse_azure_tenant_id(d.pop("azureTenantId", UNSET))

        defined_by_deployment = d.pop("definedByDeployment", UNSET)

        def _parse_default_secret_path(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_secret_path = _parse_default_secret_path(
            d.pop("defaultSecretPath", UNSET)
        )

        def _parse_default_secret_exists(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        default_secret_exists = _parse_default_secret_exists(
            d.pop("defaultSecretExists", UNSET)
        )

        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))

        def _parse_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error = _parse_error(d.pop("error", UNSET))

        sso_unregistered_identity_provider = cls(
            provider_name=provider_name,
            on_app_client=on_app_client,
            adoptable=adoptable,
            provider_type=provider_type,
            client_id=client_id,
            issuer=issuer,
            azure_tenant_id=azure_tenant_id,
            defined_by_deployment=defined_by_deployment,
            default_secret_path=default_secret_path,
            default_secret_exists=default_secret_exists,
            note=note,
            error=error,
        )

        sso_unregistered_identity_provider.additional_properties = d
        return sso_unregistered_identity_provider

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
