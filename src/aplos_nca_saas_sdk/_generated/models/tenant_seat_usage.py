from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="TenantSeatUsage")


@_attrs_define
class TenantSeatUsage:
    """Seat usage for a tenant. `seatsAvailable` is null when the plan is unlimited (`unlimited` true / `seatsTotal` 0).
    Only active, seat-consuming users count toward `seatsUsed`.

        Attributes:
            seats_used (int): Count of active, seat-consuming users.
            seats_total (int): Subscription seat ceiling (maxSeats); 0 when unlimited.
            unlimited (bool): True when the plan has no seat ceiling.
            seats_available (int | None | Unset): Remaining seats (seatsTotal - seatsUsed), or null when unlimited.
    """

    seats_used: int
    seats_total: int
    unlimited: bool
    seats_available: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        seats_used = self.seats_used

        seats_total = self.seats_total

        unlimited = self.unlimited

        seats_available: int | None | Unset
        if isinstance(self.seats_available, Unset):
            seats_available = UNSET
        else:
            seats_available = self.seats_available

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "seatsUsed": seats_used,
                "seatsTotal": seats_total,
                "unlimited": unlimited,
            }
        )
        if seats_available is not UNSET:
            field_dict["seatsAvailable"] = seats_available

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        seats_used = d.pop("seatsUsed")

        seats_total = d.pop("seatsTotal")

        unlimited = d.pop("unlimited")

        def _parse_seats_available(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        seats_available = _parse_seats_available(d.pop("seatsAvailable", UNSET))

        tenant_seat_usage = cls(
            seats_used=seats_used,
            seats_total=seats_total,
            unlimited=unlimited,
            seats_available=seats_available,
        )

        return tenant_seat_usage
