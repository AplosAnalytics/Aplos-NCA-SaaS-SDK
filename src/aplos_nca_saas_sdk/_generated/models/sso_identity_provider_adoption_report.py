from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sso_identity_provider_adoption_report_changes import (
        SsoIdentityProviderAdoptionReportChanges,
    )


T = TypeVar("T", bound="SsoIdentityProviderAdoptionReport")


@_attrs_define
class SsoIdentityProviderAdoptionReport:
    """What adoption wrote, or would write in a dry run. Only empty record fields are filled.

    Attributes:
        provider_name (str):
        dry_run (bool):
        record_existed (bool):
        applied (bool):
        changes (SsoIdentityProviderAdoptionReportChanges): Record fields that are (or would be) filled, with their
            values.
        warnings (list[str]):
        secret_path (str | Unset): The existing secret the record points at (the value is never returned).
    """

    provider_name: str
    dry_run: bool
    record_existed: bool
    applied: bool
    changes: SsoIdentityProviderAdoptionReportChanges
    warnings: list[str]
    secret_path: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        provider_name = self.provider_name

        dry_run = self.dry_run

        record_existed = self.record_existed

        applied = self.applied

        changes = self.changes.to_dict()

        warnings = self.warnings

        secret_path = self.secret_path

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "providerName": provider_name,
                "dryRun": dry_run,
                "recordExisted": record_existed,
                "applied": applied,
                "changes": changes,
                "warnings": warnings,
            }
        )
        if secret_path is not UNSET:
            field_dict["secretPath"] = secret_path

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.sso_identity_provider_adoption_report_changes import (
            SsoIdentityProviderAdoptionReportChanges,
        )

        d = dict(src_dict)
        provider_name = d.pop("providerName")

        dry_run = d.pop("dryRun")

        record_existed = d.pop("recordExisted")

        applied = d.pop("applied")

        changes = SsoIdentityProviderAdoptionReportChanges.from_dict(d.pop("changes"))

        warnings = cast(list[str], d.pop("warnings"))

        secret_path = d.pop("secretPath", UNSET)

        sso_identity_provider_adoption_report = cls(
            provider_name=provider_name,
            dry_run=dry_run,
            record_existed=record_existed,
            applied=applied,
            changes=changes,
            warnings=warnings,
            secret_path=secret_path,
        )

        sso_identity_provider_adoption_report.additional_properties = d
        return sso_identity_provider_adoption_report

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
