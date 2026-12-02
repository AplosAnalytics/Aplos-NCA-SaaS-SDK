from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.analysis_queue_request_calculation_block_column_config_concentration_config import (
        AnalysisQueueRequestCalculationBlockColumnConfigConcentrationConfig,
    )


T = TypeVar("T", bound="AnalysisQueueRequestCalculationBlockColumnConfig")


@_attrs_define
class AnalysisQueueRequestCalculationBlockColumnConfig:
    """
    Attributes:
        time (str | Unset):
        concentration (AnalysisQueueRequestCalculationBlockColumnConfigConcentrationConfig | Unset):
        unique_id (str | Unset):
        sorting (list[str] | Unset):
        grouping (list[str] | Unset):
        custom_columns (list[str] | Unset):
        blq_flag (str | Unset):
    """

    time: str | Unset = UNSET
    concentration: (
        AnalysisQueueRequestCalculationBlockColumnConfigConcentrationConfig | Unset
    ) = UNSET
    unique_id: str | Unset = UNSET
    sorting: list[str] | Unset = UNSET
    grouping: list[str] | Unset = UNSET
    custom_columns: list[str] | Unset = UNSET
    blq_flag: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        time = self.time

        concentration: dict[str, Any] | Unset = UNSET
        if not isinstance(self.concentration, Unset):
            concentration = self.concentration.to_dict()

        unique_id = self.unique_id

        sorting: list[str] | Unset = UNSET
        if not isinstance(self.sorting, Unset):
            sorting = self.sorting

        grouping: list[str] | Unset = UNSET
        if not isinstance(self.grouping, Unset):
            grouping = self.grouping

        custom_columns: list[str] | Unset = UNSET
        if not isinstance(self.custom_columns, Unset):
            custom_columns = self.custom_columns

        blq_flag = self.blq_flag

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if time is not UNSET:
            field_dict["time"] = time
        if concentration is not UNSET:
            field_dict["concentration"] = concentration
        if unique_id is not UNSET:
            field_dict["uniqueId"] = unique_id
        if sorting is not UNSET:
            field_dict["sorting"] = sorting
        if grouping is not UNSET:
            field_dict["grouping"] = grouping
        if custom_columns is not UNSET:
            field_dict["customColumns"] = custom_columns
        if blq_flag is not UNSET:
            field_dict["blqFlag"] = blq_flag

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.analysis_queue_request_calculation_block_column_config_concentration_config import (
            AnalysisQueueRequestCalculationBlockColumnConfigConcentrationConfig,
        )

        d = dict(src_dict)
        time = d.pop("time", UNSET)

        _concentration = d.pop("concentration", UNSET)
        concentration: (
            AnalysisQueueRequestCalculationBlockColumnConfigConcentrationConfig | Unset
        )
        if isinstance(_concentration, Unset):
            concentration = UNSET
        else:
            concentration = AnalysisQueueRequestCalculationBlockColumnConfigConcentrationConfig.from_dict(
                _concentration
            )

        unique_id = d.pop("uniqueId", UNSET)

        sorting = cast(list[str], d.pop("sorting", UNSET))

        grouping = cast(list[str], d.pop("grouping", UNSET))

        custom_columns = cast(list[str], d.pop("customColumns", UNSET))

        blq_flag = d.pop("blqFlag", UNSET)

        analysis_queue_request_calculation_block_column_config = cls(
            time=time,
            concentration=concentration,
            unique_id=unique_id,
            sorting=sorting,
            grouping=grouping,
            custom_columns=custom_columns,
            blq_flag=blq_flag,
        )

        analysis_queue_request_calculation_block_column_config.additional_properties = d
        return analysis_queue_request_calculation_block_column_config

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
