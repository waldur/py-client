import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="VersionedAnswerSubmitRequest")


@_attrs_define
class VersionedAnswerSubmitRequest:
    """
    Attributes:
        question_uuid (UUID):
        answer_data (Any):
        expected_modified (Union[None, Unset, datetime.datetime]): The modified time of the answer the sender started
            from, or null for a question that had none. If the answer was changed, cleared or first given since, nothing is
            saved and the request is refused with 409. Left out, the answer is replaced whatever it is.
    """

    question_uuid: UUID
    answer_data: Any
    expected_modified: Union[None, Unset, datetime.datetime] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        question_uuid = str(self.question_uuid)

        answer_data = self.answer_data

        expected_modified: Union[None, Unset, str]
        if isinstance(self.expected_modified, Unset):
            expected_modified = UNSET
        elif isinstance(self.expected_modified, datetime.datetime):
            expected_modified = self.expected_modified.isoformat()
        else:
            expected_modified = self.expected_modified

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "question_uuid": question_uuid,
                "answer_data": answer_data,
            }
        )
        if expected_modified is not UNSET:
            field_dict["expected_modified"] = expected_modified

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        question_uuid = UUID(d.pop("question_uuid"))

        answer_data = d.pop("answer_data")

        def _parse_expected_modified(data: object) -> Union[None, Unset, datetime.datetime]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expected_modified_type_0 = isoparse(data)

                return expected_modified_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, Unset, datetime.datetime], data)

        expected_modified = _parse_expected_modified(d.pop("expected_modified", UNSET))

        versioned_answer_submit_request = cls(
            question_uuid=question_uuid,
            answer_data=answer_data,
            expected_modified=expected_modified,
        )

        versioned_answer_submit_request.additional_properties = d
        return versioned_answer_submit_request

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
