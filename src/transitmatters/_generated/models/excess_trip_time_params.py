from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field


from ..models.excess_trip_time_params_agg import ExcessTripTimeParamsAgg
from ..models.excess_trip_time_params_line import ExcessTripTimeParamsLine
import datetime


T = TypeVar("T", bound="ExcessTripTimeParams")


@_attrs_define
class ExcessTripTimeParams:
    """Parameters for the `/api/excess_trip_time` endpoint.

    Attributes:
        line: The subway line.
        start_date: Start of date range.
        end_date: End of date range.
        agg: Aggregation level — `daily`, `weekly`, or `monthly`.

    """

    line: ExcessTripTimeParamsLine
    """ The subway line. The MBTA publishes excess trip time for the Red, Orange and Blue Lines. """
    start_date: datetime.date
    """ Start of the date range, inclusive (YYYY-MM-DD). """
    end_date: datetime.date
    """ End of the date range, inclusive (YYYY-MM-DD). """
    agg: ExcessTripTimeParamsAgg
    """ Aggregation period: `daily`, `weekly`, or `monthly`. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        line = self.line.value

        start_date = self.start_date.isoformat()

        end_date = self.end_date.isoformat()

        agg = self.agg.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "line": line,
                "start_date": start_date,
                "end_date": end_date,
                "agg": agg,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        line = ExcessTripTimeParamsLine(d.pop("line"))

        start_date = datetime.date.fromisoformat(d.pop("start_date"))

        end_date = datetime.date.fromisoformat(d.pop("end_date"))

        agg = ExcessTripTimeParamsAgg(d.pop("agg"))

        excess_trip_time_params = cls(
            line=line,
            start_date=start_date,
            end_date=end_date,
            agg=agg,
        )

        excess_trip_time_params.additional_properties = d
        return excess_trip_time_params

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
