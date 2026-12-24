from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.offering_lint_counts import OfferingLintCounts
    from ..models.offering_lint_finding import OfferingLintFinding


T = TypeVar("T", bound="OfferingLint")


@_attrs_define
class OfferingLint:
    """
    Attributes:
        findings (list['OfferingLintFinding']):
        counts (OfferingLintCounts):
    """

    findings: list["OfferingLintFinding"]
    counts: "OfferingLintCounts"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        findings = []
        for findings_item_data in self.findings:
            findings_item = findings_item_data.to_dict()
            findings.append(findings_item)

        counts = self.counts.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "findings": findings,
                "counts": counts,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.offering_lint_counts import OfferingLintCounts
        from ..models.offering_lint_finding import OfferingLintFinding

        d = dict(src_dict)
        findings = []
        _findings = d.pop("findings")
        for findings_item_data in _findings:
            findings_item = OfferingLintFinding.from_dict(findings_item_data)

            findings.append(findings_item)

        counts = OfferingLintCounts.from_dict(d.pop("counts"))

        offering_lint = cls(
            findings=findings,
            counts=counts,
        )

        offering_lint.additional_properties = d
        return offering_lint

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
