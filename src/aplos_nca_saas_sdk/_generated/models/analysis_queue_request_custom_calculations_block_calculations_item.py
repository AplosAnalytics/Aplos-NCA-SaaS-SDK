from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.analysis_queue_request_custom_calculations_block_calculations_item_type import (
    AnalysisQueueRequestCustomCalculationsBlockCalculationsItemType,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="AnalysisQueueRequestCustomCalculationsBlockCalculationsItem")


@_attrs_define
class AnalysisQueueRequestCustomCalculationsBlockCalculationsItem:
    """
    Attributes:
        type_ (AnalysisQueueRequestCustomCalculationsBlockCalculationsItemType | Unset): The item type, which selects
            the operation and the additional keys it accepts. See the named request examples for the per-type shape.
        paramcd (str | Unset): Parameter code (PARAMCD) for the calculation output.
        source_schema (str | Unset): When 'rule_schema', routes this item to a rule-backed calculation (a Data-Cleaning
            rule used as a calculation).
    """

    type_: AnalysisQueueRequestCustomCalculationsBlockCalculationsItemType | Unset = (
        UNSET
    )
    paramcd: str | Unset = UNSET
    source_schema: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        paramcd = self.paramcd

        source_schema = self.source_schema

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if type_ is not UNSET:
            field_dict["type"] = type_
        if paramcd is not UNSET:
            field_dict["paramcd"] = paramcd
        if source_schema is not UNSET:
            field_dict["sourceSchema"] = source_schema

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _type_ = d.pop("type", UNSET)
        type_: AnalysisQueueRequestCustomCalculationsBlockCalculationsItemType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = AnalysisQueueRequestCustomCalculationsBlockCalculationsItemType(
                _type_
            )

        paramcd = d.pop("paramcd", UNSET)

        source_schema = d.pop("sourceSchema", UNSET)

        analysis_queue_request_custom_calculations_block_calculations_item = cls(
            type_=type_,
            paramcd=paramcd,
            source_schema=source_schema,
        )

        analysis_queue_request_custom_calculations_block_calculations_item.additional_properties = d
        return analysis_queue_request_custom_calculations_block_calculations_item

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
