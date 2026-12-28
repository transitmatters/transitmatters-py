from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, TYPE_CHECKING

from attrs import define as _attrs_define
from attrs import field as _attrs_field


if TYPE_CHECKING:
    from ..models.bus_stop_ridership_stop import BusStopRidershipStop


T = TypeVar("T", bound="BusStopRidershipDirection")


@_attrs_define
class BusStopRidershipDirection:
    """One direction of a route in one season.

    Attributes:
        direction_id: GTFS direction: `0` (outbound) or `1` (inbound).
        stops: Every stop the direction served that season, in order along the route. Stops that only some trips
            serve, like a short turn or deviation, sit among the stops around them.

    """

    direction_id: int
    stops: list[BusStopRidershipStop]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        direction_id = self.direction_id

        stops = []
        for stops_item_data in self.stops:
            stops_item = stops_item_data.to_dict()
            stops.append(stops_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "direction_id": direction_id,
                "stops": stops,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bus_stop_ridership_stop import BusStopRidershipStop  # noqa: PLC0415

        d = dict(src_dict)
        direction_id = d.pop("direction_id")

        stops = []
        _stops = d.pop("stops")
        for stops_item_data in _stops:
            stops_item = BusStopRidershipStop.from_dict(stops_item_data)

            stops.append(stops_item)

        bus_stop_ridership_direction = cls(
            direction_id=direction_id,
            stops=stops,
        )

        bus_stop_ridership_direction.additional_properties = d
        return bus_stop_ridership_direction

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
