from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.analysis_queue_request_custom_calculations_block_calculations_item import (
        AnalysisQueueRequestCustomCalculationsBlockCalculationsItem,
    )
    from ..models.analysis_queue_request_custom_calculations_block_output import (
        AnalysisQueueRequestCustomCalculationsBlockOutput,
    )


T = TypeVar("T", bound="AnalysisQueueRequestCustomCalculationsBlock")


@_attrs_define
class AnalysisQueueRequestCustomCalculationsBlock:
    """Custom post-analysis calculations configuration (the 'custom_calculations' workflow-config block). Generated from
    the calculation registries; do not edit by hand.

        Attributes:
            output (AnalysisQueueRequestCustomCalculationsBlockOutput | Unset):
            calculations (list[AnalysisQueueRequestCustomCalculationsBlockCalculationsItem] | Unset): Ordered list of post-
                analysis calculations. Each item is self-describing by its `type`; accepted `type` values are code-derived from
                the native calculation registry plus the rule-backed calculation registry. Per-type keys are documented by the
                named request examples.
    """

    output: AnalysisQueueRequestCustomCalculationsBlockOutput | Unset = UNSET
    calculations: (
        list[AnalysisQueueRequestCustomCalculationsBlockCalculationsItem] | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        output: dict[str, Any] | Unset = UNSET
        if not isinstance(self.output, Unset):
            output = self.output.to_dict()

        calculations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.calculations, Unset):
            calculations = []
            for calculations_item_data in self.calculations:
                calculations_item = calculations_item_data.to_dict()
                calculations.append(calculations_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if output is not UNSET:
            field_dict["output"] = output
        if calculations is not UNSET:
            field_dict["calculations"] = calculations

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.analysis_queue_request_custom_calculations_block_calculations_item import (
            AnalysisQueueRequestCustomCalculationsBlockCalculationsItem,
        )
        from ..models.analysis_queue_request_custom_calculations_block_output import (
            AnalysisQueueRequestCustomCalculationsBlockOutput,
        )

        d = dict(src_dict)
        _output = d.pop("output", UNSET)
        output: AnalysisQueueRequestCustomCalculationsBlockOutput | Unset
        if isinstance(_output, Unset):
            output = UNSET
        else:
            output = AnalysisQueueRequestCustomCalculationsBlockOutput.from_dict(
                _output
            )

        _calculations = d.pop("calculations", UNSET)
        calculations: (
            list[AnalysisQueueRequestCustomCalculationsBlockCalculationsItem] | Unset
        ) = UNSET
        if _calculations is not UNSET:
            calculations = []
            for calculations_item_data in _calculations:
                calculations_item = AnalysisQueueRequestCustomCalculationsBlockCalculationsItem.from_dict(
                    calculations_item_data
                )

                calculations.append(calculations_item)

        analysis_queue_request_custom_calculations_block = cls(
            output=output,
            calculations=calculations,
        )

        analysis_queue_request_custom_calculations_block.additional_properties = d
        return analysis_queue_request_custom_calculations_block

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
