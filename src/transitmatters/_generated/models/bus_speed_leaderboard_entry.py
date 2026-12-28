from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast


T = TypeVar("T", bound="BusSpeedLeaderboardEntry")


@_attrs_define
class BusSpeedLeaderboardEntry:
    """A bus route's totals over the date range. Speed in mph is `miles_covered / (total_time / 3600)`.

    `total_dwell`, `n_dwell_stops` and `n_days` are missing from leaderboards computed before they
    were added, such as the static sample data.

    The `headways_*` fields are as in `BusTripMetricsEntry`, summed over the days that have them, and
    omitted when none do.

    Routes with fleet data also have its stats for the range, each day weighted by `fleet_trips`:
    the fields below and per-propulsion shares named `fleet_mix_<type>` (e.g. `fleet_mix_hybrid`).
    These are omitted when unknown.

    Attributes:
        route: Route ID.
        count: Trips delivered.
        total_time: Total trip time in seconds, arrival to arrival, so including dwell.
        miles_covered: Total miles covered.
        n_traversals: Segment traversals measured.
        headways_under_50: Headways at most half the scheduled headway (bunched).
        headways_50_75: Headways over 50% and up to 75% of scheduled.
        headways_75_125: Headways over 75% and under 125% of scheduled.
        headways_125_150: Headways 125% up to 150% of scheduled.
        headways_over_150: Headways 150% of scheduled or more.
        scheduled_trips: Trips scheduled, on the days in the range from 2025-12-24.
        unobserved_trips: Scheduled trips with no observed stop, an estimate of trips dropped.
            Omitted with `scheduled_trips`.
        total_dwell: Seconds spent around the stops in `n_dwell_stops`. Its share of the route's
            time is `total_dwell / total_time`.
        n_dwell_stops: Stops with an observed dwell, leaving out each trip's first stop (layover).
            Average dwell per stop is `total_dwell / n_dwell_stops`.
        n_days: Days in the range with recorded speed data for the route.
        fleet_trips: Trips with a known vehicle.
        pct_battery_trips: Percentage of those trips run by battery-electric buses.
        avg_bus_age: Average bus age in years.

    """

    route: str
    count: float
    total_time: float
    miles_covered: float
    n_traversals: float
    headways_under_50: int | None | Unset = UNSET
    headways_50_75: int | None | Unset = UNSET
    headways_75_125: int | None | Unset = UNSET
    headways_125_150: int | None | Unset = UNSET
    headways_over_150: int | None | Unset = UNSET
    scheduled_trips: int | None | Unset = UNSET
    unobserved_trips: int | None | Unset = UNSET
    total_dwell: float | None | Unset = UNSET
    n_dwell_stops: float | None | Unset = UNSET
    n_days: int | None | Unset = UNSET
    fleet_trips: float | None | Unset = UNSET
    pct_battery_trips: float | None | Unset = UNSET
    avg_bus_age: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        route = self.route

        count = self.count

        total_time = self.total_time

        miles_covered = self.miles_covered

        n_traversals = self.n_traversals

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

        n_days: int | None | Unset
        if isinstance(self.n_days, Unset):
            n_days = UNSET
        else:
            n_days = self.n_days

        fleet_trips: float | None | Unset
        if isinstance(self.fleet_trips, Unset):
            fleet_trips = UNSET
        else:
            fleet_trips = self.fleet_trips

        pct_battery_trips: float | None | Unset
        if isinstance(self.pct_battery_trips, Unset):
            pct_battery_trips = UNSET
        else:
            pct_battery_trips = self.pct_battery_trips

        avg_bus_age: float | None | Unset
        if isinstance(self.avg_bus_age, Unset):
            avg_bus_age = UNSET
        else:
            avg_bus_age = self.avg_bus_age

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "route": route,
                "count": count,
                "total_time": total_time,
                "miles_covered": miles_covered,
                "n_traversals": n_traversals,
            }
        )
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
        if n_days is not UNSET:
            field_dict["n_days"] = n_days
        if fleet_trips is not UNSET:
            field_dict["fleet_trips"] = fleet_trips
        if pct_battery_trips is not UNSET:
            field_dict["pct_battery_trips"] = pct_battery_trips
        if avg_bus_age is not UNSET:
            field_dict["avg_bus_age"] = avg_bus_age

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        route = d.pop("route")

        count = d.pop("count")

        total_time = d.pop("total_time")

        miles_covered = d.pop("miles_covered")

        n_traversals = d.pop("n_traversals")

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

        def _parse_n_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        n_days = _parse_n_days(d.pop("n_days", UNSET))

        def _parse_fleet_trips(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        fleet_trips = _parse_fleet_trips(d.pop("fleet_trips", UNSET))

        def _parse_pct_battery_trips(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        pct_battery_trips = _parse_pct_battery_trips(d.pop("pct_battery_trips", UNSET))

        def _parse_avg_bus_age(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        avg_bus_age = _parse_avg_bus_age(d.pop("avg_bus_age", UNSET))

        bus_speed_leaderboard_entry = cls(
            route=route,
            count=count,
            total_time=total_time,
            miles_covered=miles_covered,
            n_traversals=n_traversals,
            headways_under_50=headways_under_50,
            headways_50_75=headways_50_75,
            headways_75_125=headways_75_125,
            headways_125_150=headways_125_150,
            headways_over_150=headways_over_150,
            scheduled_trips=scheduled_trips,
            unobserved_trips=unobserved_trips,
            total_dwell=total_dwell,
            n_dwell_stops=n_dwell_stops,
            n_days=n_days,
            fleet_trips=fleet_trips,
            pct_battery_trips=pct_battery_trips,
            avg_bus_age=avg_bus_age,
        )

        bus_speed_leaderboard_entry.additional_properties = d
        return bus_speed_leaderboard_entry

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
