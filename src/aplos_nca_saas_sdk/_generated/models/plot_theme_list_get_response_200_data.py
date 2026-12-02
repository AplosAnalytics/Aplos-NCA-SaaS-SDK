from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.plot_theme import PlotTheme


T = TypeVar("T", bound="PlotThemeListGetResponse200Data")


@_attrs_define
class PlotThemeListGetResponse200Data:
    """
    Attributes:
        count (int): Number of items in this page.
        next_key (None | str | Unset): Opaque base64 pagination token; pass as `start_key` on the next request. Null
            when no more pages remain.
        plot_themes (list[PlotTheme] | Unset):
    """

    count: int
    next_key: None | str | Unset = UNSET
    plot_themes: list[PlotTheme] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        next_key: None | str | Unset
        if isinstance(self.next_key, Unset):
            next_key = UNSET
        else:
            next_key = self.next_key

        plot_themes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.plot_themes, Unset):
            plot_themes = []
            for plot_themes_item_data in self.plot_themes:
                plot_themes_item = plot_themes_item_data.to_dict()
                plot_themes.append(plot_themes_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "count": count,
            }
        )
        if next_key is not UNSET:
            field_dict["nextKey"] = next_key
        if plot_themes is not UNSET:
            field_dict["plot_themes"] = plot_themes

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.plot_theme import PlotTheme

        d = dict(src_dict)
        count = d.pop("count")

        def _parse_next_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_key = _parse_next_key(d.pop("nextKey", UNSET))

        _plot_themes = d.pop("plot_themes", UNSET)
        plot_themes: list[PlotTheme] | Unset = UNSET
        if _plot_themes is not UNSET:
            plot_themes = []
            for plot_themes_item_data in _plot_themes:
                plot_themes_item = PlotTheme.from_dict(plot_themes_item_data)

                plot_themes.append(plot_themes_item)

        plot_theme_list_get_response_200_data = cls(
            count=count,
            next_key=next_key,
            plot_themes=plot_themes,
        )

        plot_theme_list_get_response_200_data.additional_properties = d
        return plot_theme_list_get_response_200_data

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
