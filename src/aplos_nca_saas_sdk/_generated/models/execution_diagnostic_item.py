from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.execution_diagnostic_item_severity import ExecutionDiagnosticItemSeverity
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.execution_diagnostic_item_details import (
        ExecutionDiagnosticItemDetails,
    )


T = TypeVar("T", bound="ExecutionDiagnosticItem")


@_attrs_define
class ExecutionDiagnosticItem:
    """A single unified diagnostic entry for one failed/flagged item, discriminated by `severity`. Mirrors
    aplos_nca_common.diagnostics.DiagnosticEntry. Shared by the execution status/history `diagnostics` array (NE-1892)
    and the full diagnostics-detail endpoint (NE-1882b).

        Attributes:
            severity (ExecutionDiagnosticItemSeverity): Relative importance of this entry.
            code (str): Machine-readable diagnostic code. Example: DATA_CLEANING_RULE_ERROR.
            message (str): Human-readable description.
            timestamp (str | Unset): ISO-8601 UTC timestamp (present on the full diagnostics-detail entries; omitted from
                the capped status/history array).
            item_id (str | Unset): Identifier of the item that triggered the entry (plot/table/rule/profile id).
            item_type (str | Unset): Category of the item (e.g. rule, plot, table, profile).
            step_type (str | Unset): The workflow step type this entry relates to.
            status (str | Unset): Terminal status of the step/item (e.g. failed).
            execution_id (str | Unset): Identifier of the child execution that PRODUCED this diagnostic (NE-1899). A
                workflow chain fans out into child executions (calculations, plots, tables, ...); this attributes the entry to
                the specific one so the UI can filter diagnostics per execution rather than repeating them across every
                execution in the chain. Distinct from the root/workflow execution the diagnostics are aggregated under.
            details (ExecutionDiagnosticItemDetails | Unset): Structured, machine-readable failure detail (e.g. reason,
                uniqueId).
    """

    severity: ExecutionDiagnosticItemSeverity
    code: str
    message: str
    timestamp: str | Unset = UNSET
    item_id: str | Unset = UNSET
    item_type: str | Unset = UNSET
    step_type: str | Unset = UNSET
    status: str | Unset = UNSET
    execution_id: str | Unset = UNSET
    details: ExecutionDiagnosticItemDetails | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        severity = self.severity.value

        code = self.code

        message = self.message

        timestamp = self.timestamp

        item_id = self.item_id

        item_type = self.item_type

        step_type = self.step_type

        status = self.status

        execution_id = self.execution_id

        details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.details, Unset):
            details = self.details.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "severity": severity,
                "code": code,
                "message": message,
            }
        )
        if timestamp is not UNSET:
            field_dict["timestamp"] = timestamp
        if item_id is not UNSET:
            field_dict["itemId"] = item_id
        if item_type is not UNSET:
            field_dict["itemType"] = item_type
        if step_type is not UNSET:
            field_dict["stepType"] = step_type
        if status is not UNSET:
            field_dict["status"] = status
        if execution_id is not UNSET:
            field_dict["executionId"] = execution_id
        if details is not UNSET:
            field_dict["details"] = details

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.execution_diagnostic_item_details import (
            ExecutionDiagnosticItemDetails,
        )

        d = dict(src_dict)
        severity = ExecutionDiagnosticItemSeverity(d.pop("severity"))

        code = d.pop("code")

        message = d.pop("message")

        timestamp = d.pop("timestamp", UNSET)

        item_id = d.pop("itemId", UNSET)

        item_type = d.pop("itemType", UNSET)

        step_type = d.pop("stepType", UNSET)

        status = d.pop("status", UNSET)

        execution_id = d.pop("executionId", UNSET)

        _details = d.pop("details", UNSET)
        details: ExecutionDiagnosticItemDetails | Unset
        if isinstance(_details, Unset):
            details = UNSET
        else:
            details = ExecutionDiagnosticItemDetails.from_dict(_details)

        execution_diagnostic_item = cls(
            severity=severity,
            code=code,
            message=message,
            timestamp=timestamp,
            item_id=item_id,
            item_type=item_type,
            step_type=step_type,
            status=status,
            execution_id=execution_id,
            details=details,
        )

        execution_diagnostic_item.additional_properties = d
        return execution_diagnostic_item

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
