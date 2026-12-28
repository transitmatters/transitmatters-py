from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field


T = TypeVar("T", bound="BusStopRidershipParams")


@_attrs_define
class BusStopRidershipParams:
    """Parameters for the `/api/bus_stop_ridership` endpoint.

    Attributes:
        route_id: GTFS bus route ID.

    """

    route_id: str
    """ GTFS bus route ID, e.g. `28`, `34E` or `741` (SL1). Combined routes like `17/19` are one request per route.
    """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        route_id = self.route_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "route_id": route_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        route_id = d.pop("route_id")

        bus_stop_ridership_params = cls(
            route_id=route_id,
        )

        bus_stop_ridership_params.additional_properties = d
        return bus_stop_ridership_params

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
