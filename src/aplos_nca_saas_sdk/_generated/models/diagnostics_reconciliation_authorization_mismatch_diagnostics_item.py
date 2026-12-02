from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.diagnostics_reconciliation_authorization_mismatch_diagnostics_item_context_data import (
        DiagnosticsReconciliationAuthorizationMismatchDiagnosticsItemContextData,
    )


T = TypeVar("T", bound="DiagnosticsReconciliationAuthorizationMismatchDiagnosticsItem")


@_attrs_define
class DiagnosticsReconciliationAuthorizationMismatchDiagnosticsItem:
    """
    Attributes:
        timestamp (None | str | Unset):
        execution_id (None | str | Unset):
        message (None | str | Unset):
        severity (None | str | Unset):
        context_data (DiagnosticsReconciliationAuthorizationMismatchDiagnosticsItemContextData | Unset):
    """

    timestamp: None | str | Unset = UNSET
    execution_id: None | str | Unset = UNSET
    message: None | str | Unset = UNSET
    severity: None | str | Unset = UNSET
    context_data: (
        DiagnosticsReconciliationAuthorizationMismatchDiagnosticsItemContextData | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        timestamp: None | str | Unset
        if isinstance(self.timestamp, Unset):
            timestamp = UNSET
        else:
            timestamp = self.timestamp

        execution_id: None | str | Unset
        if isinstance(self.execution_id, Unset):
            execution_id = UNSET
        else:
            execution_id = self.execution_id

        message: None | str | Unset
        if isinstance(self.message, Unset):
            message = UNSET
        else:
            message = self.message

        severity: None | str | Unset
        if isinstance(self.severity, Unset):
            severity = UNSET
        else:
            severity = self.severity

        context_data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.context_data, Unset):
            context_data = self.context_data.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if timestamp is not UNSET:
            field_dict["timestamp"] = timestamp
        if execution_id is not UNSET:
            field_dict["executionId"] = execution_id
        if message is not UNSET:
            field_dict["message"] = message
        if severity is not UNSET:
            field_dict["severity"] = severity
        if context_data is not UNSET:
            field_dict["contextData"] = context_data

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.diagnostics_reconciliation_authorization_mismatch_diagnostics_item_context_data import (
            DiagnosticsReconciliationAuthorizationMismatchDiagnosticsItemContextData,
        )

        d = dict(src_dict)

        def _parse_timestamp(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        timestamp = _parse_timestamp(d.pop("timestamp", UNSET))

        def _parse_execution_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        execution_id = _parse_execution_id(d.pop("executionId", UNSET))

        def _parse_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        message = _parse_message(d.pop("message", UNSET))

        def _parse_severity(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        severity = _parse_severity(d.pop("severity", UNSET))

        _context_data = d.pop("contextData", UNSET)
        context_data: (
            DiagnosticsReconciliationAuthorizationMismatchDiagnosticsItemContextData
            | Unset
        )
        if isinstance(_context_data, Unset):
            context_data = UNSET
        else:
            context_data = DiagnosticsReconciliationAuthorizationMismatchDiagnosticsItemContextData.from_dict(
                _context_data
            )

        diagnostics_reconciliation_authorization_mismatch_diagnostics_item = cls(
            timestamp=timestamp,
            execution_id=execution_id,
            message=message,
            severity=severity,
            context_data=context_data,
        )

        diagnostics_reconciliation_authorization_mismatch_diagnostics_item.additional_properties = d
        return diagnostics_reconciliation_authorization_mismatch_diagnostics_item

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
