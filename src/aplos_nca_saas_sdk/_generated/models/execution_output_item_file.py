from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="ExecutionOutputItemFile")


@_attrs_define
class ExecutionOutputItemFile:
    """One file of an execution output item.

    Attributes:
        file_id (str): The file's id: pass it as `{file-id}` to the platform file download-url endpoint.
        file_name (str):
        role (str): What the file is: the engine's output type (image, csv, json, html, markdown, ...) or, for files the
            engine did not list, the name suffix after the item id (for example `pivot_csv`, `raw_csv`).
        content_type (str | Unset):
    """

    file_id: str
    file_name: str
    role: str
    content_type: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        file_id = self.file_id

        file_name = self.file_name

        role = self.role

        content_type = self.content_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "fileId": file_id,
                "fileName": file_name,
                "role": role,
            }
        )
        if content_type is not UNSET:
            field_dict["contentType"] = content_type

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        file_id = d.pop("fileId")

        file_name = d.pop("fileName")

        role = d.pop("role")

        content_type = d.pop("contentType", UNSET)

        execution_output_item_file = cls(
            file_id=file_id,
            file_name=file_name,
            role=role,
            content_type=content_type,
        )

        execution_output_item_file.additional_properties = d
        return execution_output_item_file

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
