from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast


T = TypeVar("T", bound="LiveAlertsParams")


@_attrs_define
class LiveAlertsParams:
    """Query parameters for `/api/alerts`.

    Each is passed to the MBTA v3 API as a `filter[...]`, so a list is one comma-separated value.

    Attributes:
        route: Comma-separated route IDs.
        route_type: Comma-separated GTFS route types.
        activity: Comma-separated rider activities an alert affects.
        stop: Comma-separated stop IDs.

    """

    route: None | str | Unset = UNSET
    """ Comma-separated MBTA route IDs (e.g. `Red`, `CR-Fairmount` or `1,66`). """
    route_type: None | str | Unset = UNSET
    """ Comma-separated GTFS route types: `0` light rail, `1` subway, `2` commuter rail, `3` bus, `4` ferry. """
    activity: None | str | Unset = UNSET
    """ Comma-separated rider activities an alert affects (e.g. `BOARD,EXIT,RIDE` or `USING_WHEELCHAIR`). """
    stop: None | str | Unset = UNSET
    """ Comma-separated MBTA stop IDs. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        route: None | str | Unset
        if isinstance(self.route, Unset):
            route = UNSET
        else:
            route = self.route

        route_type: None | str | Unset
        if isinstance(self.route_type, Unset):
            route_type = UNSET
        else:
            route_type = self.route_type

        activity: None | str | Unset
        if isinstance(self.activity, Unset):
            activity = UNSET
        else:
            activity = self.activity

        stop: None | str | Unset
        if isinstance(self.stop, Unset):
            stop = UNSET
        else:
            stop = self.stop

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if route is not UNSET:
            field_dict["route"] = route
        if route_type is not UNSET:
            field_dict["route_type"] = route_type
        if activity is not UNSET:
            field_dict["activity"] = activity
        if stop is not UNSET:
            field_dict["stop"] = stop

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_route(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        route = _parse_route(d.pop("route", UNSET))

        def _parse_route_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        route_type = _parse_route_type(d.pop("route_type", UNSET))

        def _parse_activity(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        activity = _parse_activity(d.pop("activity", UNSET))

        def _parse_stop(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stop = _parse_stop(d.pop("stop", UNSET))

        live_alerts_params = cls(
            route=route,
            route_type=route_type,
            activity=activity,
            stop=stop,
        )

        live_alerts_params.additional_properties = d
        return live_alerts_params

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
