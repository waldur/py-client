from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.feedback_report_backend_id_import_result_counts import FeedbackReportBackendIdImportResultCounts
    from ..models.feedback_report_backend_id_import_row_result import FeedbackReportBackendIdImportRowResult


T = TypeVar("T", bound="FeedbackReportBackendIdImportResult")


@_attrs_define
class FeedbackReportBackendIdImportResult:
    """
    Attributes:
        dry_run (bool):
        rows (list['FeedbackReportBackendIdImportRowResult']):
        counts (FeedbackReportBackendIdImportResultCounts): Number of rows per status.
    """

    dry_run: bool
    rows: list["FeedbackReportBackendIdImportRowResult"]
    counts: "FeedbackReportBackendIdImportResultCounts"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dry_run = self.dry_run

        rows = []
        for rows_item_data in self.rows:
            rows_item = rows_item_data.to_dict()
            rows.append(rows_item)

        counts = self.counts.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "dry_run": dry_run,
                "rows": rows,
                "counts": counts,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.feedback_report_backend_id_import_result_counts import FeedbackReportBackendIdImportResultCounts
        from ..models.feedback_report_backend_id_import_row_result import FeedbackReportBackendIdImportRowResult

        d = dict(src_dict)
        dry_run = d.pop("dry_run")

        rows = []
        _rows = d.pop("rows")
        for rows_item_data in _rows:
            rows_item = FeedbackReportBackendIdImportRowResult.from_dict(rows_item_data)

            rows.append(rows_item)

        counts = FeedbackReportBackendIdImportResultCounts.from_dict(d.pop("counts"))

        feedback_report_backend_id_import_result = cls(
            dry_run=dry_run,
            rows=rows,
            counts=counts,
        )

        feedback_report_backend_id_import_result.additional_properties = d
        return feedback_report_backend_id_import_result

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
