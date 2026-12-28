from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast


T = TypeVar("T", bound="BusBandTotals")


@_attrs_define
class BusBandTotals:
    """A bus route's totals for one time band, as in `BusTripMetricsEntry.time_bands`.

    Attributes:
        count: Trips delivered.
        n_traversals: Segment traversals measured.
        n_interpolated: Traversals whose times were interpolated.
        miles_covered: Total miles covered.
        total_time: Total trip time in seconds.
        total_dwell: Seconds spent around the stops in `n_dwell_stops`.
        n_dwell_stops: Stops with an observed dwell.

    """

    count: float
    n_traversals: float
    miles_covered: float
    total_time: float
    n_interpolated: float | None | Unset = UNSET
    total_dwell: float | None | Unset = UNSET
    n_dwell_stops: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        n_traversals = self.n_traversals

        miles_covered = self.miles_covered

        total_time = self.total_time

        n_interpolated: float | None | Unset
        if isinstance(self.n_interpolated, Unset):
            n_interpolated = UNSET
        else:
            n_interpolated = self.n_interpolated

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
                "count": count,
                "n_traversals": n_traversals,
                "miles_covered": miles_covered,
                "total_time": total_time,
            }
        )
        if n_interpolated is not UNSET:
            field_dict["n_interpolated"] = n_interpolated
        if total_dwell is not UNSET:
            field_dict["total_dwell"] = total_dwell
        if n_dwell_stops is not UNSET:
            field_dict["n_dwell_stops"] = n_dwell_stops

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        count = d.pop("count")

        n_traversals = d.pop("n_traversals")

        miles_covered = d.pop("miles_covered")

        total_time = d.pop("total_time")

        def _parse_n_interpolated(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        n_interpolated = _parse_n_interpolated(d.pop("n_interpolated", UNSET))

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

        bus_band_totals = cls(
            count=count,
            n_traversals=n_traversals,
            miles_covered=miles_covered,
            total_time=total_time,
            n_interpolated=n_interpolated,
            total_dwell=total_dwell,
            n_dwell_stops=n_dwell_stops,
        )

        bus_band_totals.additional_properties = d
        return bus_band_totals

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
