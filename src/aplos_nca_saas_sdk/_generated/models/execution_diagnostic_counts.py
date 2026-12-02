from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="ExecutionDiagnosticCounts")


@_attrs_define
class ExecutionDiagnosticCounts:
    """Per-severity diagnostic counts for the run (true totals, not capped by the `diagnostics` array length).

    Attributes:
        error (int):
        warning (int):
        info (int):
        total (int):
    """

    error: int
    warning: int
    info: int
    total: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        error = self.error

        warning = self.warning

        info = self.info

        total = self.total

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "error": error,
                "warning": warning,
                "info": info,
                "total": total,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        error = d.pop("error")

        warning = d.pop("warning")

        info = d.pop("info")

        total = d.pop("total")

        execution_diagnostic_counts = cls(
            error=error,
            warning=warning,
            info=info,
            total=total,
        )

        execution_diagnostic_counts.additional_properties = d
        return execution_diagnostic_counts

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
