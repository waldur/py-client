import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.feedback_audience_rule import FeedbackAudienceRule
    from ..models.survey_question import SurveyQuestion


T = TypeVar("T", bound="FeedbackSurveyDetail")


@_attrs_define
class FeedbackSurveyDetail:
    """
    Attributes:
        uuid (UUID):
        created (datetime.datetime):
        name (str):
        starts_at (datetime.datetime):
        ends_at (datetime.datetime):
        is_open (bool):
        intro (Union[Unset, str]): Markdown text shown above the questions.
        is_active (Union[Unset, bool]):
        audience_rules (Union[Unset, list['FeedbackAudienceRule']]):
        max_prompts (Union[Unset, int]): How many times a user is prompted at most.
        snooze_days (Union[Unset, int]): Days the prompt stays hidden after it is shown or postponed.
        questions (Union[Unset, list['SurveyQuestion']]):
    """

    uuid: UUID
    created: datetime.datetime
    name: str
    starts_at: datetime.datetime
    ends_at: datetime.datetime
    is_open: bool
    intro: Union[Unset, str] = UNSET
    is_active: Union[Unset, bool] = UNSET
    audience_rules: Union[Unset, list["FeedbackAudienceRule"]] = UNSET
    max_prompts: Union[Unset, int] = UNSET
    snooze_days: Union[Unset, int] = UNSET
    questions: Union[Unset, list["SurveyQuestion"]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = str(self.uuid)

        created = self.created.isoformat()

        name = self.name

        starts_at = self.starts_at.isoformat()

        ends_at = self.ends_at.isoformat()

        is_open = self.is_open

        intro = self.intro

        is_active = self.is_active

        audience_rules: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.audience_rules, Unset):
            audience_rules = []
            for audience_rules_item_data in self.audience_rules:
                audience_rules_item = audience_rules_item_data.to_dict()
                audience_rules.append(audience_rules_item)

        max_prompts = self.max_prompts

        snooze_days = self.snooze_days

        questions: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.questions, Unset):
            questions = []
            for questions_item_data in self.questions:
                questions_item = questions_item_data.to_dict()
                questions.append(questions_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "created": created,
                "name": name,
                "starts_at": starts_at,
                "ends_at": ends_at,
                "is_open": is_open,
            }
        )
        if intro is not UNSET:
            field_dict["intro"] = intro
        if is_active is not UNSET:
            field_dict["is_active"] = is_active
        if audience_rules is not UNSET:
            field_dict["audience_rules"] = audience_rules
        if max_prompts is not UNSET:
            field_dict["max_prompts"] = max_prompts
        if snooze_days is not UNSET:
            field_dict["snooze_days"] = snooze_days
        if questions is not UNSET:
            field_dict["questions"] = questions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.feedback_audience_rule import FeedbackAudienceRule
        from ..models.survey_question import SurveyQuestion

        d = dict(src_dict)
        uuid = UUID(d.pop("uuid"))

        created = isoparse(d.pop("created"))

        name = d.pop("name")

        starts_at = isoparse(d.pop("starts_at"))

        ends_at = isoparse(d.pop("ends_at"))

        is_open = d.pop("is_open")

        intro = d.pop("intro", UNSET)

        is_active = d.pop("is_active", UNSET)

        audience_rules = []
        _audience_rules = d.pop("audience_rules", UNSET)
        for audience_rules_item_data in _audience_rules or []:
            audience_rules_item = FeedbackAudienceRule.from_dict(audience_rules_item_data)

            audience_rules.append(audience_rules_item)

        max_prompts = d.pop("max_prompts", UNSET)

        snooze_days = d.pop("snooze_days", UNSET)

        questions = []
        _questions = d.pop("questions", UNSET)
        for questions_item_data in _questions or []:
            questions_item = SurveyQuestion.from_dict(questions_item_data)

            questions.append(questions_item)

        feedback_survey_detail = cls(
            uuid=uuid,
            created=created,
            name=name,
            starts_at=starts_at,
            ends_at=ends_at,
            is_open=is_open,
            intro=intro,
            is_active=is_active,
            audience_rules=audience_rules,
            max_prompts=max_prompts,
            snooze_days=snooze_days,
            questions=questions,
        )

        feedback_survey_detail.additional_properties = d
        return feedback_survey_detail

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
