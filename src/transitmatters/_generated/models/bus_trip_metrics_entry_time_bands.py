from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, TYPE_CHECKING

from attrs import define as _attrs_define
from attrs import field as _attrs_field


if TYPE_CHECKING:
    from ..models.bus_band_totals import BusBandTotals


T = TypeVar("T", bound="BusTripMetricsEntryTimeBands")


@_attrs_define
class BusTripMetricsEntryTimeBands:
    additional_properties: dict[str, BusBandTotals] = _attrs_field(
        init=False, factory=dict
    )

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bus_band_totals import BusBandTotals  # noqa: PLC0415

        d = dict(src_dict)
        bus_trip_metrics_entry_time_bands = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = BusBandTotals.from_dict(prop_dict)

            additional_properties[prop_name] = additional_property

        bus_trip_metrics_entry_time_bands.additional_properties = additional_properties
        return bus_trip_metrics_entry_time_bands

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> BusBandTotals:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: BusBandTotals) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
