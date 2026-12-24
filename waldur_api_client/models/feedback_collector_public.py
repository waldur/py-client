from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="FeedbackCollectorPublic")


@_attrs_define
class FeedbackCollectorPublic:
    """
    Attributes:
        uuid (UUID):
        name (str):
        intro (Union[Unset, str]): Markdown text shown at the top of the widget.
        allow_screenshots (Union[Unset, bool]):
        show_launcher (Union[Unset, bool]): Show a floating button as well as the menu entry.
    """

    uuid: UUID
    name: str
    intro: Union[Unset, str] = UNSET
    allow_screenshots: Union[Unset, bool] = UNSET
    show_launcher: Union[Unset, bool] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = str(self.uuid)

        name = self.name

        intro = self.intro

        allow_screenshots = self.allow_screenshots

        show_launcher = self.show_launcher

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "name": name,
            }
        )
        if intro is not UNSET:
            field_dict["intro"] = intro
        if allow_screenshots is not UNSET:
            field_dict["allow_screenshots"] = allow_screenshots
        if show_launcher is not UNSET:
            field_dict["show_launcher"] = show_launcher

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = UUID(d.pop("uuid"))

        name = d.pop("name")

        intro = d.pop("intro", UNSET)

        allow_screenshots = d.pop("allow_screenshots", UNSET)

        show_launcher = d.pop("show_launcher", UNSET)

        feedback_collector_public = cls(
            uuid=uuid,
            name=name,
            intro=intro,
            allow_screenshots=allow_screenshots,
            show_launcher=show_launcher,
        )

        feedback_collector_public.additional_properties = d
        return feedback_collector_public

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
