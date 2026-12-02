from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.execution_diagnostic_item import ExecutionDiagnosticItem


T = TypeVar("T", bound="DiagnosticsDetail")


@_attrs_define
class DiagnosticsDetail:
    """Full (uncapped) per-item issue/warning diagnostics for an execution, returned inline (NE-1882b). The same content as
    the package-root diagnostics.json. Retrieved from the durable diagnostics store, so it is available even when the
    package zip is not.

        Attributes:
            items (list[ExecutionDiagnosticItem]): Per-item diagnostic entries.
            count (int): Number of items returned.
            error_count (int): Number of error-severity items.
            warning_count (int): Number of warning-severity items.
            truncated_in_summary (bool): True when the execution summary inlined only the first 50 items; the full set is
                here.
    """

    items: list[ExecutionDiagnosticItem]
    count: int
    error_count: int
    warning_count: int
    truncated_in_summary: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        count = self.count

        error_count = self.error_count

        warning_count = self.warning_count

        truncated_in_summary = self.truncated_in_summary

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "items": items,
                "count": count,
                "errorCount": error_count,
                "warningCount": warning_count,
                "truncatedInSummary": truncated_in_summary,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.execution_diagnostic_item import ExecutionDiagnosticItem

        d = dict(src_dict)
        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = ExecutionDiagnosticItem.from_dict(items_item_data)

            items.append(items_item)

        count = d.pop("count")

        error_count = d.pop("errorCount")

        warning_count = d.pop("warningCount")

        truncated_in_summary = d.pop("truncatedInSummary")

        diagnostics_detail = cls(
            items=items,
            count=count,
            error_count=error_count,
            warning_count=warning_count,
            truncated_in_summary=truncated_in_summary,
        )

        diagnostics_detail.additional_properties = d
        return diagnostics_detail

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
