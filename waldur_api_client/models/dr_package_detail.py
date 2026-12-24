import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

if TYPE_CHECKING:
    from ..models.dr_package_detail_capture import DRPackageDetailCapture
    from ..models.dr_package_detail_index import DRPackageDetailIndex
    from ..models.dr_package_detail_manifest import DRPackageDetailManifest
    from ..models.dr_package_detail_validation_summary import DRPackageDetailValidationSummary


T = TypeVar("T", bound="DRPackageDetail")


@_attrs_define
class DRPackageDetail:
    """
    Attributes:
        url (str):
        uuid (UUID):
        environment (UUID):
        operation (Union[None, UUID]):
        store_name (Union[None, str]):
        revision (str):
        size_bytes (int):
        index_checksum (str):
        package_format_version (str):
        capture (DRPackageDetailCapture):
        artifacts_count (int):
        validation_summary (DRPackageDetailValidationSummary):
        last_validated (Union[None, datetime.datetime]):
        created (datetime.datetime):
        manifest (DRPackageDetailManifest):
        index (DRPackageDetailIndex):
    """

    url: str
    uuid: UUID
    environment: UUID
    operation: Union[None, UUID]
    store_name: Union[None, str]
    revision: str
    size_bytes: int
    index_checksum: str
    package_format_version: str
    capture: "DRPackageDetailCapture"
    artifacts_count: int
    validation_summary: "DRPackageDetailValidationSummary"
    last_validated: Union[None, datetime.datetime]
    created: datetime.datetime
    manifest: "DRPackageDetailManifest"
    index: "DRPackageDetailIndex"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        uuid = str(self.uuid)

        environment = str(self.environment)

        operation: Union[None, str]
        if isinstance(self.operation, UUID):
            operation = str(self.operation)
        else:
            operation = self.operation

        store_name: Union[None, str]
        store_name = self.store_name

        revision = self.revision

        size_bytes = self.size_bytes

        index_checksum = self.index_checksum

        package_format_version = self.package_format_version

        capture = self.capture.to_dict()

        artifacts_count = self.artifacts_count

        validation_summary = self.validation_summary.to_dict()

        last_validated: Union[None, str]
        if isinstance(self.last_validated, datetime.datetime):
            last_validated = self.last_validated.isoformat()
        else:
            last_validated = self.last_validated

        created = self.created.isoformat()

        manifest = self.manifest.to_dict()

        index = self.index.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "url": url,
                "uuid": uuid,
                "environment": environment,
                "operation": operation,
                "store_name": store_name,
                "revision": revision,
                "size_bytes": size_bytes,
                "index_checksum": index_checksum,
                "package_format_version": package_format_version,
                "capture": capture,
                "artifacts_count": artifacts_count,
                "validation_summary": validation_summary,
                "last_validated": last_validated,
                "created": created,
                "manifest": manifest,
                "index": index,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.dr_package_detail_capture import DRPackageDetailCapture
        from ..models.dr_package_detail_index import DRPackageDetailIndex
        from ..models.dr_package_detail_manifest import DRPackageDetailManifest
        from ..models.dr_package_detail_validation_summary import DRPackageDetailValidationSummary

        d = dict(src_dict)
        url = d.pop("url")

        uuid = UUID(d.pop("uuid"))

        environment = UUID(d.pop("environment"))

        def _parse_operation(data: object) -> Union[None, UUID]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                operation_type_0 = UUID(data)

                return operation_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID], data)

        operation = _parse_operation(d.pop("operation"))

        def _parse_store_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        store_name = _parse_store_name(d.pop("store_name"))

        revision = d.pop("revision")

        size_bytes = d.pop("size_bytes")

        index_checksum = d.pop("index_checksum")

        package_format_version = d.pop("package_format_version")

        capture = DRPackageDetailCapture.from_dict(d.pop("capture"))

        artifacts_count = d.pop("artifacts_count")

        validation_summary = DRPackageDetailValidationSummary.from_dict(d.pop("validation_summary"))

        def _parse_last_validated(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_validated_type_0 = isoparse(data)

                return last_validated_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        last_validated = _parse_last_validated(d.pop("last_validated"))

        created = isoparse(d.pop("created"))

        manifest = DRPackageDetailManifest.from_dict(d.pop("manifest"))

        index = DRPackageDetailIndex.from_dict(d.pop("index"))

        dr_package_detail = cls(
            url=url,
            uuid=uuid,
            environment=environment,
            operation=operation,
            store_name=store_name,
            revision=revision,
            size_bytes=size_bytes,
            index_checksum=index_checksum,
            package_format_version=package_format_version,
            capture=capture,
            artifacts_count=artifacts_count,
            validation_summary=validation_summary,
            last_validated=last_validated,
            created=created,
            manifest=manifest,
            index=index,
        )

        dr_package_detail.additional_properties = d
        return dr_package_detail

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
