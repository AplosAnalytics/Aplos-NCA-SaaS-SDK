from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="AnalysisQueueRequestCalculationBlockUnitsConfig")


@_attrs_define
class AnalysisQueueRequestCalculationBlockUnitsConfig:
    """
    Attributes:
        time (str | Unset):
        concentration (str | Unset):
        dose (str | Unset):
    """

    time: str | Unset = UNSET
    concentration: str | Unset = UNSET
    dose: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        time = self.time

        concentration = self.concentration

        dose = self.dose

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if time is not UNSET:
            field_dict["time"] = time
        if concentration is not UNSET:
            field_dict["concentration"] = concentration
        if dose is not UNSET:
            field_dict["dose"] = dose

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        time = d.pop("time", UNSET)

        concentration = d.pop("concentration", UNSET)

        dose = d.pop("dose", UNSET)

        analysis_queue_request_calculation_block_units_config = cls(
            time=time,
            concentration=concentration,
            dose=dose,
        )

        analysis_queue_request_calculation_block_units_config.additional_properties = d
        return analysis_queue_request_calculation_block_units_config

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
