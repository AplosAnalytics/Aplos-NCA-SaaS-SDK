from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="DiagnosticsReconciliationAggregatorProvenance")


@_attrs_define
class DiagnosticsReconciliationAggregatorProvenance:
    """Completion provenance the aggregator persisted on the execution summary step (read model-drivenly).

    Attributes:
        completion_source (None | str | Unset): How the aggregator decided the step completed (e.g. status_ground_truth,
            status_ground_truth_stale_files, coordination_counter).
        actual_file_count (int | None | Unset):
        requeue_count (int | None | Unset):
        consecutive_stale_file_count (int | None | Unset):
    """

    completion_source: None | str | Unset = UNSET
    actual_file_count: int | None | Unset = UNSET
    requeue_count: int | None | Unset = UNSET
    consecutive_stale_file_count: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        completion_source: None | str | Unset
        if isinstance(self.completion_source, Unset):
            completion_source = UNSET
        else:
            completion_source = self.completion_source

        actual_file_count: int | None | Unset
        if isinstance(self.actual_file_count, Unset):
            actual_file_count = UNSET
        else:
            actual_file_count = self.actual_file_count

        requeue_count: int | None | Unset
        if isinstance(self.requeue_count, Unset):
            requeue_count = UNSET
        else:
            requeue_count = self.requeue_count

        consecutive_stale_file_count: int | None | Unset
        if isinstance(self.consecutive_stale_file_count, Unset):
            consecutive_stale_file_count = UNSET
        else:
            consecutive_stale_file_count = self.consecutive_stale_file_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if completion_source is not UNSET:
            field_dict["completionSource"] = completion_source
        if actual_file_count is not UNSET:
            field_dict["actualFileCount"] = actual_file_count
        if requeue_count is not UNSET:
            field_dict["requeueCount"] = requeue_count
        if consecutive_stale_file_count is not UNSET:
            field_dict["consecutiveStaleFileCount"] = consecutive_stale_file_count

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_completion_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        completion_source = _parse_completion_source(d.pop("completionSource", UNSET))

        def _parse_actual_file_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        actual_file_count = _parse_actual_file_count(d.pop("actualFileCount", UNSET))

        def _parse_requeue_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        requeue_count = _parse_requeue_count(d.pop("requeueCount", UNSET))

        def _parse_consecutive_stale_file_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        consecutive_stale_file_count = _parse_consecutive_stale_file_count(
            d.pop("consecutiveStaleFileCount", UNSET)
        )

        diagnostics_reconciliation_aggregator_provenance = cls(
            completion_source=completion_source,
            actual_file_count=actual_file_count,
            requeue_count=requeue_count,
            consecutive_stale_file_count=consecutive_stale_file_count,
        )

        diagnostics_reconciliation_aggregator_provenance.additional_properties = d
        return diagnostics_reconciliation_aggregator_provenance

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
