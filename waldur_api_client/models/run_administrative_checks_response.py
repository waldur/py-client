from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.proposal_administrative_check_result import ProposalAdministrativeCheckResult


T = TypeVar("T", bound="RunAdministrativeChecksResponse")


@_attrs_define
class RunAdministrativeChecksResponse:
    """
    Attributes:
        results (Union[None, list['ProposalAdministrativeCheckResult']]): The stored results; null for a caller who runs
            the checks but does not read their results (as for the administrative-checks endpoint).
    """

    results: Union[None, list["ProposalAdministrativeCheckResult"]]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        results: Union[None, list[dict[str, Any]]]
        if isinstance(self.results, list):
            results = []
            for results_type_0_item_data in self.results:
                results_type_0_item = results_type_0_item_data.to_dict()
                results.append(results_type_0_item)

        else:
            results = self.results

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "results": results,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.proposal_administrative_check_result import ProposalAdministrativeCheckResult

        d = dict(src_dict)

        def _parse_results(data: object) -> Union[None, list["ProposalAdministrativeCheckResult"]]:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                results_type_0 = []
                _results_type_0 = data
                for results_type_0_item_data in _results_type_0:
                    results_type_0_item = ProposalAdministrativeCheckResult.from_dict(results_type_0_item_data)

                    results_type_0.append(results_type_0_item)

                return results_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, list["ProposalAdministrativeCheckResult"]], data)

        results = _parse_results(d.pop("results"))

        run_administrative_checks_response = cls(
            results=results,
        )

        run_administrative_checks_response.additional_properties = d
        return run_administrative_checks_response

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
