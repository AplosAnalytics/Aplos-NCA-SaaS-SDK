from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar(
    "T", bound="AnalysisQueueRequestCalculationBlockColumnConfigConcentrationConfig"
)


@_attrs_define
class AnalysisQueueRequestCalculationBlockColumnConfigConcentrationConfig:
    """
    Attributes:
        analyzed (str | Unset):
        observed (str | Unset):
    """

    analyzed: str | Unset = UNSET
    observed: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        analyzed = self.analyzed

        observed = self.observed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if analyzed is not UNSET:
            field_dict["analyzed"] = analyzed
        if observed is not UNSET:
            field_dict["observed"] = observed

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        analyzed = d.pop("analyzed", UNSET)

        observed = d.pop("observed", UNSET)

        analysis_queue_request_calculation_block_column_config_concentration_config = (
            cls(
                analyzed=analyzed,
                observed=observed,
            )
        )

        analysis_queue_request_calculation_block_column_config_concentration_config.additional_properties = d
        return (
            analysis_queue_request_calculation_block_column_config_concentration_config
        )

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
