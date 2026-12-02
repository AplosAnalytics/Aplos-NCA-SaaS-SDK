from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.analysis_queue_request_custom_tables_block_tables_item_type import (
    AnalysisQueueRequestCustomTablesBlockTablesItemType,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="AnalysisQueueRequestCustomTablesBlockTablesItem")


@_attrs_define
class AnalysisQueueRequestCustomTablesBlockTablesItem:
    """
    Attributes:
        type_ (AnalysisQueueRequestCustomTablesBlockTablesItemType | Unset): The item type, which selects the operation
            and the additional keys it accepts. See the named request examples for the per-type shape.
        title (str | Unset):
        subtitle (str | Unset):
        file_name (str | Unset):
    """

    type_: AnalysisQueueRequestCustomTablesBlockTablesItemType | Unset = UNSET
    title: str | Unset = UNSET
    subtitle: str | Unset = UNSET
    file_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        title = self.title

        subtitle = self.subtitle

        file_name = self.file_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if type_ is not UNSET:
            field_dict["type"] = type_
        if title is not UNSET:
            field_dict["title"] = title
        if subtitle is not UNSET:
            field_dict["subtitle"] = subtitle
        if file_name is not UNSET:
            field_dict["fileName"] = file_name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _type_ = d.pop("type", UNSET)
        type_: AnalysisQueueRequestCustomTablesBlockTablesItemType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = AnalysisQueueRequestCustomTablesBlockTablesItemType(_type_)

        title = d.pop("title", UNSET)

        subtitle = d.pop("subtitle", UNSET)

        file_name = d.pop("fileName", UNSET)

        analysis_queue_request_custom_tables_block_tables_item = cls(
            type_=type_,
            title=title,
            subtitle=subtitle,
            file_name=file_name,
        )

        analysis_queue_request_custom_tables_block_tables_item.additional_properties = d
        return analysis_queue_request_custom_tables_block_tables_item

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
