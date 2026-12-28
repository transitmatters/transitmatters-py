from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field


T = TypeVar("T", bound="HeadwayCounts")


@_attrs_define
class HeadwayCounts:
    """Headways by their ratio to the scheduled headway.

    Attributes:
        headways_under_50: At most half the scheduled headway (bunched).
        headways_50_75: Over 50% and up to 75%.
        headways_75_125: Over 75% and under 125%.
        headways_125_150: 125% up to 150%.
        headways_over_150: 150% or more.

    """

    headways_under_50: int
    headways_50_75: int
    headways_75_125: int
    headways_125_150: int
    headways_over_150: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        headways_under_50 = self.headways_under_50

        headways_50_75 = self.headways_50_75

        headways_75_125 = self.headways_75_125

        headways_125_150 = self.headways_125_150

        headways_over_150 = self.headways_over_150

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "headways_under_50": headways_under_50,
                "headways_50_75": headways_50_75,
                "headways_75_125": headways_75_125,
                "headways_125_150": headways_125_150,
                "headways_over_150": headways_over_150,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        headways_under_50 = d.pop("headways_under_50")

        headways_50_75 = d.pop("headways_50_75")

        headways_75_125 = d.pop("headways_75_125")

        headways_125_150 = d.pop("headways_125_150")

        headways_over_150 = d.pop("headways_over_150")

        headway_counts = cls(
            headways_under_50=headways_under_50,
            headways_50_75=headways_50_75,
            headways_75_125=headways_75_125,
            headways_125_150=headways_125_150,
            headways_over_150=headways_over_150,
        )

        headway_counts.additional_properties = d
        return headway_counts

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
