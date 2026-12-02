from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.analysis_queue_request_calculation_block_column_config import (
        AnalysisQueueRequestCalculationBlockColumnConfig,
    )
    from ..models.analysis_queue_request_calculation_block_designations_config import (
        AnalysisQueueRequestCalculationBlockDesignationsConfig,
    )
    from ..models.analysis_queue_request_calculation_block_dosing_config import (
        AnalysisQueueRequestCalculationBlockDosingConfig,
    )
    from ..models.analysis_queue_request_calculation_block_infusion_config import (
        AnalysisQueueRequestCalculationBlockInfusionConfig,
    )
    from ..models.analysis_queue_request_calculation_block_kel_rules_config import (
        AnalysisQueueRequestCalculationBlockKelRulesConfig,
    )
    from ..models.analysis_queue_request_calculation_block_partial_auc_config import (
        AnalysisQueueRequestCalculationBlockPartialAucConfig,
    )
    from ..models.analysis_queue_request_calculation_block_steady_state_config import (
        AnalysisQueueRequestCalculationBlockSteadyStateConfig,
    )
    from ..models.analysis_queue_request_calculation_block_units_config import (
        AnalysisQueueRequestCalculationBlockUnitsConfig,
    )


T = TypeVar("T", bound="AnalysisQueueRequestCalculationBlock")


