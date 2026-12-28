from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field


T = TypeVar("T", bound="BusStopRidershipStop")


@_attrs_define
class BusStopRidershipStop:
    """Average weekday riders at one stop in one direction.

    Attributes:
        stop_id: GTFS stop ID. Each side of the street has its own.
        boardings: Average weekday riders getting on here.
        alightings: Average weekday riders getting off here.

    """

    stop_id: str
    boardings: float
    alightings: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        stop_id = self.stop_id

        boardings = self.boardings

        alightings = self.alightings

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "stop_id": stop_id,
                "boardings": boardings,
                "alightings": alightings,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        stop_id = d.pop("stop_id")

        boardings = d.pop("boardings")

        alightings = d.pop("alightings")

        bus_stop_ridership_stop = cls(
            stop_id=stop_id,
            boardings=boardings,
            alightings=alightings,
        )

        bus_stop_ridership_stop.additional_properties = d
        return bus_stop_ridership_stop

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
