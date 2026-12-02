from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.analysis_queue_request_calculation_block_designations_config_blq_type_0 import (
        AnalysisQueueRequestCalculationBlockDesignationsConfigBlqType0,
    )
    from ..models.analysis_queue_request_calculation_block_designations_config_blq_type_1 import (
        AnalysisQueueRequestCalculationBlockDesignationsConfigBlqType1,
    )
    from ..models.analysis_queue_request_calculation_block_designations_config_concentration_unit_type_0 import (
        AnalysisQueueRequestCalculationBlockDesignationsConfigConcentrationUnitType0,
    )
    from ..models.analysis_queue_request_calculation_block_designations_config_concentration_unit_type_1 import (
        AnalysisQueueRequestCalculationBlockDesignationsConfigConcentrationUnitType1,
    )
    from ..models.analysis_queue_request_calculation_block_designations_config_missing_type_0 import (
        AnalysisQueueRequestCalculationBlockDesignationsConfigMissingType0,
    )
    from ..models.analysis_queue_request_calculation_block_designations_config_missing_type_1 import (
        AnalysisQueueRequestCalculationBlockDesignationsConfigMissingType1,
    )


T = TypeVar("T", bound="AnalysisQueueRequestCalculationBlockDesignationsConfig")


@_attrs_define
class AnalysisQueueRequestCalculationBlockDesignationsConfig:
    """
    Attributes:
        blq (AnalysisQueueRequestCalculationBlockDesignationsConfigBlqType0 |
            AnalysisQueueRequestCalculationBlockDesignationsConfigBlqType1 | Unset): A value that is either supplied
            directly (value) or read from a named column in the input data (column).
        missing (AnalysisQueueRequestCalculationBlockDesignationsConfigMissingType0 |
            AnalysisQueueRequestCalculationBlockDesignationsConfigMissingType1 | Unset): A value that is either supplied
            directly (value) or read from a named column in the input data (column).
        concentration_unit (AnalysisQueueRequestCalculationBlockDesignationsConfigConcentrationUnitType0 |
            AnalysisQueueRequestCalculationBlockDesignationsConfigConcentrationUnitType1 | Unset): A value that is either
            supplied directly (value) or read from a named column in the input data (column).
    """

    blq: (
        AnalysisQueueRequestCalculationBlockDesignationsConfigBlqType0
        | AnalysisQueueRequestCalculationBlockDesignationsConfigBlqType1
        | Unset
    ) = UNSET
    missing: (
        AnalysisQueueRequestCalculationBlockDesignationsConfigMissingType0
        | AnalysisQueueRequestCalculationBlockDesignationsConfigMissingType1
        | Unset
    ) = UNSET
    concentration_unit: (
        AnalysisQueueRequestCalculationBlockDesignationsConfigConcentrationUnitType0
        | AnalysisQueueRequestCalculationBlockDesignationsConfigConcentrationUnitType1
        | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.analysis_queue_request_calculation_block_designations_config_blq_type_0 import (
            AnalysisQueueRequestCalculationBlockDesignationsConfigBlqType0,
        )
        from ..models.analysis_queue_request_calculation_block_designations_config_concentration_unit_type_0 import (
            AnalysisQueueRequestCalculationBlockDesignationsConfigConcentrationUnitType0,
        )
        from ..models.analysis_queue_request_calculation_block_designations_config_missing_type_0 import (
            AnalysisQueueRequestCalculationBlockDesignationsConfigMissingType0,
        )

        blq: dict[str, Any] | Unset
        if isinstance(self.blq, Unset):
            blq = UNSET
        elif isinstance(
            self.blq, AnalysisQueueRequestCalculationBlockDesignationsConfigBlqType0
        ):
            blq = self.blq.to_dict()
        else:
            blq = self.blq.to_dict()

        missing: dict[str, Any] | Unset
        if isinstance(self.missing, Unset):
            missing = UNSET
        elif isinstance(
            self.missing,
            AnalysisQueueRequestCalculationBlockDesignationsConfigMissingType0,
        ):
            missing = self.missing.to_dict()
        else:
            missing = self.missing.to_dict()

        concentration_unit: dict[str, Any] | Unset
        if isinstance(self.concentration_unit, Unset):
            concentration_unit = UNSET
        elif isinstance(
            self.concentration_unit,
            AnalysisQueueRequestCalculationBlockDesignationsConfigConcentrationUnitType0,
        ):
            concentration_unit = self.concentration_unit.to_dict()
        else:
            concentration_unit = self.concentration_unit.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if blq is not UNSET:
            field_dict["blq"] = blq
        if missing is not UNSET:
            field_dict["missing"] = missing
        if concentration_unit is not UNSET:
            field_dict["concentrationUnit"] = concentration_unit

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.analysis_queue_request_calculation_block_designations_config_blq_type_0 import (
            AnalysisQueueRequestCalculationBlockDesignationsConfigBlqType0,
        )
        from ..models.analysis_queue_request_calculation_block_designations_config_blq_type_1 import (
            AnalysisQueueRequestCalculationBlockDesignationsConfigBlqType1,
        )
        from ..models.analysis_queue_request_calculation_block_designations_config_concentration_unit_type_0 import (
            AnalysisQueueRequestCalculationBlockDesignationsConfigConcentrationUnitType0,
        )
        from ..models.analysis_queue_request_calculation_block_designations_config_concentration_unit_type_1 import (
            AnalysisQueueRequestCalculationBlockDesignationsConfigConcentrationUnitType1,
        )
        from ..models.analysis_queue_request_calculation_block_designations_config_missing_type_0 import (
            AnalysisQueueRequestCalculationBlockDesignationsConfigMissingType0,
        )
        from ..models.analysis_queue_request_calculation_block_designations_config_missing_type_1 import (
            AnalysisQueueRequestCalculationBlockDesignationsConfigMissingType1,
        )

        d = dict(src_dict)

        def _parse_blq(
            data: object,
        ) -> (
            AnalysisQueueRequestCalculationBlockDesignationsConfigBlqType0
            | AnalysisQueueRequestCalculationBlockDesignationsConfigBlqType1
            | Unset
        ):
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                blq_type_0 = AnalysisQueueRequestCalculationBlockDesignationsConfigBlqType0.from_dict(
                    data
                )

                return blq_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            blq_type_1 = AnalysisQueueRequestCalculationBlockDesignationsConfigBlqType1.from_dict(
                data
            )

            return blq_type_1

        blq = _parse_blq(d.pop("blq", UNSET))

        def _parse_missing(
            data: object,
        ) -> (
            AnalysisQueueRequestCalculationBlockDesignationsConfigMissingType0
            | AnalysisQueueRequestCalculationBlockDesignationsConfigMissingType1
            | Unset
        ):
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                missing_type_0 = AnalysisQueueRequestCalculationBlockDesignationsConfigMissingType0.from_dict(
                    data
                )

                return missing_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            missing_type_1 = AnalysisQueueRequestCalculationBlockDesignationsConfigMissingType1.from_dict(
                data
            )

            return missing_type_1

        missing = _parse_missing(d.pop("missing", UNSET))

        def _parse_concentration_unit(
            data: object,
        ) -> (
            AnalysisQueueRequestCalculationBlockDesignationsConfigConcentrationUnitType0
            | AnalysisQueueRequestCalculationBlockDesignationsConfigConcentrationUnitType1
            | Unset
        ):
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                concentration_unit_type_0 = AnalysisQueueRequestCalculationBlockDesignationsConfigConcentrationUnitType0.from_dict(
                    data
                )

                return concentration_unit_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            concentration_unit_type_1 = AnalysisQueueRequestCalculationBlockDesignationsConfigConcentrationUnitType1.from_dict(
                data
            )

            return concentration_unit_type_1

        concentration_unit = _parse_concentration_unit(
            d.pop("concentrationUnit", UNSET)
        )

        analysis_queue_request_calculation_block_designations_config = cls(
            blq=blq,
            missing=missing,
            concentration_unit=concentration_unit,
        )

        analysis_queue_request_calculation_block_designations_config.additional_properties = d
        return analysis_queue_request_calculation_block_designations_config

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
