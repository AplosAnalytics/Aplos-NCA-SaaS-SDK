from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.analysis_queue_request_data_cleaning_block_rules_item_type import (
    AnalysisQueueRequestDataCleaningBlockRulesItemType,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="AnalysisQueueRequestDataCleaningBlockRulesItem")


@_attrs_define
class AnalysisQueueRequestDataCleaningBlockRulesItem:
    """
    Attributes:
        type_ (AnalysisQueueRequestDataCleaningBlockRulesItemType | Unset): The item type, which selects the operation
            and the additional keys it accepts. See the named request examples for the per-type shape.
        id (str | Unset):
        name (str | Unset):
        description (str | Unset):
        enabled (bool | Unset):
    """

    type_: AnalysisQueueRequestDataCleaningBlockRulesItemType | Unset = UNSET
    id: str | Unset = UNSET
    name: str | Unset = UNSET
    description: str | Unset = UNSET
    enabled: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        id = self.id

        name = self.name

        description = self.description

        enabled = self.enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if type_ is not UNSET:
            field_dict["type"] = type_
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if enabled is not UNSET:
            field_dict["enabled"] = enabled

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _type_ = d.pop("type", UNSET)
        type_: AnalysisQueueRequestDataCleaningBlockRulesItemType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = AnalysisQueueRequestDataCleaningBlockRulesItemType(_type_)

        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        enabled = d.pop("enabled", UNSET)

        analysis_queue_request_data_cleaning_block_rules_item = cls(
            type_=type_,
            id=id,
            name=name,
            description=description,
            enabled=enabled,
        )

        analysis_queue_request_data_cleaning_block_rules_item.additional_properties = d
        return analysis_queue_request_data_cleaning_block_rules_item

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
