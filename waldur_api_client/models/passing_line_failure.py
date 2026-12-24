from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PassingLineFailure")


@_attrs_define
class PassingLineFailure:
    """
    Attributes:
        criterion (Union[None, str]): The criterion, or rating question, scored too low; null when it is the step's
            score.
        score (float):
        required (float): The passing line.
    """

    criterion: Union[None, str]
    score: float
    required: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        criterion: Union[None, str]
        criterion = self.criterion

        score = self.score

        required = self.required

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "criterion": criterion,
                "score": score,
                "required": required,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_criterion(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        criterion = _parse_criterion(d.pop("criterion"))

        score = d.pop("score")

        required = d.pop("required")

        passing_line_failure = cls(
            criterion=criterion,
            score=score,
            required=required,
        )

        passing_line_failure.additional_properties = d
        return passing_line_failure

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
