from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, TYPE_CHECKING

from attrs import define as _attrs_define
from attrs import field as _attrs_field


if TYPE_CHECKING:
    from ..models.excess_trip_time_sums import ExcessTripTimeSums


T = TypeVar("T", bound="ExcessTripTimePeriods")


@_attrs_define
class ExcessTripTimePeriods:
    """Excess trip time sums per service period, as the MBTA's Service Delivery Policy defines them.

    Attributes:
        amPeak: Weekdays 7–9am.
        pmPeak: Weekdays 4–6:30pm.
        offPeak: Every other time, and all weekend and holiday service.

    """

    am_peak: ExcessTripTimeSums
    """ Riders and their passenger-weighted trip times, summed over a period (and a direction or service
    period, when nested). Divide minutes by `riders` for per-rider averages. Excess trip time is
    `waitTime + travelTime - baselineTripTime`.

    Attributes:
        riders: Estimated riders, from fare taps.
        waitTime: Total minutes riders waited for a train (each train's headway halved).
        travelTime: Total minutes riders spent on board, including dwells.
        baselineTripTime: Total baseline trip (wait plus travel) minutes, as the MBTA measures it.
        baselineWaitTime: Total baseline wait minutes, from the best schedule for the fleet.
        baselineTravelTime: Total baseline travel minutes, from the fastest monthly median since 2021.
        withinFiveMin: Riders whose trip took at most 5 minutes longer than the baseline.
        withinTwentyMin: Riders whose trip took at most 20 minutes longer than the baseline.
        withinTwentyPct: Riders whose trip took at most 20% longer than the baseline.
        withinThirtyPct: Riders whose trip took at most 30% longer than the baseline. """
    pm_peak: ExcessTripTimeSums
    """ Riders and their passenger-weighted trip times, summed over a period (and a direction or service
    period, when nested). Divide minutes by `riders` for per-rider averages. Excess trip time is
    `waitTime + travelTime - baselineTripTime`.

    Attributes:
        riders: Estimated riders, from fare taps.
        waitTime: Total minutes riders waited for a train (each train's headway halved).
        travelTime: Total minutes riders spent on board, including dwells.
        baselineTripTime: Total baseline trip (wait plus travel) minutes, as the MBTA measures it.
        baselineWaitTime: Total baseline wait minutes, from the best schedule for the fleet.
        baselineTravelTime: Total baseline travel minutes, from the fastest monthly median since 2021.
        withinFiveMin: Riders whose trip took at most 5 minutes longer than the baseline.
        withinTwentyMin: Riders whose trip took at most 20 minutes longer than the baseline.
        withinTwentyPct: Riders whose trip took at most 20% longer than the baseline.
        withinThirtyPct: Riders whose trip took at most 30% longer than the baseline. """
    off_peak: ExcessTripTimeSums
    """ Riders and their passenger-weighted trip times, summed over a period (and a direction or service
    period, when nested). Divide minutes by `riders` for per-rider averages. Excess trip time is
    `waitTime + travelTime - baselineTripTime`.

    Attributes:
        riders: Estimated riders, from fare taps.
        waitTime: Total minutes riders waited for a train (each train's headway halved).
        travelTime: Total minutes riders spent on board, including dwells.
        baselineTripTime: Total baseline trip (wait plus travel) minutes, as the MBTA measures it.
        baselineWaitTime: Total baseline wait minutes, from the best schedule for the fleet.
        baselineTravelTime: Total baseline travel minutes, from the fastest monthly median since 2021.
        withinFiveMin: Riders whose trip took at most 5 minutes longer than the baseline.
        withinTwentyMin: Riders whose trip took at most 20 minutes longer than the baseline.
        withinTwentyPct: Riders whose trip took at most 20% longer than the baseline.
        withinThirtyPct: Riders whose trip took at most 30% longer than the baseline. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        am_peak = self.am_peak.to_dict()

        pm_peak = self.pm_peak.to_dict()

        off_peak = self.off_peak.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amPeak": am_peak,
                "pmPeak": pm_peak,
                "offPeak": off_peak,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.excess_trip_time_sums import ExcessTripTimeSums  # noqa: PLC0415

        d = dict(src_dict)
        am_peak = ExcessTripTimeSums.from_dict(d.pop("amPeak"))

        pm_peak = ExcessTripTimeSums.from_dict(d.pop("pmPeak"))

        off_peak = ExcessTripTimeSums.from_dict(d.pop("offPeak"))

        excess_trip_time_periods = cls(
            am_peak=am_peak,
            pm_peak=pm_peak,
            off_peak=off_peak,
        )

        excess_trip_time_periods.additional_properties = d
        return excess_trip_time_periods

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
