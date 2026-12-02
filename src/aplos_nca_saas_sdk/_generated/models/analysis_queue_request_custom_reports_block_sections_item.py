from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.analysis_queue_request_custom_reports_block_sections_item_formats import (
        AnalysisQueueRequestCustomReportsBlockSectionsItemFormats,
    )
    from ..models.analysis_queue_request_custom_reports_block_sections_item_items_item import (
        AnalysisQueueRequestCustomReportsBlockSectionsItemItemsItem,
    )


T = TypeVar("T", bound="AnalysisQueueRequestCustomReportsBlockSectionsItem")


@_attrs_define
class AnalysisQueueRequestCustomReportsBlockSectionsItem:
    """
    Attributes:
        name (str | Unset):
        formats (AnalysisQueueRequestCustomReportsBlockSectionsItemFormats | Unset): Per-section page formatting.
        items (list[AnalysisQueueRequestCustomReportsBlockSectionsItemItemsItem] | Unset):
    """

    name: str | Unset = UNSET
    formats: AnalysisQueueRequestCustomReportsBlockSectionsItemFormats | Unset = UNSET
    items: list[AnalysisQueueRequestCustomReportsBlockSectionsItemItemsItem] | Unset = (
        UNSET
    )
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        formats: dict[str, Any] | Unset = UNSET
        if not isinstance(self.formats, Unset):
            formats = self.formats.to_dict()

        items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.items, Unset):
            items = []
            for items_item_data in self.items:
                items_item = items_item_data.to_dict()
                items.append(items_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if formats is not UNSET:
            field_dict["formats"] = formats
        if items is not UNSET:
            field_dict["items"] = items

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.analysis_queue_request_custom_reports_block_sections_item_formats import (
            AnalysisQueueRequestCustomReportsBlockSectionsItemFormats,
        )
        from ..models.analysis_queue_request_custom_reports_block_sections_item_items_item import (
            AnalysisQueueRequestCustomReportsBlockSectionsItemItemsItem,
        )

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        _formats = d.pop("formats", UNSET)
        formats: AnalysisQueueRequestCustomReportsBlockSectionsItemFormats | Unset
        if isinstance(_formats, Unset):
            formats = UNSET
        else:
            formats = (
                AnalysisQueueRequestCustomReportsBlockSectionsItemFormats.from_dict(
                    _formats
                )
            )

        _items = d.pop("items", UNSET)
        items: (
            list[AnalysisQueueRequestCustomReportsBlockSectionsItemItemsItem] | Unset
        ) = UNSET
        if _items is not UNSET:
            items = []
            for items_item_data in _items:
                items_item = AnalysisQueueRequestCustomReportsBlockSectionsItemItemsItem.from_dict(
                    items_item_data
                )

                items.append(items_item)

        analysis_queue_request_custom_reports_block_sections_item = cls(
            name=name,
            formats=formats,
            items=items,
        )

        analysis_queue_request_custom_reports_block_sections_item.additional_properties = d
        return analysis_queue_request_custom_reports_block_sections_item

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
