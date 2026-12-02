from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="AnalysisQueueRequestCustomReportsBlockSectionsItemFormats")


@_attrs_define
class AnalysisQueueRequestCustomReportsBlockSectionsItemFormats:
    """Per-section page formatting.

    Attributes:
        page_orientation (str | Unset):
        page_size (str | Unset):
    """

    page_orientation: str | Unset = UNSET
    page_size: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        page_orientation = self.page_orientation

        page_size = self.page_size

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if page_orientation is not UNSET:
            field_dict["pageOrientation"] = page_orientation
        if page_size is not UNSET:
            field_dict["pageSize"] = page_size

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        page_orientation = d.pop("pageOrientation", UNSET)

        page_size = d.pop("pageSize", UNSET)

        analysis_queue_request_custom_reports_block_sections_item_formats = cls(
            page_orientation=page_orientation,
            page_size=page_size,
        )

        analysis_queue_request_custom_reports_block_sections_item_formats.additional_properties = d
        return analysis_queue_request_custom_reports_block_sections_item_formats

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
