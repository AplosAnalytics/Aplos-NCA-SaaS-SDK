from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.analysis_queue_request_calculation_block_dosing_config_amount_type_0 import (
        AnalysisQueueRequestCalculationBlockDosingConfigAmountType0,
    )
    from ..models.analysis_queue_request_calculation_block_dosing_config_amount_type_1 import (
        AnalysisQueueRequestCalculationBlockDosingConfigAmountType1,
    )
    from ..models.analysis_queue_request_calculation_block_dosing_config_frequency_type_0 import (
        AnalysisQueueRequestCalculationBlockDosingConfigFrequencyType0,
    )
    from ..models.analysis_queue_request_calculation_block_dosing_config_frequency_type_1 import (
        AnalysisQueueRequestCalculationBlockDosingConfigFrequencyType1,
    )
    from ..models.analysis_queue_request_calculation_block_dosing_config_time_type_0 import (
        AnalysisQueueRequestCalculationBlockDosingConfigTimeType0,
    )
    from ..models.analysis_queue_request_calculation_block_dosing_config_time_type_1 import (
        AnalysisQueueRequestCalculationBlockDosingConfigTimeType1,
    )
    from ..models.analysis_queue_request_calculation_block_dosing_config_type_type_0 import (
        AnalysisQueueRequestCalculationBlockDosingConfigTypeType0,
    )
    from ..models.analysis_queue_request_calculation_block_dosing_config_type_type_1 import (
        AnalysisQueueRequestCalculationBlockDosingConfigTypeType1,
    )
    from ..models.analysis_queue_request_calculation_block_dosing_config_units_type_0 import (
        AnalysisQueueRequestCalculationBlockDosingConfigUnitsType0,
    )
    from ..models.analysis_queue_request_calculation_block_dosing_config_units_type_1 import (
        AnalysisQueueRequestCalculationBlockDosingConfigUnitsType1,
    )


T = TypeVar("T", bound="AnalysisQueueRequestCalculationBlockDosingConfig")


