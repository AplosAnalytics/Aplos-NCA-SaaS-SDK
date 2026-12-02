from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.analysis_queue_request_calculation_block_infusion_config_duration_type_0 import (
        AnalysisQueueRequestCalculationBlockInfusionConfigDurationType0,
    )
    from ..models.analysis_queue_request_calculation_block_infusion_config_duration_type_1 import (
        AnalysisQueueRequestCalculationBlockInfusionConfigDurationType1,
    )
    from ..models.analysis_queue_request_calculation_block_infusion_config_end_time_type_0 import (
        AnalysisQueueRequestCalculationBlockInfusionConfigEndTimeType0,
    )
    from ..models.analysis_queue_request_calculation_block_infusion_config_end_time_type_1 import (
        AnalysisQueueRequestCalculationBlockInfusionConfigEndTimeType1,
    )
    from ..models.analysis_queue_request_calculation_block_infusion_config_rate_type_0 import (
        AnalysisQueueRequestCalculationBlockInfusionConfigRateType0,
    )
    from ..models.analysis_queue_request_calculation_block_infusion_config_rate_type_1 import (
        AnalysisQueueRequestCalculationBlockInfusionConfigRateType1,
    )
    from ..models.analysis_queue_request_calculation_block_infusion_config_start_time_type_0 import (
        AnalysisQueueRequestCalculationBlockInfusionConfigStartTimeType0,
    )
    from ..models.analysis_queue_request_calculation_block_infusion_config_start_time_type_1 import (
        AnalysisQueueRequestCalculationBlockInfusionConfigStartTimeType1,
    )


T = TypeVar("T", bound="AnalysisQueueRequestCalculationBlockInfusionConfig")


