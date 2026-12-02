from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="AnalysisQueueRequestCalculationBlockPartialAucConfig")


@_attrs_define
class AnalysisQueueRequestCalculationBlockPartialAucConfig:
    """
    Attributes:
        name (str):
        code (str):
        start (float):
        end (float):
        method (str | Unset):
    """

    name: str
    code: str
    start: float
    end: float
    method: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        code = self.code

        start = self.start

        end = self.end

        method = self.method

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "code": code,
                "start": start,
                "end": end,
            }
        )
        if method is not UNSET:
            field_dict["method"] = method

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        code = d.pop("code")

        start = d.pop("start")

        end = d.pop("end")

        method = d.pop("method", UNSET)

        analysis_queue_request_calculation_block_partial_auc_config = cls(
            name=name,
            code=code,
            start=start,
            end=end,
            method=method,
        )

        analysis_queue_request_calculation_block_partial_auc_config.additional_properties = d
        return analysis_queue_request_calculation_block_partial_auc_config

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
