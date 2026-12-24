from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.step_contribution import StepContribution


T = TypeVar("T", bound="ContributionApprovalResponse")


@_attrs_define
class ContributionApprovalResponse:
    """
    Attributes:
        detail (str):
        contribution (Union['StepContribution', None]): Null once the caller no longer reads it: it was returned.
        step_completed (bool): Whether this approval completed the step.
    """

    detail: str
    contribution: Union["StepContribution", None]
    step_completed: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.step_contribution import StepContribution

        detail = self.detail

        contribution: Union[None, dict[str, Any]]
        if isinstance(self.contribution, StepContribution):
            contribution = self.contribution.to_dict()
        else:
            contribution = self.contribution

        step_completed = self.step_completed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "detail": detail,
                "contribution": contribution,
                "step_completed": step_completed,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.step_contribution import StepContribution

        d = dict(src_dict)
        detail = d.pop("detail")

        def _parse_contribution(data: object) -> Union["StepContribution", None]:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                contribution_type_1 = StepContribution.from_dict(data)

                return contribution_type_1
            except:  # noqa: E722
                pass
            return cast(Union["StepContribution", None], data)

        contribution = _parse_contribution(d.pop("contribution"))

        step_completed = d.pop("step_completed")

        contribution_approval_response = cls(
            detail=detail,
            contribution=contribution,
            step_completed=step_completed,
        )

        contribution_approval_response.additional_properties = d
        return contribution_approval_response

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
