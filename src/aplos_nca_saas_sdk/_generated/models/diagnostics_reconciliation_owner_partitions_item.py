from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="DiagnosticsReconciliationOwnerPartitionsItem")


@_attrs_define
class DiagnosticsReconciliationOwnerPartitionsItem:
    """
    Attributes:
        file_count (int):
        tenant_eq_owner (bool):
        tenant_id (None | str | Unset):
        owner_id (None | str | Unset):
        count_error (None | str | Unset): Loud warning set when the per-partition count failed; also appended to
            `errors`.
    """

    file_count: int
    tenant_eq_owner: bool
    tenant_id: None | str | Unset = UNSET
    owner_id: None | str | Unset = UNSET
    count_error: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        file_count = self.file_count

        tenant_eq_owner = self.tenant_eq_owner

        tenant_id: None | str | Unset
        if isinstance(self.tenant_id, Unset):
            tenant_id = UNSET
        else:
            tenant_id = self.tenant_id

        owner_id: None | str | Unset
        if isinstance(self.owner_id, Unset):
            owner_id = UNSET
        else:
            owner_id = self.owner_id

        count_error: None | str | Unset
        if isinstance(self.count_error, Unset):
            count_error = UNSET
        else:
            count_error = self.count_error

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "fileCount": file_count,
                "tenantEqOwner": tenant_eq_owner,
            }
        )
        if tenant_id is not UNSET:
            field_dict["tenantId"] = tenant_id
        if owner_id is not UNSET:
            field_dict["ownerId"] = owner_id
        if count_error is not UNSET:
            field_dict["countError"] = count_error

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        file_count = d.pop("fileCount")

        tenant_eq_owner = d.pop("tenantEqOwner")

        def _parse_tenant_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tenant_id = _parse_tenant_id(d.pop("tenantId", UNSET))

        def _parse_owner_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner_id = _parse_owner_id(d.pop("ownerId", UNSET))

        def _parse_count_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        count_error = _parse_count_error(d.pop("countError", UNSET))

        diagnostics_reconciliation_owner_partitions_item = cls(
            file_count=file_count,
            tenant_eq_owner=tenant_eq_owner,
            tenant_id=tenant_id,
            owner_id=owner_id,
            count_error=count_error,
        )

        diagnostics_reconciliation_owner_partitions_item.additional_properties = d
        return diagnostics_reconciliation_owner_partitions_item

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
