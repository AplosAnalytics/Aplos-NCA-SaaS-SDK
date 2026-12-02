from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.analysis_queue_request_calculation_block_steady_state_config_tau_type_0 import (
        AnalysisQueueRequestCalculationBlockSteadyStateConfigTauType0,
    )
    from ..models.analysis_queue_request_calculation_block_steady_state_config_tau_type_1 import (
        AnalysisQueueRequestCalculationBlockSteadyStateConfigTauType1,
    )


T = TypeVar("T", bound="AnalysisQueueRequestCalculationBlockSteadyStateConfig")


@_attrs_define
class AnalysisQueueRequestCalculationBlockSteadyStateConfig:
    """
    Attributes:
        tau (AnalysisQueueRequestCalculationBlockSteadyStateConfigTauType0 |
            AnalysisQueueRequestCalculationBlockSteadyStateConfigTauType1 | Unset): A value that is either supplied directly
            (value) or read from a named column in the input data (column).
    """

    tau: (
        AnalysisQueueRequestCalculationBlockSteadyStateConfigTauType0
        | AnalysisQueueRequestCalculationBlockSteadyStateConfigTauType1
        | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.analysis_queue_request_calculation_block_steady_state_config_tau_type_0 import (
            AnalysisQueueRequestCalculationBlockSteadyStateConfigTauType0,
        )

        tau: dict[str, Any] | Unset
        if isinstance(self.tau, Unset):
            tau = UNSET
        elif isinstance(
            self.tau, AnalysisQueueRequestCalculationBlockSteadyStateConfigTauType0
        ):
            tau = self.tau.to_dict()
        else:
            tau = self.tau.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tau is not UNSET:
            field_dict["tau"] = tau

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.analysis_queue_request_calculation_block_steady_state_config_tau_type_0 import (
            AnalysisQueueRequestCalculationBlockSteadyStateConfigTauType0,
        )
        from ..models.analysis_queue_request_calculation_block_steady_state_config_tau_type_1 import (
            AnalysisQueueRequestCalculationBlockSteadyStateConfigTauType1,
        )

        d = dict(src_dict)

        def _parse_tau(
            data: object,
        ) -> (
            AnalysisQueueRequestCalculationBlockSteadyStateConfigTauType0
            | AnalysisQueueRequestCalculationBlockSteadyStateConfigTauType1
            | Unset
        ):
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                tau_type_0 = AnalysisQueueRequestCalculationBlockSteadyStateConfigTauType0.from_dict(
                    data
                )

                return tau_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            tau_type_1 = (
                AnalysisQueueRequestCalculationBlockSteadyStateConfigTauType1.from_dict(
                    data
                )
            )

            return tau_type_1

        tau = _parse_tau(d.pop("tau", UNSET))

        analysis_queue_request_calculation_block_steady_state_config = cls(
            tau=tau,
        )

        analysis_queue_request_calculation_block_steady_state_config.additional_properties = d
        return analysis_queue_request_calculation_block_steady_state_config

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
