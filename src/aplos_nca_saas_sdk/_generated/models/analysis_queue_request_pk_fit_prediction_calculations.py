from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="AnalysisQueueRequestPkFitPredictionCalculations")


@_attrs_define
class AnalysisQueueRequestPkFitPredictionCalculations:
    """Optional (NE-1995) sibling of custom_calculations, sent as `pkFitPredictionCalculations` (camelCase on the wire).
    Same shape as custom_calculations ({calculations: [...], output: {sort: [...]}}) but rule-backed entries only: each
    entry carries sourceSchema "rule_schema" and a Data-Cleaning rule `type`. Runs against pk-fit-prediction.csv and
    produces pk-fit-prediction-custom-calcs.csv. Any combination of customCalculations, pkFitResultsCalculations and
    pkFitPredictionCalculations is valid, including fit-only; requests without it behave exactly as before.

    """

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        analysis_queue_request_pk_fit_prediction_calculations = cls()

        analysis_queue_request_pk_fit_prediction_calculations.additional_properties = d
        return analysis_queue_request_pk_fit_prediction_calculations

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
