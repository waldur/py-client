import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.dr_event_source_enum import DREventSourceEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dr_progress_detail import DRProgressDetail


T = TypeVar("T", bound="DREvent")


@_attrs_define
class DREvent:
    """
    Attributes:
        seq (int):
        event (str):
        stage (Union[None, str]):
        progress_percent (Union[None, int]):
        reason_code (Union[None, str]):
        detail (Union['DRProgressDetail', None]):
        revision (Union[None, str]):
        user_uuid (Union[None, str]):
        user_name (str):
        source (Union[Unset, DREventSourceEnum]):
        emitted_at (Union[None, Unset, datetime.datetime]):
        received_at (Union[Unset, datetime.datetime]):
    """

    seq: int
    event: str
    stage: Union[None, str]
    progress_percent: Union[None, int]
    reason_code: Union[None, str]
    detail: Union["DRProgressDetail", None]
    revision: Union[None, str]
    user_uuid: Union[None, str]
    user_name: str
    source: Union[Unset, DREventSourceEnum] = UNSET
    emitted_at: Union[None, Unset, datetime.datetime] = UNSET
    received_at: Union[Unset, datetime.datetime] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.dr_progress_detail import DRProgressDetail

        seq = self.seq

        event = self.event

        stage: Union[None, str]
        stage = self.stage

        progress_percent: Union[None, int]
        progress_percent = self.progress_percent

        reason_code: Union[None, str]
        reason_code = self.reason_code

        detail: Union[None, dict[str, Any]]
        if isinstance(self.detail, DRProgressDetail):
            detail = self.detail.to_dict()
        else:
            detail = self.detail

        revision: Union[None, str]
        revision = self.revision

        user_uuid: Union[None, str]
        user_uuid = self.user_uuid

        user_name = self.user_name

        source: Union[Unset, str] = UNSET
        if not isinstance(self.source, Unset):
            source = self.source.value

        emitted_at: Union[None, Unset, str]
        if isinstance(self.emitted_at, Unset):
            emitted_at = UNSET
        elif isinstance(self.emitted_at, datetime.datetime):
            emitted_at = self.emitted_at.isoformat()
        else:
            emitted_at = self.emitted_at

        received_at: Union[Unset, str] = UNSET
        if not isinstance(self.received_at, Unset):
            received_at = self.received_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "seq": seq,
                "event": event,
                "stage": stage,
                "progress_percent": progress_percent,
                "reason_code": reason_code,
                "detail": detail,
                "revision": revision,
                "user_uuid": user_uuid,
                "user_name": user_name,
            }
        )
        if source is not UNSET:
            field_dict["source"] = source
        if emitted_at is not UNSET:
            field_dict["emitted_at"] = emitted_at
        if received_at is not UNSET:
            field_dict["received_at"] = received_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.dr_progress_detail import DRProgressDetail

        d = dict(src_dict)
        seq = d.pop("seq")

        event = d.pop("event")

        def _parse_stage(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        stage = _parse_stage(d.pop("stage"))

        def _parse_progress_percent(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        progress_percent = _parse_progress_percent(d.pop("progress_percent"))

        def _parse_reason_code(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        reason_code = _parse_reason_code(d.pop("reason_code"))

        def _parse_detail(data: object) -> Union["DRProgressDetail", None]:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                detail_type_1 = DRProgressDetail.from_dict(data)

                return detail_type_1
            except:  # noqa: E722
                pass
            return cast(Union["DRProgressDetail", None], data)

        detail = _parse_detail(d.pop("detail"))

        def _parse_revision(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        revision = _parse_revision(d.pop("revision"))

        def _parse_user_uuid(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        user_uuid = _parse_user_uuid(d.pop("user_uuid"))

        user_name = d.pop("user_name")

        _source = d.pop("source", UNSET)
        source: Union[Unset, DREventSourceEnum]
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = DREventSourceEnum(_source)

        def _parse_emitted_at(data: object) -> Union[None, Unset, datetime.datetime]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                emitted_at_type_0 = isoparse(data)

                return emitted_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, Unset, datetime.datetime], data)

        emitted_at = _parse_emitted_at(d.pop("emitted_at", UNSET))

        _received_at = d.pop("received_at", UNSET)
        received_at: Union[Unset, datetime.datetime]
        if isinstance(_received_at, Unset):
            received_at = UNSET
        else:
            received_at = isoparse(_received_at)

        dr_event = cls(
            seq=seq,
            event=event,
            stage=stage,
            progress_percent=progress_percent,
            reason_code=reason_code,
            detail=detail,
            revision=revision,
            user_uuid=user_uuid,
            user_name=user_name,
            source=source,
            emitted_at=emitted_at,
            received_at=received_at,
        )

        dr_event.additional_properties = d
        return dr_event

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
