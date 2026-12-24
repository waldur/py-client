import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.dr_validation_verdict_enum import DRValidationVerdictEnum

T = TypeVar("T", bound="DRLastValidation")


@_attrs_define
class DRLastValidation:
    """
    Attributes:
        run_uuid (str):
        number (int):
        verdict (DRValidationVerdictEnum):
        finished_at (Union[None, datetime.datetime]):
    """

    run_uuid: str
    number: int
    verdict: DRValidationVerdictEnum
    finished_at: Union[None, datetime.datetime]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        run_uuid = self.run_uuid

        number = self.number

        verdict = self.verdict.value

        finished_at: Union[None, str]
        if isinstance(self.finished_at, datetime.datetime):
            finished_at = self.finished_at.isoformat()
        else:
            finished_at = self.finished_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "run_uuid": run_uuid,
                "number": number,
                "verdict": verdict,
                "finished_at": finished_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        run_uuid = d.pop("run_uuid")

        number = d.pop("number")

        verdict = DRValidationVerdictEnum(d.pop("verdict"))

        def _parse_finished_at(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                finished_at_type_0 = isoparse(data)

                return finished_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        finished_at = _parse_finished_at(d.pop("finished_at"))

        dr_last_validation = cls(
            run_uuid=run_uuid,
            number=number,
            verdict=verdict,
            finished_at=finished_at,
        )

        dr_last_validation.additional_properties = d
        return dr_last_validation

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
