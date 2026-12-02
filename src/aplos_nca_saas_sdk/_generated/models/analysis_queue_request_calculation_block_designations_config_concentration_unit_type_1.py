from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar(
    "T",
    bound="AnalysisQueueRequestCalculationBlockDesignationsConfigConcentrationUnitType1",
)


@_attrs_define
class AnalysisQueueRequestCalculationBlockDesignationsConfigConcentrationUnitType1:
    """
    Attributes:
        column (str):
    """

    column: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        column = self.column

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "column": column,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        column = d.pop("column")

        analysis_queue_request_calculation_block_designations_config_concentration_unit_type_1 = cls(
            column=column,
        )

        analysis_queue_request_calculation_block_designations_config_concentration_unit_type_1.additional_properties = d
        return analysis_queue_request_calculation_block_designations_config_concentration_unit_type_1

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
