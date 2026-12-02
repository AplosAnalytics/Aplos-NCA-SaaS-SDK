from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.analysis_queue_request_data_cleaning_block_output import (
        AnalysisQueueRequestDataCleaningBlockOutput,
    )
    from ..models.analysis_queue_request_data_cleaning_block_rules_item import (
        AnalysisQueueRequestDataCleaningBlockRulesItem,
    )


T = TypeVar("T", bound="AnalysisQueueRequestDataCleaningBlock")


@_attrs_define
class AnalysisQueueRequestDataCleaningBlock:
    """Data-cleaning configuration (the 'data_cleaning' workflow-config block). Generated from the data-cleaning rule
    registry; do not edit by hand.

        Attributes:
            output (AnalysisQueueRequestDataCleaningBlockOutput | Unset):
            rules (list[AnalysisQueueRequestDataCleaningBlockRulesItem] | Unset): Ordered list of cleaning rules applied in
                sequence. Each rule is self-describing by its `type` (a preset catalog); some rules are composite and carry
                their own nested `rules[]`. Accepted `type` values are code-derived from RULE_REGISTRY. Per-type keys are
                documented by the named request examples.
            rule_execution_mode (str | Unset): How rule errors are handled: fail-fast vs allow-to-run (tolerate per-rule
                errors). See the data-cleaning docs.
    """

    output: AnalysisQueueRequestDataCleaningBlockOutput | Unset = UNSET
    rules: list[AnalysisQueueRequestDataCleaningBlockRulesItem] | Unset = UNSET
    rule_execution_mode: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        output: dict[str, Any] | Unset = UNSET
        if not isinstance(self.output, Unset):
            output = self.output.to_dict()

        rules: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.rules, Unset):
            rules = []
            for rules_item_data in self.rules:
                rules_item = rules_item_data.to_dict()
                rules.append(rules_item)

        rule_execution_mode = self.rule_execution_mode

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if output is not UNSET:
            field_dict["output"] = output
        if rules is not UNSET:
            field_dict["rules"] = rules
        if rule_execution_mode is not UNSET:
            field_dict["ruleExecutionMode"] = rule_execution_mode

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.analysis_queue_request_data_cleaning_block_output import (
            AnalysisQueueRequestDataCleaningBlockOutput,
        )
        from ..models.analysis_queue_request_data_cleaning_block_rules_item import (
            AnalysisQueueRequestDataCleaningBlockRulesItem,
        )

        d = dict(src_dict)
        _output = d.pop("output", UNSET)
        output: AnalysisQueueRequestDataCleaningBlockOutput | Unset
        if isinstance(_output, Unset):
            output = UNSET
        else:
            output = AnalysisQueueRequestDataCleaningBlockOutput.from_dict(_output)

        _rules = d.pop("rules", UNSET)
        rules: list[AnalysisQueueRequestDataCleaningBlockRulesItem] | Unset = UNSET
        if _rules is not UNSET:
            rules = []
            for rules_item_data in _rules:
                rules_item = AnalysisQueueRequestDataCleaningBlockRulesItem.from_dict(
                    rules_item_data
                )

                rules.append(rules_item)

        rule_execution_mode = d.pop("ruleExecutionMode", UNSET)

        analysis_queue_request_data_cleaning_block = cls(
            output=output,
            rules=rules,
            rule_execution_mode=rule_execution_mode,
        )

        analysis_queue_request_data_cleaning_block.additional_properties = d
        return analysis_queue_request_data_cleaning_block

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
