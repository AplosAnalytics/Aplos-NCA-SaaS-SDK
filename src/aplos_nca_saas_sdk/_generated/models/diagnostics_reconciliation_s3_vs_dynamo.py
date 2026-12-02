from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="DiagnosticsReconciliationS3VsDynamo")


@_attrs_define
class DiagnosticsReconciliationS3VsDynamo:
    """S3-vs-DynamoDB cross counts.

    Attributes:
        distinct_referenced_output_file_ids (int | Unset): Distinct output_file_ids referenced by the (execution-scoped,
            owner-agnostic) CalculationRecords.
        owner_scoped_category_count (int | None | Unset): File count under the EXPECTED owner's partition only (null
            when the expected identity could not be resolved).
        aggregator_recorded_actual_file_count (int | None | Unset): The file count the aggregator persisted as its
            completion ground truth (from the execution summary step stats).
    """

    distinct_referenced_output_file_ids: int | Unset = UNSET
    owner_scoped_category_count: int | None | Unset = UNSET
    aggregator_recorded_actual_file_count: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        distinct_referenced_output_file_ids = self.distinct_referenced_output_file_ids

        owner_scoped_category_count: int | None | Unset
        if isinstance(self.owner_scoped_category_count, Unset):
            owner_scoped_category_count = UNSET
        else:
            owner_scoped_category_count = self.owner_scoped_category_count

        aggregator_recorded_actual_file_count: int | None | Unset
        if isinstance(self.aggregator_recorded_actual_file_count, Unset):
            aggregator_recorded_actual_file_count = UNSET
        else:
            aggregator_recorded_actual_file_count = (
                self.aggregator_recorded_actual_file_count
            )

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if distinct_referenced_output_file_ids is not UNSET:
            field_dict["distinctReferencedOutputFileIds"] = (
                distinct_referenced_output_file_ids
            )
        if owner_scoped_category_count is not UNSET:
            field_dict["ownerScopedCategoryCount"] = owner_scoped_category_count
        if aggregator_recorded_actual_file_count is not UNSET:
            field_dict["aggregatorRecordedActualFileCount"] = (
                aggregator_recorded_actual_file_count
            )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        distinct_referenced_output_file_ids = d.pop(
            "distinctReferencedOutputFileIds", UNSET
        )

        def _parse_owner_scoped_category_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        owner_scoped_category_count = _parse_owner_scoped_category_count(
            d.pop("ownerScopedCategoryCount", UNSET)
        )

        def _parse_aggregator_recorded_actual_file_count(
            data: object,
        ) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        aggregator_recorded_actual_file_count = (
            _parse_aggregator_recorded_actual_file_count(
                d.pop("aggregatorRecordedActualFileCount", UNSET)
            )
        )

        diagnostics_reconciliation_s3_vs_dynamo = cls(
            distinct_referenced_output_file_ids=distinct_referenced_output_file_ids,
            owner_scoped_category_count=owner_scoped_category_count,
            aggregator_recorded_actual_file_count=aggregator_recorded_actual_file_count,
        )

        diagnostics_reconciliation_s3_vs_dynamo.additional_properties = d
        return diagnostics_reconciliation_s3_vs_dynamo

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
