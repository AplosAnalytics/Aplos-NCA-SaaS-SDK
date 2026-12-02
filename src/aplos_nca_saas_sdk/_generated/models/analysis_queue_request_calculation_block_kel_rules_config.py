from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="AnalysisQueueRequestCalculationBlockKelRulesConfig")


@_attrs_define
class AnalysisQueueRequestCalculationBlockKelRulesConfig:
    """
    Attributes:
        method (int | Unset):
        min_points (int | Unset):
        max_points (int | Unset):
        r_squared_threshold (float | Unset):
        adjusted_r_squared (bool | Unset):
        tie (list[str] | Unset):
        minimum_span (float | Unset):
        earliest_time_point (float | Unset):
        maximum_extrapolation_linear (float | Unset):
        maximum_extrapolation_log (float | Unset):
    """

    method: int | Unset = UNSET
    min_points: int | Unset = UNSET
    max_points: int | Unset = UNSET
    r_squared_threshold: float | Unset = UNSET
    adjusted_r_squared: bool | Unset = UNSET
    tie: list[str] | Unset = UNSET
    minimum_span: float | Unset = UNSET
    earliest_time_point: float | Unset = UNSET
    maximum_extrapolation_linear: float | Unset = UNSET
    maximum_extrapolation_log: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        method = self.method

        min_points = self.min_points

        max_points = self.max_points

        r_squared_threshold = self.r_squared_threshold

        adjusted_r_squared = self.adjusted_r_squared

        tie: list[str] | Unset = UNSET
        if not isinstance(self.tie, Unset):
            tie = self.tie

        minimum_span = self.minimum_span

        earliest_time_point = self.earliest_time_point

        maximum_extrapolation_linear = self.maximum_extrapolation_linear

        maximum_extrapolation_log = self.maximum_extrapolation_log

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if method is not UNSET:
            field_dict["method"] = method
        if min_points is not UNSET:
            field_dict["minPoints"] = min_points
        if max_points is not UNSET:
            field_dict["maxPoints"] = max_points
        if r_squared_threshold is not UNSET:
            field_dict["rSquaredThreshold"] = r_squared_threshold
        if adjusted_r_squared is not UNSET:
            field_dict["adjustedRSquared"] = adjusted_r_squared
        if tie is not UNSET:
            field_dict["tie"] = tie
        if minimum_span is not UNSET:
            field_dict["minimumSpan"] = minimum_span
        if earliest_time_point is not UNSET:
            field_dict["earliestTimePoint"] = earliest_time_point
        if maximum_extrapolation_linear is not UNSET:
            field_dict["maximumExtrapolationLinear"] = maximum_extrapolation_linear
        if maximum_extrapolation_log is not UNSET:
            field_dict["maximumExtrapolationLog"] = maximum_extrapolation_log

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        method = d.pop("method", UNSET)

        min_points = d.pop("minPoints", UNSET)

        max_points = d.pop("maxPoints", UNSET)

        r_squared_threshold = d.pop("rSquaredThreshold", UNSET)

        adjusted_r_squared = d.pop("adjustedRSquared", UNSET)

        tie = cast(list[str], d.pop("tie", UNSET))

        minimum_span = d.pop("minimumSpan", UNSET)

        earliest_time_point = d.pop("earliestTimePoint", UNSET)

        maximum_extrapolation_linear = d.pop("maximumExtrapolationLinear", UNSET)

        maximum_extrapolation_log = d.pop("maximumExtrapolationLog", UNSET)

        analysis_queue_request_calculation_block_kel_rules_config = cls(
            method=method,
            min_points=min_points,
            max_points=max_points,
            r_squared_threshold=r_squared_threshold,
            adjusted_r_squared=adjusted_r_squared,
            tie=tie,
            minimum_span=minimum_span,
            earliest_time_point=earliest_time_point,
            maximum_extrapolation_linear=maximum_extrapolation_linear,
            maximum_extrapolation_log=maximum_extrapolation_log,
        )

        analysis_queue_request_calculation_block_kel_rules_config.additional_properties = d
        return analysis_queue_request_calculation_block_kel_rules_config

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
