from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, TYPE_CHECKING

from attrs import define as _attrs_define
from attrs import field as _attrs_field


if TYPE_CHECKING:
    from ..models.excess_trip_time_entry_bydirection import (
        ExcessTripTimeEntryBydirection,
    )
    from ..models.excess_trip_time_periods import ExcessTripTimePeriods


T = TypeVar("T", bound="ExcessTripTimeEntry")


@_attrs_define
class ExcessTripTimeEntry:
    """Excess trip time sums for one day, week, or month.

    Attributes:
        date: Day, Monday of the week, or first day of the month (`YYYY-MM-DD`).
        days: Service days with data in the period.
        byDirection: The same sums, and per-period sums, per GTFS direction ID (`"0"`, `"1"`).

    """

    riders: float
    wait_time: float
    travel_time: float
    baseline_trip_time: float
    baseline_wait_time: float
    baseline_travel_time: float
    within_five_min: float
    within_twenty_min: float
    within_twenty_pct: float
    within_thirty_pct: float
    by_period: ExcessTripTimePeriods
    """ Excess trip time sums per service period, as the MBTA's Service Delivery Policy defines them.

    Attributes:
        amPeak: Weekdays 7–9am.
        pmPeak: Weekdays 4–6:30pm.
        offPeak: Every other time, and all weekend and holiday service. """
    date: str
    days: int
    by_direction: ExcessTripTimeEntryBydirection
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        riders = self.riders

        wait_time = self.wait_time

        travel_time = self.travel_time

        baseline_trip_time = self.baseline_trip_time

        baseline_wait_time = self.baseline_wait_time

        baseline_travel_time = self.baseline_travel_time

        within_five_min = self.within_five_min

        within_twenty_min = self.within_twenty_min

        within_twenty_pct = self.within_twenty_pct

        within_thirty_pct = self.within_thirty_pct

        by_period = self.by_period.to_dict()

        date = self.date

        days = self.days

        by_direction = self.by_direction.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "riders": riders,
                "waitTime": wait_time,
                "travelTime": travel_time,
                "baselineTripTime": baseline_trip_time,
                "baselineWaitTime": baseline_wait_time,
                "baselineTravelTime": baseline_travel_time,
                "withinFiveMin": within_five_min,
                "withinTwentyMin": within_twenty_min,
                "withinTwentyPct": within_twenty_pct,
                "withinThirtyPct": within_thirty_pct,
                "byPeriod": by_period,
                "date": date,
                "days": days,
                "byDirection": by_direction,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.excess_trip_time_entry_bydirection import (
            ExcessTripTimeEntryBydirection,
        )  # noqa: PLC0415
        from ..models.excess_trip_time_periods import ExcessTripTimePeriods  # noqa: PLC0415

        d = dict(src_dict)
        riders = d.pop("riders")

        wait_time = d.pop("waitTime")

        travel_time = d.pop("travelTime")

        baseline_trip_time = d.pop("baselineTripTime")

        baseline_wait_time = d.pop("baselineWaitTime")

        baseline_travel_time = d.pop("baselineTravelTime")

        within_five_min = d.pop("withinFiveMin")

        within_twenty_min = d.pop("withinTwentyMin")

        within_twenty_pct = d.pop("withinTwentyPct")

        within_thirty_pct = d.pop("withinThirtyPct")

        by_period = ExcessTripTimePeriods.from_dict(d.pop("byPeriod"))

        date = d.pop("date")

        days = d.pop("days")

        by_direction = ExcessTripTimeEntryBydirection.from_dict(d.pop("byDirection"))

        excess_trip_time_entry = cls(
            riders=riders,
            wait_time=wait_time,
            travel_time=travel_time,
            baseline_trip_time=baseline_trip_time,
            baseline_wait_time=baseline_wait_time,
            baseline_travel_time=baseline_travel_time,
            within_five_min=within_five_min,
            within_twenty_min=within_twenty_min,
            within_twenty_pct=within_twenty_pct,
            within_thirty_pct=within_thirty_pct,
            by_period=by_period,
            date=date,
            days=days,
            by_direction=by_direction,
        )

        excess_trip_time_entry.additional_properties = d
        return excess_trip_time_entry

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
