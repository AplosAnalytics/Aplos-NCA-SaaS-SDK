from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.analysis_queue_request_custom_reports_block_sections_item import (
        AnalysisQueueRequestCustomReportsBlockSectionsItem,
    )


T = TypeVar("T", bound="AnalysisQueueRequestCustomReportsBlock")


@_attrs_define
class AnalysisQueueRequestCustomReportsBlock:
    """Custom report configuration (the 'custom_reports' workflow-config block; also accepted as the deprecated singular
    'custom_report'). Assembles a document from a template plus sections. Loose by design — report items are lightweight
    refs enriched at runtime; per-item detail is documented by the named request examples.

        Attributes:
            name (str | Unset):
            description (str | Unset):
            version (str | Unset):
            author (str | Unset):
            author_email (str | Unset):
            template (str | Unset): Template document name (e.g. a .docx).
            sections (list[AnalysisQueueRequestCustomReportsBlockSectionsItem] | Unset): Report sections, each with optional
                page formatting and a list of item references. Unspecified sections (e.g. tables, plots) are auto-populated by
                the report builder from the parent execution's outputs.
            actions (Any | Unset): Report actions. Accepts either the legacy array form (["auto_update"]) or the object form
                ({"auto_update": true}).
            blocks (list[str] | Unset): Deprecated legacy sections format; use `sections`.
    """

    name: str | Unset = UNSET
    description: str | Unset = UNSET
    version: str | Unset = UNSET
    author: str | Unset = UNSET
    author_email: str | Unset = UNSET
    template: str | Unset = UNSET
    sections: list[AnalysisQueueRequestCustomReportsBlockSectionsItem] | Unset = UNSET
    actions: Any | Unset = UNSET
    blocks: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        version = self.version

        author = self.author

        author_email = self.author_email

        template = self.template

        sections: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.sections, Unset):
            sections = []
            for sections_item_data in self.sections:
                sections_item = sections_item_data.to_dict()
                sections.append(sections_item)

        actions = self.actions

        blocks: list[str] | Unset = UNSET
        if not isinstance(self.blocks, Unset):
            blocks = self.blocks

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if version is not UNSET:
            field_dict["version"] = version
        if author is not UNSET:
            field_dict["author"] = author
        if author_email is not UNSET:
            field_dict["authorEmail"] = author_email
        if template is not UNSET:
            field_dict["template"] = template
        if sections is not UNSET:
            field_dict["sections"] = sections
        if actions is not UNSET:
            field_dict["actions"] = actions
        if blocks is not UNSET:
            field_dict["blocks"] = blocks

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.analysis_queue_request_custom_reports_block_sections_item import (
            AnalysisQueueRequestCustomReportsBlockSectionsItem,
        )

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        version = d.pop("version", UNSET)

        author = d.pop("author", UNSET)

        author_email = d.pop("authorEmail", UNSET)

        template = d.pop("template", UNSET)

        _sections = d.pop("sections", UNSET)
        sections: list[AnalysisQueueRequestCustomReportsBlockSectionsItem] | Unset = (
            UNSET
        )
        if _sections is not UNSET:
            sections = []
            for sections_item_data in _sections:
                sections_item = (
                    AnalysisQueueRequestCustomReportsBlockSectionsItem.from_dict(
                        sections_item_data
                    )
                )

                sections.append(sections_item)

        actions = d.pop("actions", UNSET)

        blocks = cast(list[str], d.pop("blocks", UNSET))

        analysis_queue_request_custom_reports_block = cls(
            name=name,
            description=description,
            version=version,
            author=author,
            author_email=author_email,
            template=template,
            sections=sections,
            actions=actions,
            blocks=blocks,
        )

        analysis_queue_request_custom_reports_block.additional_properties = d
        return analysis_queue_request_custom_reports_block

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
