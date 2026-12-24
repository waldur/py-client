from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.feedback_report_backend_id_import_row_result_status_enum import (
    FeedbackReportBackendIdImportRowResultStatusEnum,
)

T = TypeVar("T", bound="FeedbackReportBackendIdImportRowResult")


@_attrs_define
class FeedbackReportBackendIdImportRowResult:
    """
    Attributes:
        index (int): The row's position, from 0.
        uuid (str):
        backend_id (str):
        current_backend_id (str): The report's id before the import.
        status (FeedbackReportBackendIdImportRowResultStatusEnum):
        applied (bool):
        error (str):
    """

    index: int
    uuid: str
    backend_id: str
    current_backend_id: str
    status: FeedbackReportBackendIdImportRowResultStatusEnum
    applied: bool
    error: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        index = self.index

        uuid = self.uuid

        backend_id = self.backend_id

        current_backend_id = self.current_backend_id

        status = self.status.value

        applied = self.applied

        error = self.error

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "index": index,
                "uuid": uuid,
                "backend_id": backend_id,
                "current_backend_id": current_backend_id,
                "status": status,
                "applied": applied,
                "error": error,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        index = d.pop("index")

        uuid = d.pop("uuid")

        backend_id = d.pop("backend_id")

        current_backend_id = d.pop("current_backend_id")

        status = FeedbackReportBackendIdImportRowResultStatusEnum(d.pop("status"))

        applied = d.pop("applied")

        error = d.pop("error")

        feedback_report_backend_id_import_row_result = cls(
            index=index,
            uuid=uuid,
            backend_id=backend_id,
            current_backend_id=current_backend_id,
            status=status,
            applied=applied,
            error=error,
        )

        feedback_report_backend_id_import_row_result.additional_properties = d
        return feedback_report_backend_id_import_row_result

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