@_attrs_define
class AnalysisQueueRequestCalculationBlockDosingConfig:
    """
    Attributes:
        type_ (AnalysisQueueRequestCalculationBlockDosingConfigTypeType0 |
            AnalysisQueueRequestCalculationBlockDosingConfigTypeType1 | Unset): A value that is either supplied directly
            (value) or read from a named column in the input data (column).
        frequency (AnalysisQueueRequestCalculationBlockDosingConfigFrequencyType0 |
            AnalysisQueueRequestCalculationBlockDosingConfigFrequencyType1 | Unset): A value that is either supplied
            directly (value) or read from a named column in the input data (column).
        amount (AnalysisQueueRequestCalculationBlockDosingConfigAmountType0 |
            AnalysisQueueRequestCalculationBlockDosingConfigAmountType1 | Unset): A value that is either supplied directly
            (value) or read from a named column in the input data (column).
        time (AnalysisQueueRequestCalculationBlockDosingConfigTimeType0 |
            AnalysisQueueRequestCalculationBlockDosingConfigTimeType1 | Unset): A value that is either supplied directly
            (value) or read from a named column in the input data (column).
        units (AnalysisQueueRequestCalculationBlockDosingConfigUnitsType0 |
            AnalysisQueueRequestCalculationBlockDosingConfigUnitsType1 | Unset): A value that is either supplied directly
            (value) or read from a named column in the input data (column).
    """

    type_: (
        AnalysisQueueRequestCalculationBlockDosingConfigTypeType0
        | AnalysisQueueRequestCalculationBlockDosingConfigTypeType1
        | Unset
    ) = UNSET
    frequency: (
        AnalysisQueueRequestCalculationBlockDosingConfigFrequencyType0
        | AnalysisQueueRequestCalculationBlockDosingConfigFrequencyType1
        | Unset
    ) = UNSET
    amount: (
        AnalysisQueueRequestCalculationBlockDosingConfigAmountType0
        | AnalysisQueueRequestCalculationBlockDosingConfigAmountType1
        | Unset
    ) = UNSET
    time: (
        AnalysisQueueRequestCalculationBlockDosingConfigTimeType0
        | AnalysisQueueRequestCalculationBlockDosingConfigTimeType1
        | Unset
    ) = UNSET
    units: (
        AnalysisQueueRequestCalculationBlockDosingConfigUnitsType0
        | AnalysisQueueRequestCalculationBlockDosingConfigUnitsType1
        | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.analysis_queue_request_calculation_block_dosing_config_amount_type_0 import (
            AnalysisQueueRequestCalculationBlockDosingConfigAmountType0,
        )
        from ..models.analysis_queue_request_calculation_block_dosing_config_frequency_type_0 import (
            AnalysisQueueRequestCalculationBlockDosingConfigFrequencyType0,
        )
        from ..models.analysis_queue_request_calculation_block_dosing_config_time_type_0 import (
            AnalysisQueueRequestCalculationBlockDosingConfigTimeType0,
        )
        from ..models.analysis_queue_request_calculation_block_dosing_config_type_type_0 import (
            AnalysisQueueRequestCalculationBlockDosingConfigTypeType0,
        )
        from ..models.analysis_queue_request_calculation_block_dosing_config_units_type_0 import (
            AnalysisQueueRequestCalculationBlockDosingConfigUnitsType0,
        )

        type_: dict[str, Any] | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        elif isinstance(
            self.type_, AnalysisQueueRequestCalculationBlockDosingConfigTypeType0
        ):
            type_ = self.type_.to_dict()
        else:
            type_ = self.type_.to_dict()

        frequency: dict[str, Any] | Unset
        if isinstance(self.frequency, Unset):
            frequency = UNSET
        elif isinstance(
            self.frequency,
            AnalysisQueueRequestCalculationBlockDosingConfigFrequencyType0,
        ):
            frequency = self.frequency.to_dict()
        else:
            frequency = self.frequency.to_dict()

        amount: dict[str, Any] | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        elif isinstance(
            self.amount, AnalysisQueueRequestCalculationBlockDosingConfigAmountType0
        ):
            amount = self.amount.to_dict()
        else:
            amount = self.amount.to_dict()

        time: dict[str, Any] | Unset
        if isinstance(self.time, Unset):
            time = UNSET
        elif isinstance(
            self.time, AnalysisQueueRequestCalculationBlockDosingConfigTimeType0
        ):
            time = self.time.to_dict()
        else:
            time = self.time.to_dict()

        units: dict[str, Any] | Unset
        if isinstance(self.units, Unset):
            units = UNSET
        elif isinstance(
            self.units, AnalysisQueueRequestCalculationBlockDosingConfigUnitsType0
        ):
            units = self.units.to_dict()
        else:
            units = self.units.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if type_ is not UNSET:
            field_dict["type"] = type_
        if frequency is not UNSET:
            field_dict["frequency"] = frequency
        if amount is not UNSET:
            field_dict["amount"] = amount
        if time is not UNSET:
            field_dict["time"] = time
        if units is not UNSET:
            field_dict["units"] = units

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.analysis_queue_request_calculation_block_dosing_config_amount_type_0 import (
            AnalysisQueueRequestCalculationBlockDosingConfigAmountType0,
        )
        from ..models.analysis_queue_request_calculation_block_dosing_config_amount_type_1 import (
            AnalysisQueueRequestCalculationBlockDosingConfigAmountType1,
        )
        from ..models.analysis_queue_request_calculation_block_dosing_config_frequency_type_0 import (
            AnalysisQueueRequestCalculationBlockDosingConfigFrequencyType0,
        )
        from ..models.analysis_queue_request_calculation_block_dosing_config_frequency_type_1 import (
            AnalysisQueueRequestCalculationBlockDosingConfigFrequencyType1,
        )
        from ..models.analysis_queue_request_calculation_block_dosing_config_time_type_0 import (
            AnalysisQueueRequestCalculationBlockDosingConfigTimeType0,
        )
        from ..models.analysis_queue_request_calculation_block_dosing_config_time_type_1 import (
            AnalysisQueueRequestCalculationBlockDosingConfigTimeType1,
        )
        from ..models.analysis_queue_request_calculation_block_dosing_config_type_type_0 import (
            AnalysisQueueRequestCalculationBlockDosingConfigTypeType0,
        )
        from ..models.analysis_queue_request_calculation_block_dosing_config_type_type_1 import (
            AnalysisQueueRequestCalculationBlockDosingConfigTypeType1,
        )
        from ..models.analysis_queue_request_calculation_block_dosing_config_units_type_0 import (
            AnalysisQueueRequestCalculationBlockDosingConfigUnitsType0,
        )
        from ..models.analysis_queue_request_calculation_block_dosing_config_units_type_1 import (
            AnalysisQueueRequestCalculationBlockDosingConfigUnitsType1,
        )

        d = dict(src_dict)

        def _parse_type_(
            data: object,
        ) -> (
            AnalysisQueueRequestCalculationBlockDosingConfigTypeType0
            | AnalysisQueueRequestCalculationBlockDosingConfigTypeType1
            | Unset
        ):
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                type_type_0 = (
                    AnalysisQueueRequestCalculationBlockDosingConfigTypeType0.from_dict(
                        data
                    )
                )

                return type_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            type_type_1 = (
                AnalysisQueueRequestCalculationBlockDosingConfigTypeType1.from_dict(
                    data
                )
            )

            return type_type_1

        type_ = _parse_type_(d.pop("type", UNSET))

        def _parse_frequency(
            data: object,
        ) -> (
            AnalysisQueueRequestCalculationBlockDosingConfigFrequencyType0
            | AnalysisQueueRequestCalculationBlockDosingConfigFrequencyType1
            | Unset
        ):
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                frequency_type_0 = AnalysisQueueRequestCalculationBlockDosingConfigFrequencyType0.from_dict(
                    data
                )

                return frequency_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            frequency_type_1 = AnalysisQueueRequestCalculationBlockDosingConfigFrequencyType1.from_dict(
                data
            )

            return frequency_type_1

        frequency = _parse_frequency(d.pop("frequency", UNSET))

        def _parse_amount(
            data: object,
        ) -> (
            AnalysisQueueRequestCalculationBlockDosingConfigAmountType0
            | AnalysisQueueRequestCalculationBlockDosingConfigAmountType1
            | Unset
        ):
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                amount_type_0 = AnalysisQueueRequestCalculationBlockDosingConfigAmountType0.from_dict(
                    data
                )

                return amount_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            amount_type_1 = (
                AnalysisQueueRequestCalculationBlockDosingConfigAmountType1.from_dict(
                    data
                )
            )

            return amount_type_1

        amount = _parse_amount(d.pop("amount", UNSET))

        def _parse_time(
            data: object,
        ) -> (
            AnalysisQueueRequestCalculationBlockDosingConfigTimeType0
            | AnalysisQueueRequestCalculationBlockDosingConfigTimeType1
            | Unset
        ):
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                time_type_0 = (
                    AnalysisQueueRequestCalculationBlockDosingConfigTimeType0.from_dict(
                        data
                    )
                )

                return time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            time_type_1 = (
                AnalysisQueueRequestCalculationBlockDosingConfigTimeType1.from_dict(
                    data
                )
            )

            return time_type_1

        time = _parse_time(d.pop("time", UNSET))

        def _parse_units(
            data: object,
        ) -> (
            AnalysisQueueRequestCalculationBlockDosingConfigUnitsType0
            | AnalysisQueueRequestCalculationBlockDosingConfigUnitsType1
            | Unset
        ):
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                units_type_0 = AnalysisQueueRequestCalculationBlockDosingConfigUnitsType0.from_dict(
                    data
                )

                return units_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            units_type_1 = (
                AnalysisQueueRequestCalculationBlockDosingConfigUnitsType1.from_dict(
                    data
                )
            )

            return units_type_1

        units = _parse_units(d.pop("units", UNSET))

        analysis_queue_request_calculation_block_dosing_config = cls(
            type_=type_,
            frequency=frequency,
            amount=amount,
            time=time,
            units=units,
        )

        analysis_queue_request_calculation_block_dosing_config.additional_properties = d
        return analysis_queue_request_calculation_block_dosing_config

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
