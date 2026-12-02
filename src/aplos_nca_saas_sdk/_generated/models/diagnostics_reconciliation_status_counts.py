from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="DiagnosticsReconciliationStatusCounts")


@_attrs_define
class DiagnosticsReconciliationStatusCounts:
    """CalculationRecord counts by status.

    Attributes:
        completed (int | Unset):
        failed (int | Unset):
        pending (int | Unset):
        running (int | Unset):
        requeued (int | Unset):
    """

    completed: int | Unset = UNSET
    failed: int | Unset = UNSET
    pending: int | Unset = UNSET
    running: int | Unset = UNSET
    requeued: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        completed = self.completed

        failed = self.failed

        pending = self.pending

        running = self.running

        requeued = self.requeued

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if completed is not UNSET:
            field_dict["completed"] = completed
        if failed is not UNSET:
            field_dict["failed"] = failed
        if pending is not UNSET:
            field_dict["pending"] = pending
        if running is not UNSET:
            field_dict["running"] = running
        if requeued is not UNSET:
            field_dict["requeued"] = requeued

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        completed = d.pop("completed", UNSET)

        failed = d.pop("failed", UNSET)

        pending = d.pop("pending", UNSET)

        running = d.pop("running", UNSET)

        requeued = d.pop("requeued", UNSET)

        diagnostics_reconciliation_status_counts = cls(
            completed=completed,
            failed=failed,
            pending=pending,
            running=running,
            requeued=requeued,
        )

        diagnostics_reconciliation_status_counts.additional_properties = d
        return diagnostics_reconciliation_status_counts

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
