from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, TYPE_CHECKING

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
    from ..models.bus_trip_metrics_entry_time_bands import BusTripMetricsEntryTimeBands


T = TypeVar("T", bound="BusTripMetricsEntry")


@_attrs_define
class BusTripMetricsEntry:
    """Delivered trip metrics for a bus route (or group of routes) over one day, week or month.

    Entries can also have `pct_<type>_trips` fields and per-propulsion shares named
    `fleet_mix_<type>` (e.g. `fleet_mix_hybrid`), omitted when unknown.

    The `headways_*` fields count headways at mid-route timepoints by their ratio to the scheduled
    headway, in the same buckets as `/api/reliability`. They're counted from 2025-12-24 and for the
    whole day only, so they're omitted before then and when a `time_band` is requested.

    Attributes:
        date: Day, Monday of the week, or first day of the month (`YYYY-MM-DD`).
        route: Route ID, or the comma-separated group that was requested.
        count: Trips delivered.
        total_time: Total trip time in seconds, arrival to arrival, so including dwell.
        miles_covered: Total miles covered.
        n_traversals: Segment traversals measured.
        headways_under_50: Headways at most half the scheduled headway (bunched).
        headways_50_75: Headways over 50% and up to 75% of scheduled.
        headways_75_125: Headways over 75% and under 125% of scheduled.
        headways_125_150: Headways 125% up to 150% of scheduled.
        headways_over_150: Headways 150% of scheduled or more.
        scheduled_trips: Trips scheduled. From 2025-12-24, and omitted when a `time_band` is set.
        unobserved_trips: Scheduled trips with no observed stop, an estimate of trips dropped.
            Omitted with `scheduled_trips`.
        total_dwell: Seconds spent around the stops in `n_dwell_stops`. Missing from daily rows
            written before the pipeline recorded dwell.
        n_dwell_stops: Stops with an observed dwell, leaving out each trip's first stop (layover).
            Average dwell per stop is `total_dwell / n_dwell_stops`.
        n_interpolated: Traversals whose times were interpolated.
        median_speed_mph: Median traversal speed. Daily, whole-day entries only.
        mean_speed_mph: Mean traversal speed. Daily, whole-day entries only.
        day_type: `business_day` or `weekend_or_holiday`, on daily entries.
        fleet_trips: Trips with a known vehicle. Omitted when unknown.
        avg_bus_age: Average bus age in years. Omitted when unknown.
        pct_battery_trips: Percentage of trips run by battery buses. Omitted when unknown.
        time_bands: The same totals by departure window, keyed by time band (`am_peak`, ...).
            Absent before 2025-12-24 and when a `time_band` is requested.

    """

    date: str
    route: str
    count: float
    total_time: float
    miles_covered: float
    n_traversals: float
    n_interpolated: float | None | Unset = UNSET
    median_speed_mph: float | None | Unset = UNSET
    mean_speed_mph: float | None | Unset = UNSET
    day_type: None | str | Unset = UNSET
    fleet_trips: float | None | Unset = UNSET
    avg_bus_age: float | None | Unset = UNSET
    pct_battery_trips: float | None | Unset = UNSET
    time_bands: BusTripMetricsEntryTimeBands | None | Unset = UNSET
    headways_under_50: int | None | Unset = UNSET
    headways_50_75: int | None | Unset = UNSET
    headways_75_125: int | None | Unset = UNSET
    headways_125_150: int | None | Unset = UNSET
    headways_over_150: int | None | Unset = UNSET
    scheduled_trips: int | None | Unset = UNSET
    unobserved_trips: int | None | Unset = UNSET
    total_dwell: float | None | Unset = UNSET
    n_dwell_stops: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.bus_trip_metrics_entry_time_bands import (
            BusTripMetricsEntryTimeBands,
        )  # noqa: PLC0415

        date = self.date

        route = self.route

        count = self.count

        total_time = self.total_time

        miles_covered = self.miles_covered

        n_traversals = self.n_traversals

        n_interpolated: float | None | Unset
        if isinstance(self.n_interpolated, Unset):
            n_interpolated = UNSET
        else:
            n_interpolated = self.n_interpolated

        median_speed_mph: float | None | Unset
        if isinstance(self.median_speed_mph, Unset):
            median_speed_mph = UNSET
        else:
            median_speed_mph = self.median_speed_mph

        mean_speed_mph: float | None | Unset
        if isinstance(self.mean_speed_mph, Unset):
            mean_speed_mph = UNSET
        else:
            mean_speed_mph = self.mean_speed_mph

        day_type: None | str | Unset
        if isinstance(self.day_type, Unset):
            day_type = UNSET
        else:
            day_type = self.day_type

        fleet_trips: float | None | Unset
        if isinstance(self.fleet_trips, Unset):
            fleet_trips = UNSET
        else:
            fleet_trips = self.fleet_trips

        avg_bus_age: float | None | Unset
        if isinstance(self.avg_bus_age, Unset):
            avg_bus_age = UNSET
        else:
            avg_bus_age = self.avg_bus_age

        pct_battery_trips: float | None | Unset
        if isinstance(self.pct_battery_trips, Unset):
            pct_battery_trips = UNSET
        else:
            pct_battery_trips = self.pct_battery_trips

        time_bands: dict[str, Any] | None | Unset
        if isinstance(self.time_bands, Unset):
            time_bands = UNSET
        elif isinstance(self.time_bands, BusTripMetricsEntryTimeBands):
            time_bands = self.time_bands.to_dict()
        else:
            time_bands = self.time_bands

        headways_under_50: int | None | Unset
        if isinstance(self.headways_under_50, Unset):
            headways_under_50 = UNSET
        else:
            headways_under_50 = self.headways_under_50

        headways_50_75: int | None | Unset
        if isinstance(self.headways_50_75, Unset):
            headways_50_75 = UNSET
        else:
            headways_50_75 = self.headways_50_75

        headways_75_125: int | None | Unset
        if isinstance(self.headways_75_125, Unset):
            headways_75_125 = UNSET
        else:
            headways_75_125 = self.headways_75_125

        headways_125_150: int | None | Unset
        if isinstance(self.headways_125_150, Unset):
            headways_125_150 = UNSET
        else:
            headways_125_150 = self.headways_125_150

        headways_over_150: int | None | Unset
        if isinstance(self.headways_over_150, Unset):
            headways_over_150 = UNSET
        else:
            headways_over_150 = self.headways_over_150

        scheduled_trips: int | None | Unset
        if isinstance(self.scheduled_trips, Unset):
            scheduled_trips = UNSET
        else:
            scheduled_trips = self.scheduled_trips

        unobserved_trips: int | None | Unset
        if isinstance(self.unobserved_trips, Unset):
            unobserved_trips = UNSET
        else:
            unobserved_trips = self.unobserved_trips

        total_dwell: float | None | Unset
        if isinstance(self.total_dwell, Unset):
            total_dwell = UNSET
        else:
            total_dwell = self.total_dwell

        n_dwell_stops: float | None | Unset
        if isinstance(self.n_dwell_stops, Unset):
            n_dwell_stops = UNSET
        else:
            n_dwell_stops = self.n_dwell_stops

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "date": date,
                "route": route,
                "count": count,
                "total_time": total_time,
                "miles_covered": miles_covered,
                "n_traversals": n_traversals,
            }
        )
        if n_interpolated is not UNSET:
            field_dict["n_interpolated"] = n_interpolated
        if median_speed_mph is not UNSET:
            field_dict["median_speed_mph"] = median_speed_mph
        if mean_speed_mph is not UNSET:
            field_dict["mean_speed_mph"] = mean_speed_mph
        if day_type is not UNSET:
            field_dict["day_type"] = day_type
        if fleet_trips is not UNSET:
            field_dict["fleet_trips"] = fleet_trips
        if avg_bus_age is not UNSET:
            field_dict["avg_bus_age"] = avg_bus_age
        if pct_battery_trips is not UNSET:
            field_dict["pct_battery_trips"] = pct_battery_trips
        if time_bands is not UNSET:
            field_dict["time_bands"] = time_bands
        if headways_under_50 is not UNSET:
            field_dict["headways_under_50"] = headways_under_50
        if headways_50_75 is not UNSET:
            field_dict["headways_50_75"] = headways_50_75
        if headways_75_125 is not UNSET:
            field_dict["headways_75_125"] = headways_75_125
        if headways_125_150 is not UNSET:
            field_dict["headways_125_150"] = headways_125_150
        if headways_over_150 is not UNSET:
            field_dict["headways_over_150"] = headways_over_150
        if scheduled_trips is not UNSET:
            field_dict["scheduled_trips"] = scheduled_trips
        if unobserved_trips is not UNSET:
            field_dict["unobserved_trips"] = unobserved_trips
        if total_dwell is not UNSET:
            field_dict["total_dwell"] = total_dwell
        if n_dwell_stops is not UNSET:
            field_dict["n_dwell_stops"] = n_dwell_stops

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bus_trip_metrics_entry_time_bands import (
            BusTripMetricsEntryTimeBands,
        )  # noqa: PLC0415

        d = dict(src_dict)
        date = d.pop("date")

        route = d.pop("route")

        count = d.pop("count")

        total_time = d.pop("total_time")

        miles_covered = d.pop("miles_covered")

        n_traversals = d.pop("n_traversals")

        def _parse_n_interpolated(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        n_interpolated = _parse_n_interpolated(d.pop("n_interpolated", UNSET))

        def _parse_median_speed_mph(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        median_speed_mph = _parse_median_speed_mph(d.pop("median_speed_mph", UNSET))

        def _parse_mean_speed_mph(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        mean_speed_mph = _parse_mean_speed_mph(d.pop("mean_speed_mph", UNSET))

        def _parse_day_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        day_type = _parse_day_type(d.pop("day_type", UNSET))

        def _parse_fleet_trips(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        fleet_trips = _parse_fleet_trips(d.pop("fleet_trips", UNSET))

        def _parse_avg_bus_age(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        avg_bus_age = _parse_avg_bus_age(d.pop("avg_bus_age", UNSET))

        def _parse_pct_battery_trips(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        pct_battery_trips = _parse_pct_battery_trips(d.pop("pct_battery_trips", UNSET))

        def _parse_time_bands(
            data: object,
        ) -> BusTripMetricsEntryTimeBands | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                time_bands_type_0 = BusTripMetricsEntryTimeBands.from_dict(data)

                return time_bands_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BusTripMetricsEntryTimeBands | None | Unset, data)

        time_bands = _parse_time_bands(d.pop("time_bands", UNSET))

        def _parse_headways_under_50(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        headways_under_50 = _parse_headways_under_50(d.pop("headways_under_50", UNSET))

        def _parse_headways_50_75(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        headways_50_75 = _parse_headways_50_75(d.pop("headways_50_75", UNSET))

        def _parse_headways_75_125(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        headways_75_125 = _parse_headways_75_125(d.pop("headways_75_125", UNSET))

        def _parse_headways_125_150(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        headways_125_150 = _parse_headways_125_150(d.pop("headways_125_150", UNSET))

        def _parse_headways_over_150(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        headways_over_150 = _parse_headways_over_150(d.pop("headways_over_150", UNSET))

        def _parse_scheduled_trips(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        scheduled_trips = _parse_scheduled_trips(d.pop("scheduled_trips", UNSET))

        def _parse_unobserved_trips(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        unobserved_trips = _parse_unobserved_trips(d.pop("unobserved_trips", UNSET))

        def _parse_total_dwell(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_dwell = _parse_total_dwell(d.pop("total_dwell", UNSET))

        def _parse_n_dwell_stops(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        n_dwell_stops = _parse_n_dwell_stops(d.pop("n_dwell_stops", UNSET))

        bus_trip_metrics_entry = cls(
            date=date,
            route=route,
            count=count,
            total_time=total_time,
            miles_covered=miles_covered,
            n_traversals=n_traversals,
            n_interpolated=n_interpolated,
            median_speed_mph=median_speed_mph,
            mean_speed_mph=mean_speed_mph,
            day_type=day_type,
            fleet_trips=fleet_trips,
            avg_bus_age=avg_bus_age,
            pct_battery_trips=pct_battery_trips,
            time_bands=time_bands,
            headways_under_50=headways_under_50,
            headways_50_75=headways_50_75,
            headways_75_125=headways_75_125,
            headways_125_150=headways_125_150,
            headways_over_150=headways_over_150,
            scheduled_trips=scheduled_trips,
            unobserved_trips=unobserved_trips,
            total_dwell=total_dwell,
            n_dwell_stops=n_dwell_stops,
        )

        bus_trip_metrics_entry.additional_properties = d
        return bus_trip_metrics_entry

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
