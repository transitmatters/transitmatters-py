from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, TYPE_CHECKING

from attrs import define as _attrs_define
from attrs import field as _attrs_field


if TYPE_CHECKING:
    from ..models.station_ridership_entry_stations import StationRidershipEntryStations


T = TypeVar("T", bound="StationRidershipEntry")


@_attrs_define
class StationRidershipEntry:
    """Ridership at each gated station on a line for one week.

    Fare validations at a transfer station count riders for every line there.

    Attributes:
        date: Week start date (`YYYY-MM-DD`).
        stations: Average weekday (non-holiday) fare validations, keyed by parent stop ID (e.g. `place-pktrm`).

    """

    date: str
    stations: StationRidershipEntryStations
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        date = self.date

        stations = self.stations.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "date": date,
                "stations": stations,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.station_ridership_entry_stations import (
            StationRidershipEntryStations,
        )  # noqa: PLC0415

        d = dict(src_dict)
        date = d.pop("date")

        stations = StationRidershipEntryStations.from_dict(d.pop("stations"))

        station_ridership_entry = cls(
            date=date,
            stations=stations,
        )

        station_ridership_entry.additional_properties = d
        return station_ridership_entry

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
