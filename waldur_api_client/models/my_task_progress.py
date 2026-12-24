import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.my_task_progress_status_enum import MyTaskProgressStatusEnum

T = TypeVar("T", bound="MyTaskProgress")


@_attrs_define
class MyTaskProgress:
    """
    Attributes:
        status (MyTaskProgressStatusEnum):
        answered (int): How many of the required questions are answered, as the form counts them.
        required (int): How many required questions the form shows for the answers given so far; answered equals it once
            the form's required questions let it be submitted.
        last_saved_at (Union[None, datetime.datetime]): When an answer was last saved; null for none.
    """

    status: MyTaskProgressStatusEnum
    answered: int
    required: int
    last_saved_at: Union[None, datetime.datetime]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        answered = self.answered

        required = self.required

        last_saved_at: Union[None, str]
        if isinstance(self.last_saved_at, datetime.datetime):
            last_saved_at = self.last_saved_at.isoformat()
        else:
            last_saved_at = self.last_saved_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
                "answered": answered,
                "required": required,
                "last_saved_at": last_saved_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = MyTaskProgressStatusEnum(d.pop("status"))

        answered = d.pop("answered")

        required = d.pop("required")

        def _parse_last_saved_at(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_saved_at_type_0 = isoparse(data)

                return last_saved_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        last_saved_at = _parse_last_saved_at(d.pop("last_saved_at"))

        my_task_progress = cls(
            status=status,
            answered=answered,
            required=required,
            last_saved_at=last_saved_at,
        )

        my_task_progress.additional_properties = d
        return my_task_progress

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
