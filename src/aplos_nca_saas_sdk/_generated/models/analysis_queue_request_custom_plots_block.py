from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.analysis_queue_request_custom_plots_block_output import (
        AnalysisQueueRequestCustomPlotsBlockOutput,
    )
    from ..models.analysis_queue_request_custom_plots_block_plots_item import (
        AnalysisQueueRequestCustomPlotsBlockPlotsItem,
    )


T = TypeVar("T", bound="AnalysisQueueRequestCustomPlotsBlock")


@_attrs_define
class AnalysisQueueRequestCustomPlotsBlock:
    """Custom plotting configuration (the 'custom_plots' workflow-config block). Generated from the plot registry; do not
    edit by hand.

        Attributes:
            output (AnalysisQueueRequestCustomPlotsBlockOutput | Unset):
            plots (list[AnalysisQueueRequestCustomPlotsBlockPlotsItem] | Unset): List of plots to generate. Each plot is
                self-describing by its `type`; accepted `type` values are code-derived from the plot registry. The
                axis/column/grouping/condition keys depend on the plot type and are documented by the named request examples.
    """

    output: AnalysisQueueRequestCustomPlotsBlockOutput | Unset = UNSET
    plots: list[AnalysisQueueRequestCustomPlotsBlockPlotsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        output: dict[str, Any] | Unset = UNSET
        if not isinstance(self.output, Unset):
            output = self.output.to_dict()

        plots: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.plots, Unset):
            plots = []
            for plots_item_data in self.plots:
                plots_item = plots_item_data.to_dict()
                plots.append(plots_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if output is not UNSET:
            field_dict["output"] = output
        if plots is not UNSET:
            field_dict["plots"] = plots

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.analysis_queue_request_custom_plots_block_output import (
            AnalysisQueueRequestCustomPlotsBlockOutput,
        )
        from ..models.analysis_queue_request_custom_plots_block_plots_item import (
            AnalysisQueueRequestCustomPlotsBlockPlotsItem,
        )

        d = dict(src_dict)
        _output = d.pop("output", UNSET)
        output: AnalysisQueueRequestCustomPlotsBlockOutput | Unset
        if isinstance(_output, Unset):
            output = UNSET
        else:
            output = AnalysisQueueRequestCustomPlotsBlockOutput.from_dict(_output)

        _plots = d.pop("plots", UNSET)
        plots: list[AnalysisQueueRequestCustomPlotsBlockPlotsItem] | Unset = UNSET
        if _plots is not UNSET:
            plots = []
            for plots_item_data in _plots:
                plots_item = AnalysisQueueRequestCustomPlotsBlockPlotsItem.from_dict(
                    plots_item_data
                )

                plots.append(plots_item)

        analysis_queue_request_custom_plots_block = cls(
            output=output,
            plots=plots,
        )

        analysis_queue_request_custom_plots_block.additional_properties = d
        return analysis_queue_request_custom_plots_block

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
