from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="AnalysisQueueRequestCustomReportsBlockSectionsItemItemsItem")


@_attrs_define
class AnalysisQueueRequestCustomReportsBlockSectionsItemItemsItem:
    """Lightweight item reference. Only display/id/title/type are authored here; full metadata is enriched at runtime from
    the parent execution's outputs.

        Attributes:
            id (str | Unset):
            type_ (str | Unset): Item type, e.g. 'table' or 'plot'.
            title (str | Unset):
            display (Any | Unset):
    """

    id: str | Unset = UNSET
    type_: str | Unset = UNSET
    title: str | Unset = UNSET
    display: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        type_ = self.type_

        title = self.title

        display = self.display

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if type_ is not UNSET:
            field_dict["type"] = type_
        if title is not UNSET:
            field_dict["title"] = title
        if display is not UNSET:
            field_dict["display"] = display

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        type_ = d.pop("type", UNSET)

        title = d.pop("title", UNSET)

        display = d.pop("display", UNSET)

        analysis_queue_request_custom_reports_block_sections_item_items_item = cls(
            id=id,
            type_=type_,
            title=title,
            display=display,
        )

        analysis_queue_request_custom_reports_block_sections_item_items_item.additional_properties = d
        return analysis_queue_request_custom_reports_block_sections_item_items_item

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
