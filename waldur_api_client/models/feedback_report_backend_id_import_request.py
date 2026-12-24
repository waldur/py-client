from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.feedback_report_backend_id_row_request import FeedbackReportBackendIdRowRequest


T = TypeVar("T", bound="FeedbackReportBackendIdImportRequest")


@_attrs_define
class FeedbackReportBackendIdImportRequest:
    """
    Attributes:
        rows (list['FeedbackReportBackendIdRowRequest']):
        dry_run (Union[Unset, bool]):  Default: False.
        overwrite (Union[Unset, bool]): Replace a different id a report already has. Default: False.
    """

    rows: list["FeedbackReportBackendIdRowRequest"]
    dry_run: Union[Unset, bool] = False
    overwrite: Union[Unset, bool] = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rows = []
        for rows_item_data in self.rows:
            rows_item = rows_item_data.to_dict()
            rows.append(rows_item)

        dry_run = self.dry_run

        overwrite = self.overwrite

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "rows": rows,
            }
        )
        if dry_run is not UNSET:
            field_dict["dry_run"] = dry_run
        if overwrite is not UNSET:
            field_dict["overwrite"] = overwrite

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.feedback_report_backend_id_row_request import FeedbackReportBackendIdRowRequest

        d = dict(src_dict)
        rows = []
        _rows = d.pop("rows")
        for rows_item_data in _rows:
            rows_item = FeedbackReportBackendIdRowRequest.from_dict(rows_item_data)

            rows.append(rows_item)

        dry_run = d.pop("dry_run", UNSET)

        overwrite = d.pop("overwrite", UNSET)

        feedback_report_backend_id_import_request = cls(
            rows=rows,
            dry_run=dry_run,
            overwrite=overwrite,
        )

        feedback_report_backend_id_import_request.additional_properties = d
        return feedback_report_backend_id_import_request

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
