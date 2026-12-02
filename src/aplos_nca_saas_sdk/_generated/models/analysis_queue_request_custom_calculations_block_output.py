from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="AnalysisQueueRequestCustomCalculationsBlockOutput")


@_attrs_define
class AnalysisQueueRequestCustomCalculationsBlockOutput:
    """
    Attributes:
        sort (list[str] | Unset): Optional output sort columns.
        file_name (str | Unset):
    """

    sort: list[str] | Unset = UNSET
    file_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sort: list[str] | Unset = UNSET
        if not isinstance(self.sort, Unset):
            sort = self.sort

        file_name = self.file_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if sort is not UNSET:
            field_dict["sort"] = sort
        if file_name is not UNSET:
            field_dict["fileName"] = file_name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        sort = cast(list[str], d.pop("sort", UNSET))

        file_name = d.pop("fileName", UNSET)

        analysis_queue_request_custom_calculations_block_output = cls(
            sort=sort,
            file_name=file_name,
        )

        analysis_queue_request_custom_calculations_block_output.additional_properties = d
        return analysis_queue_request_custom_calculations_block_output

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
