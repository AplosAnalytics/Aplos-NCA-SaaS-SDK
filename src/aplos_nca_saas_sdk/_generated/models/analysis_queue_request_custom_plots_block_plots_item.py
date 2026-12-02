from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.analysis_queue_request_custom_plots_block_plots_item_type import (
    AnalysisQueueRequestCustomPlotsBlockPlotsItemType,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="AnalysisQueueRequestCustomPlotsBlockPlotsItem")


@_attrs_define
class AnalysisQueueRequestCustomPlotsBlockPlotsItem:
    """
    Attributes:
        type_ (AnalysisQueueRequestCustomPlotsBlockPlotsItemType | Unset): The item type, which selects the operation
            and the additional keys it accepts. See the named request examples for the per-type shape.
        title (str | Unset):
        theme (str | Unset):
    """

    type_: AnalysisQueueRequestCustomPlotsBlockPlotsItemType | Unset = UNSET
    title: str | Unset = UNSET
    theme: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        title = self.title

        theme = self.theme

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if type_ is not UNSET:
            field_dict["type"] = type_
        if title is not UNSET:
            field_dict["title"] = title
        if theme is not UNSET:
            field_dict["theme"] = theme

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _type_ = d.pop("type", UNSET)
        type_: AnalysisQueueRequestCustomPlotsBlockPlotsItemType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = AnalysisQueueRequestCustomPlotsBlockPlotsItemType(_type_)

        title = d.pop("title", UNSET)

        theme = d.pop("theme", UNSET)

        analysis_queue_request_custom_plots_block_plots_item = cls(
            type_=type_,
            title=title,
            theme=theme,
        )

        analysis_queue_request_custom_plots_block_plots_item.additional_properties = d
        return analysis_queue_request_custom_plots_block_plots_item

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
