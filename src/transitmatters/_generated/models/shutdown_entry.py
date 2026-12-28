from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, TYPE_CHECKING

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
    from ..models.shutdown_period import ShutdownPeriod


T = TypeVar("T", bound="ShutdownEntry")


@_attrs_define
class ShutdownEntry:
    """A shuttle, suspension, or station closure alert that ran at least 3 hours.

    Attributes:
        line: Line as requested (e.g. `Red`, `Green`, `CR-Worcester`).
        alert_id: MBTA alert ID.
        effect: Alert effect: `SHUTTLE`, `SUSPENSION`, or `STATION_CLOSURE`.
        cause: Alert cause (e.g. `MAINTENANCE`, `CONSTRUCTION`), if given.
        header: Alert header text.
        stops: Stop and station IDs the alert lists on this line.
        periods: When the shutdown was in effect, in order.
        first_start: Service date of the first period's start (`YYYY-MM-DD`).
        last_end: Service date of the last period's end (`YYYY-MM-DD`).

    """

    line: str
    alert_id: str
    effect: str
    header: str
    stops: list[str]
    periods: list[ShutdownPeriod]
    first_start: str
    last_end: str
    cause: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        line = self.line

        alert_id = self.alert_id

        effect = self.effect

        header = self.header

        stops = self.stops

        periods = []
        for periods_item_data in self.periods:
            periods_item = periods_item_data.to_dict()
            periods.append(periods_item)

        first_start = self.first_start

        last_end = self.last_end

        cause: None | str | Unset
        if isinstance(self.cause, Unset):
            cause = UNSET
        else:
            cause = self.cause

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "line": line,
                "alert_id": alert_id,
                "effect": effect,
                "header": header,
                "stops": stops,
                "periods": periods,
                "first_start": first_start,
                "last_end": last_end,
            }
        )
        if cause is not UNSET:
            field_dict["cause"] = cause

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.shutdown_period import ShutdownPeriod  # noqa: PLC0415

        d = dict(src_dict)
        line = d.pop("line")

        alert_id = d.pop("alert_id")

        effect = d.pop("effect")

        header = d.pop("header")

        stops = cast(list[str], d.pop("stops"))

        periods = []
        _periods = d.pop("periods")
        for periods_item_data in _periods:
            periods_item = ShutdownPeriod.from_dict(periods_item_data)

            periods.append(periods_item)

        first_start = d.pop("first_start")

        last_end = d.pop("last_end")

        def _parse_cause(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cause = _parse_cause(d.pop("cause", UNSET))

        shutdown_entry = cls(
            line=line,
            alert_id=alert_id,
            effect=effect,
            header=header,
            stops=stops,
            periods=periods,
            first_start=first_start,
            last_end=last_end,
            cause=cause,
        )

        shutdown_entry.additional_properties = d
        return shutdown_entry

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
