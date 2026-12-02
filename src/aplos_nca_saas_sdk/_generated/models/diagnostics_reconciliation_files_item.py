from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="DiagnosticsReconciliationFilesItem")


@_attrs_define
class DiagnosticsReconciliationFilesItem:
    """
    Attributes:
        file_id (str):
        key_prefix (str): S3 key directory prefix (everything before the final path segment).
        tenant_eq_owner (bool): True when tenantId == ownerId (legacy identity pattern; not by itself a defect).
        tenant_id (None | str | Unset):
        owner_id (None | str | Unset):
        created_by_id (None | str | Unset):
        updated_by_id (None | str | Unset):
        key (None | str | Unset): Full S3 key.
        category (None | str | Unset):
        status (None | str | Unset):
        state (None | str | Unset):
        resolve_error (None | str | Unset): Loud warning set when this file could not be resolved; also appended to
            `errors`.
    """

    file_id: str
    key_prefix: str
    tenant_eq_owner: bool
    tenant_id: None | str | Unset = UNSET
    owner_id: None | str | Unset = UNSET
    created_by_id: None | str | Unset = UNSET
    updated_by_id: None | str | Unset = UNSET
    key: None | str | Unset = UNSET
    category: None | str | Unset = UNSET
    status: None | str | Unset = UNSET
    state: None | str | Unset = UNSET
    resolve_error: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        file_id = self.file_id

        key_prefix = self.key_prefix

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

        created_by_id: None | str | Unset
        if isinstance(self.created_by_id, Unset):
            created_by_id = UNSET
        else:
            created_by_id = self.created_by_id

        updated_by_id: None | str | Unset
        if isinstance(self.updated_by_id, Unset):
            updated_by_id = UNSET
        else:
            updated_by_id = self.updated_by_id

        key: None | str | Unset
        if isinstance(self.key, Unset):
            key = UNSET
        else:
            key = self.key

        category: None | str | Unset
        if isinstance(self.category, Unset):
            category = UNSET
        else:
            category = self.category

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        state: None | str | Unset
        if isinstance(self.state, Unset):
            state = UNSET
        else:
            state = self.state

        resolve_error: None | str | Unset
        if isinstance(self.resolve_error, Unset):
            resolve_error = UNSET
        else:
            resolve_error = self.resolve_error

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "fileId": file_id,
                "keyPrefix": key_prefix,
                "tenantEqOwner": tenant_eq_owner,
            }
        )
        if tenant_id is not UNSET:
            field_dict["tenantId"] = tenant_id
        if owner_id is not UNSET:
            field_dict["ownerId"] = owner_id
        if created_by_id is not UNSET:
            field_dict["createdById"] = created_by_id
        if updated_by_id is not UNSET:
            field_dict["updatedById"] = updated_by_id
        if key is not UNSET:
            field_dict["key"] = key
        if category is not UNSET:
            field_dict["category"] = category
        if status is not UNSET:
            field_dict["status"] = status
        if state is not UNSET:
            field_dict["state"] = state
        if resolve_error is not UNSET:
            field_dict["resolveError"] = resolve_error

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        file_id = d.pop("fileId")

        key_prefix = d.pop("keyPrefix")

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

        def _parse_created_by_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_by_id = _parse_created_by_id(d.pop("createdById", UNSET))

        def _parse_updated_by_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        updated_by_id = _parse_updated_by_id(d.pop("updatedById", UNSET))

        def _parse_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        key = _parse_key(d.pop("key", UNSET))

        def _parse_category(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        category = _parse_category(d.pop("category", UNSET))

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        def _parse_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        state = _parse_state(d.pop("state", UNSET))

        def _parse_resolve_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        resolve_error = _parse_resolve_error(d.pop("resolveError", UNSET))

        diagnostics_reconciliation_files_item = cls(
            file_id=file_id,
            key_prefix=key_prefix,
            tenant_eq_owner=tenant_eq_owner,
            tenant_id=tenant_id,
            owner_id=owner_id,
            created_by_id=created_by_id,
            updated_by_id=updated_by_id,
            key=key,
            category=category,
            status=status,
            state=state,
            resolve_error=resolve_error,
        )

        diagnostics_reconciliation_files_item.additional_properties = d
        return diagnostics_reconciliation_files_item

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
