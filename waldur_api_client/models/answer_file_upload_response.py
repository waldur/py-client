from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.discarded_answer_file import DiscardedAnswerFile


T = TypeVar("T", bound="AnswerFileUploadResponse")


@_attrs_define
class AnswerFileUploadResponse:
    """
    Attributes:
        name (str):
        size (int):
        mime_type (str):
        stored_file_id (str):
        limit (Union[None, int]): How many of the caller's uploads to the question that no saved answer names are kept:
            the number of files one answer may hold (1 for a FILE question). Null if there is no limit.
        discarded (list['DiscardedAnswerFile']): The caller's earlier uploads to the question, not yet named by a saved
            answer, that this upload pushed beyond the limit: their files are deleted, and submit_answers refuses their
            stored_file_id. Empty when none were.
    """

    name: str
    size: int
    mime_type: str
    stored_file_id: str
    limit: Union[None, int]
    discarded: list["DiscardedAnswerFile"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        size = self.size

        mime_type = self.mime_type

        stored_file_id = self.stored_file_id

        limit: Union[None, int]
        limit = self.limit

        discarded = []
        for discarded_item_data in self.discarded:
            discarded_item = discarded_item_data.to_dict()
            discarded.append(discarded_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "size": size,
                "mime_type": mime_type,
                "stored_file_id": stored_file_id,
                "limit": limit,
                "discarded": discarded,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.discarded_answer_file import DiscardedAnswerFile

        d = dict(src_dict)
        name = d.pop("name")

        size = d.pop("size")

        mime_type = d.pop("mime_type")

        stored_file_id = d.pop("stored_file_id")

        def _parse_limit(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        limit = _parse_limit(d.pop("limit"))

        discarded = []
        _discarded = d.pop("discarded")
        for discarded_item_data in _discarded:
            discarded_item = DiscardedAnswerFile.from_dict(discarded_item_data)

            discarded.append(discarded_item)

        answer_file_upload_response = cls(
            name=name,
            size=size,
            mime_type=mime_type,
            stored_file_id=stored_file_id,
            limit=limit,
            discarded=discarded,
        )

        answer_file_upload_response.additional_properties = d
        return answer_file_upload_response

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
