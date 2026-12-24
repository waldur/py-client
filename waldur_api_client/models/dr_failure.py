from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dr_failure_cause_enum import DRFailureCauseEnum

if TYPE_CHECKING:
    from ..models.dr_failure_references import DRFailureReferences


T = TypeVar("T", bound="DRFailure")


@_attrs_define
class DRFailure:
    """
    Attributes:
        reason_code (str):
        cause (Union[DRFailureCauseEnum, None]):
        detail (DRFailureReferences):
    """

    reason_code: str
    cause: Union[DRFailureCauseEnum, None]
    detail: "DRFailureReferences"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reason_code = self.reason_code

        cause: Union[None, str]
        if isinstance(self.cause, DRFailureCauseEnum):
            cause = self.cause.value
        else:
            cause = self.cause

        detail = self.detail.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "reason_code": reason_code,
                "cause": cause,
                "detail": detail,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.dr_failure_references import DRFailureReferences

        d = dict(src_dict)
        reason_code = d.pop("reason_code")

        def _parse_cause(data: object) -> Union[DRFailureCauseEnum, None]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cause_type_0 = DRFailureCauseEnum(data)

                return cause_type_0
            except:  # noqa: E722
                pass
            return cast(Union[DRFailureCauseEnum, None], data)

        cause = _parse_cause(d.pop("cause"))

        detail = DRFailureReferences.from_dict(d.pop("detail"))

        dr_failure = cls(
            reason_code=reason_code,
            cause=cause,
            detail=detail,
        )

        dr_failure.additional_properties = d
        return dr_failure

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