@_attrs_define
class AnalysisQueueRequestCalculationBlock:
    """NCA calculation configuration (the 'calculation' workflow-config block). Generated from the ParameterAttributes
    model owned by the analysis engine; do not edit by hand.

        Attributes:
            dosing (AnalysisQueueRequestCalculationBlockDosingConfig | Unset):
            columns (AnalysisQueueRequestCalculationBlockColumnConfig | Unset):
            designations (AnalysisQueueRequestCalculationBlockDesignationsConfig | Unset):
            units (AnalysisQueueRequestCalculationBlockUnitsConfig | Unset):
            kel_rules (AnalysisQueueRequestCalculationBlockKelRulesConfig | Unset):
            infusion (AnalysisQueueRequestCalculationBlockInfusionConfig | Unset):
            steady_state (AnalysisQueueRequestCalculationBlockSteadyStateConfig | Unset):
            partial_aucs (list[AnalysisQueueRequestCalculationBlockPartialAucConfig] | Unset):
            significant_figures (int | Unset):
    """

    dosing: AnalysisQueueRequestCalculationBlockDosingConfig | Unset = UNSET
    columns: AnalysisQueueRequestCalculationBlockColumnConfig | Unset = UNSET
    designations: AnalysisQueueRequestCalculationBlockDesignationsConfig | Unset = UNSET
    units: AnalysisQueueRequestCalculationBlockUnitsConfig | Unset = UNSET
    kel_rules: AnalysisQueueRequestCalculationBlockKelRulesConfig | Unset = UNSET
    infusion: AnalysisQueueRequestCalculationBlockInfusionConfig | Unset = UNSET
    steady_state: AnalysisQueueRequestCalculationBlockSteadyStateConfig | Unset = UNSET
    partial_aucs: list[AnalysisQueueRequestCalculationBlockPartialAucConfig] | Unset = (
        UNSET
    )
    significant_figures: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dosing: dict[str, Any] | Unset = UNSET
        if not isinstance(self.dosing, Unset):
            dosing = self.dosing.to_dict()

        columns: dict[str, Any] | Unset = UNSET
        if not isinstance(self.columns, Unset):
            columns = self.columns.to_dict()

        designations: dict[str, Any] | Unset = UNSET
        if not isinstance(self.designations, Unset):
            designations = self.designations.to_dict()

        units: dict[str, Any] | Unset = UNSET
        if not isinstance(self.units, Unset):
            units = self.units.to_dict()

        kel_rules: dict[str, Any] | Unset = UNSET
        if not isinstance(self.kel_rules, Unset):
            kel_rules = self.kel_rules.to_dict()

        infusion: dict[str, Any] | Unset = UNSET
        if not isinstance(self.infusion, Unset):
            infusion = self.infusion.to_dict()

        steady_state: dict[str, Any] | Unset = UNSET
        if not isinstance(self.steady_state, Unset):
            steady_state = self.steady_state.to_dict()

        partial_aucs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.partial_aucs, Unset):
            partial_aucs = []
            for partial_aucs_item_data in self.partial_aucs:
                partial_aucs_item = partial_aucs_item_data.to_dict()
                partial_aucs.append(partial_aucs_item)

        significant_figures = self.significant_figures

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dosing is not UNSET:
            field_dict["dosing"] = dosing
        if columns is not UNSET:
            field_dict["columns"] = columns
        if designations is not UNSET:
            field_dict["designations"] = designations
        if units is not UNSET:
            field_dict["units"] = units
        if kel_rules is not UNSET:
            field_dict["kelRules"] = kel_rules
        if infusion is not UNSET:
            field_dict["infusion"] = infusion
        if steady_state is not UNSET:
            field_dict["steadyState"] = steady_state
        if partial_aucs is not UNSET:
            field_dict["partialAucs"] = partial_aucs
        if significant_figures is not UNSET:
            field_dict["significantFigures"] = significant_figures

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.analysis_queue_request_calculation_block_column_config import (
            AnalysisQueueRequestCalculationBlockColumnConfig,
        )
        from ..models.analysis_queue_request_calculation_block_designations_config import (
            AnalysisQueueRequestCalculationBlockDesignationsConfig,
        )
        from ..models.analysis_queue_request_calculation_block_dosing_config import (
            AnalysisQueueRequestCalculationBlockDosingConfig,
        )
        from ..models.analysis_queue_request_calculation_block_infusion_config import (
            AnalysisQueueRequestCalculationBlockInfusionConfig,
        )
        from ..models.analysis_queue_request_calculation_block_kel_rules_config import (
            AnalysisQueueRequestCalculationBlockKelRulesConfig,
        )
        from ..models.analysis_queue_request_calculation_block_partial_auc_config import (
            AnalysisQueueRequestCalculationBlockPartialAucConfig,
        )
        from ..models.analysis_queue_request_calculation_block_steady_state_config import (
            AnalysisQueueRequestCalculationBlockSteadyStateConfig,
        )
        from ..models.analysis_queue_request_calculation_block_units_config import (
            AnalysisQueueRequestCalculationBlockUnitsConfig,
        )

        d = dict(src_dict)
        _dosing = d.pop("dosing", UNSET)
        dosing: AnalysisQueueRequestCalculationBlockDosingConfig | Unset
        if isinstance(_dosing, Unset):
            dosing = UNSET
        else:
            dosing = AnalysisQueueRequestCalculationBlockDosingConfig.from_dict(_dosing)

        _columns = d.pop("columns", UNSET)
        columns: AnalysisQueueRequestCalculationBlockColumnConfig | Unset
        if isinstance(_columns, Unset):
            columns = UNSET
        else:
            columns = AnalysisQueueRequestCalculationBlockColumnConfig.from_dict(
                _columns
            )

        _designations = d.pop("designations", UNSET)
        designations: AnalysisQueueRequestCalculationBlockDesignationsConfig | Unset
        if isinstance(_designations, Unset):
            designations = UNSET
        else:
            designations = (
                AnalysisQueueRequestCalculationBlockDesignationsConfig.from_dict(
                    _designations
                )
            )

        _units = d.pop("units", UNSET)
        units: AnalysisQueueRequestCalculationBlockUnitsConfig | Unset
        if isinstance(_units, Unset):
            units = UNSET
        else:
            units = AnalysisQueueRequestCalculationBlockUnitsConfig.from_dict(_units)

        _kel_rules = d.pop("kelRules", UNSET)
        kel_rules: AnalysisQueueRequestCalculationBlockKelRulesConfig | Unset
        if isinstance(_kel_rules, Unset):
            kel_rules = UNSET
        else:
            kel_rules = AnalysisQueueRequestCalculationBlockKelRulesConfig.from_dict(
                _kel_rules
            )

        _infusion = d.pop("infusion", UNSET)
        infusion: AnalysisQueueRequestCalculationBlockInfusionConfig | Unset
        if isinstance(_infusion, Unset):
            infusion = UNSET
        else:
            infusion = AnalysisQueueRequestCalculationBlockInfusionConfig.from_dict(
                _infusion
            )

        _steady_state = d.pop("steadyState", UNSET)
        steady_state: AnalysisQueueRequestCalculationBlockSteadyStateConfig | Unset
        if isinstance(_steady_state, Unset):
            steady_state = UNSET
        else:
            steady_state = (
                AnalysisQueueRequestCalculationBlockSteadyStateConfig.from_dict(
                    _steady_state
                )
            )

        _partial_aucs = d.pop("partialAucs", UNSET)
        partial_aucs: (
            list[AnalysisQueueRequestCalculationBlockPartialAucConfig] | Unset
        ) = UNSET
        if _partial_aucs is not UNSET:
            partial_aucs = []
            for partial_aucs_item_data in _partial_aucs:
                partial_aucs_item = (
                    AnalysisQueueRequestCalculationBlockPartialAucConfig.from_dict(
                        partial_aucs_item_data
                    )
                )

                partial_aucs.append(partial_aucs_item)

        significant_figures = d.pop("significantFigures", UNSET)

        analysis_queue_request_calculation_block = cls(
            dosing=dosing,
            columns=columns,
            designations=designations,
            units=units,
            kel_rules=kel_rules,
            infusion=infusion,
            steady_state=steady_state,
            partial_aucs=partial_aucs,
            significant_figures=significant_figures,
        )

        analysis_queue_request_calculation_block.additional_properties = d
        return analysis_queue_request_calculation_block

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
