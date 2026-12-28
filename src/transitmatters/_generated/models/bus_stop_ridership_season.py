from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, TYPE_CHECKING

from attrs import define as _attrs_define
from attrs import field as _attrs_field


if TYPE_CHECKING:
    from ..models.bus_stop_ridership_direction import BusStopRidershipDirection


T = TypeVar("T", bound="BusStopRidershipSeason")


@_attrs_define
class BusStopRidershipSeason:
    """A route's ridership by stop in one season.

    Attributes:
        season: The season, e.g. `Fall 2025`.
        directions: Each direction the route ran.

    """

    season: str
    directions: list[BusStopRidershipDirection]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        season = self.season

        directions = []
        for directions_item_data in self.directions:
            directions_item = directions_item_data.to_dict()
            directions.append(directions_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "season": season,
                "directions": directions,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bus_stop_ridership_direction import BusStopRidershipDirection  # noqa: PLC0415

        d = dict(src_dict)
        season = d.pop("season")

        directions = []
        _directions = d.pop("directions")
        for directions_item_data in _directions:
            directions_item = BusStopRidershipDirection.from_dict(directions_item_data)

            directions.append(directions_item)

        bus_stop_ridership_season = cls(
            season=season,
            directions=directions,
        )

        bus_stop_ridership_season.additional_properties = d
        return bus_stop_ridership_season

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