@_attrs_define
class AnalysisQueueRequestCalculationBlockInfusionConfig:
    """
    Attributes:
        duration (AnalysisQueueRequestCalculationBlockInfusionConfigDurationType0 |
            AnalysisQueueRequestCalculationBlockInfusionConfigDurationType1 | Unset): A value that is either supplied
            directly (value) or read from a named column in the input data (column).
        rate (AnalysisQueueRequestCalculationBlockInfusionConfigRateType0 |
            AnalysisQueueRequestCalculationBlockInfusionConfigRateType1 | Unset): A value that is either supplied directly
            (value) or read from a named column in the input data (column).
        start_time (AnalysisQueueRequestCalculationBlockInfusionConfigStartTimeType0 |
            AnalysisQueueRequestCalculationBlockInfusionConfigStartTimeType1 | Unset): A value that is either supplied
            directly (value) or read from a named column in the input data (column).
        end_time (AnalysisQueueRequestCalculationBlockInfusionConfigEndTimeType0 |
            AnalysisQueueRequestCalculationBlockInfusionConfigEndTimeType1 | Unset): A value that is either supplied
            directly (value) or read from a named column in the input data (column).
    """

    duration: (
        AnalysisQueueRequestCalculationBlockInfusionConfigDurationType0
        | AnalysisQueueRequestCalculationBlockInfusionConfigDurationType1
        | Unset
    ) = UNSET
    rate: (
        AnalysisQueueRequestCalculationBlockInfusionConfigRateType0
        | AnalysisQueueRequestCalculationBlockInfusionConfigRateType1
        | Unset
    ) = UNSET
    start_time: (
        AnalysisQueueRequestCalculationBlockInfusionConfigStartTimeType0
        | AnalysisQueueRequestCalculationBlockInfusionConfigStartTimeType1
        | Unset
    ) = UNSET
    end_time: (
        AnalysisQueueRequestCalculationBlockInfusionConfigEndTimeType0
        | AnalysisQueueRequestCalculationBlockInfusionConfigEndTimeType1
        | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.analysis_queue_request_calculation_block_infusion_config_duration_type_0 import (
            AnalysisQueueRequestCalculationBlockInfusionConfigDurationType0,
        )
        from ..models.analysis_queue_request_calculation_block_infusion_config_end_time_type_0 import (
            AnalysisQueueRequestCalculationBlockInfusionConfigEndTimeType0,
        )
        from ..models.analysis_queue_request_calculation_block_infusion_config_rate_type_0 import (
            AnalysisQueueRequestCalculationBlockInfusionConfigRateType0,
        )
        from ..models.analysis_queue_request_calculation_block_infusion_config_start_time_type_0 import (
            AnalysisQueueRequestCalculationBlockInfusionConfigStartTimeType0,
        )

        duration: dict[str, Any] | Unset
        if isinstance(self.duration, Unset):
            duration = UNSET
        elif isinstance(
            self.duration,
            AnalysisQueueRequestCalculationBlockInfusionConfigDurationType0,
        ):
            duration = self.duration.to_dict()
        else:
            duration = self.duration.to_dict()

        rate: dict[str, Any] | Unset
        if isinstance(self.rate, Unset):
            rate = UNSET
        elif isinstance(
            self.rate, AnalysisQueueRequestCalculationBlockInfusionConfigRateType0
        ):
            rate = self.rate.to_dict()
        else:
            rate = self.rate.to_dict()

        start_time: dict[str, Any] | Unset
        if isinstance(self.start_time, Unset):
            start_time = UNSET
        elif isinstance(
            self.start_time,
            AnalysisQueueRequestCalculationBlockInfusionConfigStartTimeType0,
        ):
            start_time = self.start_time.to_dict()
        else:
            start_time = self.start_time.to_dict()

        end_time: dict[str, Any] | Unset
        if isinstance(self.end_time, Unset):
            end_time = UNSET
        elif isinstance(
            self.end_time,
            AnalysisQueueRequestCalculationBlockInfusionConfigEndTimeType0,
        ):
            end_time = self.end_time.to_dict()
        else:
            end_time = self.end_time.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if duration is not UNSET:
            field_dict["duration"] = duration
        if rate is not UNSET:
            field_dict["rate"] = rate
        if start_time is not UNSET:
            field_dict["startTime"] = start_time
        if end_time is not UNSET:
            field_dict["endTime"] = end_time

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.analysis_queue_request_calculation_block_infusion_config_duration_type_0 import (
            AnalysisQueueRequestCalculationBlockInfusionConfigDurationType0,
        )
        from ..models.analysis_queue_request_calculation_block_infusion_config_duration_type_1 import (
            AnalysisQueueRequestCalculationBlockInfusionConfigDurationType1,
        )
        from ..models.analysis_queue_request_calculation_block_infusion_config_end_time_type_0 import (
            AnalysisQueueRequestCalculationBlockInfusionConfigEndTimeType0,
        )
        from ..models.analysis_queue_request_calculation_block_infusion_config_end_time_type_1 import (
            AnalysisQueueRequestCalculationBlockInfusionConfigEndTimeType1,
        )
        from ..models.analysis_queue_request_calculation_block_infusion_config_rate_type_0 import (
            AnalysisQueueRequestCalculationBlockInfusionConfigRateType0,
        )
        from ..models.analysis_queue_request_calculation_block_infusion_config_rate_type_1 import (
            AnalysisQueueRequestCalculationBlockInfusionConfigRateType1,
        )
        from ..models.analysis_queue_request_calculation_block_infusion_config_start_time_type_0 import (
            AnalysisQueueRequestCalculationBlockInfusionConfigStartTimeType0,
        )
        from ..models.analysis_queue_request_calculation_block_infusion_config_start_time_type_1 import (
            AnalysisQueueRequestCalculationBlockInfusionConfigStartTimeType1,
        )

        d = dict(src_dict)

        def _parse_duration(
            data: object,
        ) -> (
            AnalysisQueueRequestCalculationBlockInfusionConfigDurationType0
            | AnalysisQueueRequestCalculationBlockInfusionConfigDurationType1
            | Unset
        ):
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                duration_type_0 = AnalysisQueueRequestCalculationBlockInfusionConfigDurationType0.from_dict(
                    data
                )

                return duration_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            duration_type_1 = AnalysisQueueRequestCalculationBlockInfusionConfigDurationType1.from_dict(
                data
            )

            return duration_type_1

        duration = _parse_duration(d.pop("duration", UNSET))

        def _parse_rate(
            data: object,
        ) -> (
            AnalysisQueueRequestCalculationBlockInfusionConfigRateType0
            | AnalysisQueueRequestCalculationBlockInfusionConfigRateType1
            | Unset
        ):
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                rate_type_0 = AnalysisQueueRequestCalculationBlockInfusionConfigRateType0.from_dict(
                    data
                )

                return rate_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            rate_type_1 = (
                AnalysisQueueRequestCalculationBlockInfusionConfigRateType1.from_dict(
                    data
                )
            )

            return rate_type_1

        rate = _parse_rate(d.pop("rate", UNSET))

        def _parse_start_time(
            data: object,
        ) -> (
            AnalysisQueueRequestCalculationBlockInfusionConfigStartTimeType0
            | AnalysisQueueRequestCalculationBlockInfusionConfigStartTimeType1
            | Unset
        ):
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                start_time_type_0 = AnalysisQueueRequestCalculationBlockInfusionConfigStartTimeType0.from_dict(
                    data
                )

                return start_time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            start_time_type_1 = AnalysisQueueRequestCalculationBlockInfusionConfigStartTimeType1.from_dict(
                data
            )

            return start_time_type_1

        start_time = _parse_start_time(d.pop("startTime", UNSET))

        def _parse_end_time(
            data: object,
        ) -> (
            AnalysisQueueRequestCalculationBlockInfusionConfigEndTimeType0
            | AnalysisQueueRequestCalculationBlockInfusionConfigEndTimeType1
            | Unset
        ):
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                end_time_type_0 = AnalysisQueueRequestCalculationBlockInfusionConfigEndTimeType0.from_dict(
                    data
                )

                return end_time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            end_time_type_1 = AnalysisQueueRequestCalculationBlockInfusionConfigEndTimeType1.from_dict(
                data
            )

            return end_time_type_1

        end_time = _parse_end_time(d.pop("endTime", UNSET))

        analysis_queue_request_calculation_block_infusion_config = cls(
            duration=duration,
            rate=rate,
            start_time=start_time,
            end_time=end_time,
        )

        analysis_queue_request_calculation_block_infusion_config.additional_properties = d
        return analysis_queue_request_calculation_block_infusion_config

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
