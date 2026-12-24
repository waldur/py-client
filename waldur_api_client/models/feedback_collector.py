import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.feedback_audience_rule import FeedbackAudienceRule


T = TypeVar("T", bound="FeedbackCollector")


@_attrs_define
class FeedbackCollector:
    """
    Attributes:
        uuid (UUID):
        created (datetime.datetime):
        name (str):
        description (Union[Unset, str]): For staff only.
        intro (Union[Unset, str]): Markdown text shown at the top of the widget.
        is_active (Union[Unset, bool]):
        starts_at (Union[None, Unset, datetime.datetime]):
        ends_at (Union[None, Unset, datetime.datetime]):
        allow_screenshots (Union[Unset, bool]):
        show_launcher (Union[Unset, bool]): Show a floating button as well as the menu entry.
        priority (Union[Unset, int]): Which collector wins when several match a user; ties go to the newest.
        audience_rules (Union[Unset, list['FeedbackAudienceRule']]):
    """

    uuid: UUID
    created: datetime.datetime
    name: str
    description: Union[Unset, str] = UNSET
    intro: Union[Unset, str] = UNSET
    is_active: Union[Unset, bool] = UNSET
    starts_at: Union[None, Unset, datetime.datetime] = UNSET
    ends_at: Union[None, Unset, datetime.datetime] = UNSET
    allow_screenshots: Union[Unset, bool] = UNSET
    show_launcher: Union[Unset, bool] = UNSET
    priority: Union[Unset, int] = UNSET
    audience_rules: Union[Unset, list["FeedbackAudienceRule"]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = str(self.uuid)

        created = self.created.isoformat()

        name = self.name

        description = self.description

        intro = self.intro

        is_active = self.is_active

        starts_at: Union[None, Unset, str]
        if isinstance(self.starts_at, Unset):
            starts_at = UNSET
        elif isinstance(self.starts_at, datetime.datetime):
            starts_at = self.starts_at.isoformat()
        else:
            starts_at = self.starts_at

        ends_at: Union[None, Unset, str]
        if isinstance(self.ends_at, Unset):
            ends_at = UNSET
        elif isinstance(self.ends_at, datetime.datetime):
            ends_at = self.ends_at.isoformat()
        else:
            ends_at = self.ends_at

        allow_screenshots = self.allow_screenshots

        show_launcher = self.show_launcher

        priority = self.priority

        audience_rules: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.audience_rules, Unset):
            audience_rules = []
            for audience_rules_item_data in self.audience_rules:
                audience_rules_item = audience_rules_item_data.to_dict()
                audience_rules.append(audience_rules_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "created": created,
                "name": name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if intro is not UNSET:
            field_dict["intro"] = intro
        if is_active is not UNSET:
            field_dict["is_active"] = is_active
        if starts_at is not UNSET:
            field_dict["starts_at"] = starts_at
        if ends_at is not UNSET:
            field_dict["ends_at"] = ends_at
        if allow_screenshots is not UNSET:
            field_dict["allow_screenshots"] = allow_screenshots
        if show_launcher is not UNSET:
            field_dict["show_launcher"] = show_launcher
        if priority is not UNSET:
            field_dict["priority"] = priority
        if audience_rules is not UNSET:
            field_dict["audience_rules"] = audience_rules

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.feedback_audience_rule import FeedbackAudienceRule

        d = dict(src_dict)
        uuid = UUID(d.pop("uuid"))

        created = isoparse(d.pop("created"))

        name = d.pop("name")

        description = d.pop("description", UNSET)

        intro = d.pop("intro", UNSET)

        is_active = d.pop("is_active", UNSET)

        def _parse_starts_at(data: object) -> Union[None, Unset, datetime.datetime]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                starts_at_type_0 = isoparse(data)

                return starts_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, Unset, datetime.datetime], data)

        starts_at = _parse_starts_at(d.pop("starts_at", UNSET))

        def _parse_ends_at(data: object) -> Union[None, Unset, datetime.datetime]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ends_at_type_0 = isoparse(data)

                return ends_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, Unset, datetime.datetime], data)

        ends_at = _parse_ends_at(d.pop("ends_at", UNSET))

        allow_screenshots = d.pop("allow_screenshots", UNSET)

        show_launcher = d.pop("show_launcher", UNSET)

        priority = d.pop("priority", UNSET)

        audience_rules = []
        _audience_rules = d.pop("audience_rules", UNSET)
        for audience_rules_item_data in _audience_rules or []:
            audience_rules_item = FeedbackAudienceRule.from_dict(audience_rules_item_data)

            audience_rules.append(audience_rules_item)

        feedback_collector = cls(
            uuid=uuid,
            created=created,
            name=name,
            description=description,
            intro=intro,
            is_active=is_active,
            starts_at=starts_at,
            ends_at=ends_at,
            allow_screenshots=allow_screenshots,
            show_launcher=show_launcher,
            priority=priority,
            audience_rules=audience_rules,
        )

        feedback_collector.additional_properties = d
        return feedback_collector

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
