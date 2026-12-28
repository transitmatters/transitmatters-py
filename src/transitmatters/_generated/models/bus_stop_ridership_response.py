from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, TYPE_CHECKING

from attrs import define as _attrs_define
from attrs import field as _attrs_field


if TYPE_CHECKING:
    from ..models.bus_stop_ridership_response_stop_names import (
        BusStopRidershipResponseStopNames,
    )
    from ..models.bus_stop_ridership_season import BusStopRidershipSeason


T = TypeVar("T", bound="BusStopRidershipResponse")


@_attrs_define
class BusStopRidershipResponse:
    """Response for `/api/bus_stop_ridership`: average weekday boardings and alightings at each stop of a bus route.

    From the MBTA's seasonal per-trip ridership counts, published about once a year. It doesn't follow a date range.

    Attributes:
        route_id: GTFS bus route ID.
        seasons: Each fall season the MBTA has counted the route in, oldest first. Empty if the route isn't covered.
        stop_names: Names of the stops in `seasons`, keyed by GTFS stop ID.

    """

    route_id: str
    seasons: list[BusStopRidershipSeason]
    stop_names: BusStopRidershipResponseStopNames
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        route_id = self.route_id

        seasons = []
        for seasons_item_data in self.seasons:
            seasons_item = seasons_item_data.to_dict()
            seasons.append(seasons_item)

        stop_names = self.stop_names.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "route_id": route_id,
                "seasons": seasons,
                "stop_names": stop_names,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bus_stop_ridership_response_stop_names import (
            BusStopRidershipResponseStopNames,
        )  # noqa: PLC0415
        from ..models.bus_stop_ridership_season import BusStopRidershipSeason  # noqa: PLC0415

        d = dict(src_dict)
        route_id = d.pop("route_id")

        seasons = []
        _seasons = d.pop("seasons")
        for seasons_item_data in _seasons:
            seasons_item = BusStopRidershipSeason.from_dict(seasons_item_data)

            seasons.append(seasons_item)

        stop_names = BusStopRidershipResponseStopNames.from_dict(d.pop("stop_names"))

        bus_stop_ridership_response = cls(
            route_id=route_id,
            seasons=seasons,
            stop_names=stop_names,
        )

        bus_stop_ridership_response.additional_properties = d
        return bus_stop_ridership_response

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
