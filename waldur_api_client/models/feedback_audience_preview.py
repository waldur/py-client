from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.feedback_audience_check import FeedbackAudienceCheck


T = TypeVar("T", bound="FeedbackAudiencePreview")


@_attrs_define
class FeedbackAudiencePreview:
    """
    Attributes:
        count (int):
        check (Union['FeedbackAudienceCheck', None]):
    """

    count: int
    check: Union["FeedbackAudienceCheck", None]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.feedback_audience_check import FeedbackAudienceCheck

        count = self.count

        check: Union[None, dict[str, Any]]
        if isinstance(self.check, FeedbackAudienceCheck):
            check = self.check.to_dict()
        else:
            check = self.check

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "count": count,
                "check": check,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.feedback_audience_check import FeedbackAudienceCheck

        d = dict(src_dict)
        count = d.pop("count")

        def _parse_check(data: object) -> Union["FeedbackAudienceCheck", None]:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                check_type_1 = FeedbackAudienceCheck.from_dict(data)

                return check_type_1
            except:  # noqa: E722
                pass
            return cast(Union["FeedbackAudienceCheck", None], data)

        check = _parse_check(d.pop("check"))

        feedback_audience_preview = cls(
            count=count,
            check=check,
        )

        feedback_audience_preview.additional_properties = d
        return feedback_audience_preview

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
