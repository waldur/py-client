from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.passing_line_failure import PassingLineFailure


T = TypeVar("T", bound="StepScore")


@_attrs_define
class StepScore:
    """
    Attributes:
        step_uuid (str): UUID of the call's step.
        step_name (str):
        score (float): The score the step's submitted work gave the proposal.
        max_score (Union[None, float]): The highest the score could be; null when a rating question sets none, or a mean
            is taken over different ones.
        passing_score_total (Union[None, float]):
        passing_score_per_criterion (Union[None, float]):
        below_passing_line (Union[None, bool]): Whether the proposal is below the step's passing line; null on a step
            without one. It blocks and rejects nothing.
        failures (list['PassingLineFailure']): What is below the passing line.
    """

    step_uuid: str
    step_name: str
    score: float
    max_score: Union[None, float]
    passing_score_total: Union[None, float]
    passing_score_per_criterion: Union[None, float]
    below_passing_line: Union[None, bool]
    failures: list["PassingLineFailure"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        step_uuid = self.step_uuid

        step_name = self.step_name

        score = self.score

        max_score: Union[None, float]
        max_score = self.max_score

        passing_score_total: Union[None, float]
        passing_score_total = self.passing_score_total

        passing_score_per_criterion: Union[None, float]
        passing_score_per_criterion = self.passing_score_per_criterion

        below_passing_line: Union[None, bool]
        below_passing_line = self.below_passing_line

        failures = []
        for failures_item_data in self.failures:
            failures_item = failures_item_data.to_dict()
            failures.append(failures_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "step_uuid": step_uuid,
                "step_name": step_name,
                "score": score,
                "max_score": max_score,
                "passing_score_total": passing_score_total,
                "passing_score_per_criterion": passing_score_per_criterion,
                "below_passing_line": below_passing_line,
                "failures": failures,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.passing_line_failure import PassingLineFailure

        d = dict(src_dict)
        step_uuid = d.pop("step_uuid")

        step_name = d.pop("step_name")

        score = d.pop("score")

        def _parse_max_score(data: object) -> Union[None, float]:
            if data is None:
                return data
            return cast(Union[None, float], data)

        max_score = _parse_max_score(d.pop("max_score"))

        def _parse_passing_score_total(data: object) -> Union[None, float]:
            if data is None:
                return data
            return cast(Union[None, float], data)

        passing_score_total = _parse_passing_score_total(d.pop("passing_score_total"))

        def _parse_passing_score_per_criterion(data: object) -> Union[None, float]:
            if data is None:
                return data
            return cast(Union[None, float], data)

        passing_score_per_criterion = _parse_passing_score_per_criterion(d.pop("passing_score_per_criterion"))

        def _parse_below_passing_line(data: object) -> Union[None, bool]:
            if data is None:
                return data
            return cast(Union[None, bool], data)

        below_passing_line = _parse_below_passing_line(d.pop("below_passing_line"))

        failures = []
        _failures = d.pop("failures")
        for failures_item_data in _failures:
            failures_item = PassingLineFailure.from_dict(failures_item_data)

            failures.append(failures_item)

        step_score = cls(
            step_uuid=step_uuid,
            step_name=step_name,
            score=score,
            max_score=max_score,
            passing_score_total=passing_score_total,
            passing_score_per_criterion=passing_score_per_criterion,
            below_passing_line=below_passing_line,
            failures=failures,
        )

        step_score.additional_properties = d
        return step_score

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
