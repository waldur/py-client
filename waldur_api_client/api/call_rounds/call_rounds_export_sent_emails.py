from http import HTTPStatus
from io import BytesIO
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.notification_delivery_status_enum import NotificationDeliveryStatusEnum
from ...models.query_file_format_enum import QueryFileFormatEnum
from ...types import UNSET, File, Response, Unset


def _get_kwargs(
    uuid: UUID,
    *,
    file_format: Union[Unset, QueryFileFormatEnum] = UNSET,
    proposal_uuid: Union[Unset, UUID] = UNSET,
    seen: Union[Unset, bool] = UNSET,
    status: Union[Unset, list[NotificationDeliveryStatusEnum]] = UNSET,
    template: Union[Unset, list[str]] = UNSET,
    trigger: Union[Unset, list[str]] = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_file_format: Union[Unset, str] = UNSET
    if not isinstance(file_format, Unset):
        json_file_format = file_format.value

    params["file_format"] = json_file_format

    json_proposal_uuid: Union[Unset, str] = UNSET
    if not isinstance(proposal_uuid, Unset):
        json_proposal_uuid = str(proposal_uuid)
    params["proposal_uuid"] = json_proposal_uuid

    params["seen"] = seen

    json_status: Union[Unset, list[str]] = UNSET
    if not isinstance(status, Unset):
        json_status = []
        for status_item_data in status:
            status_item = status_item_data.value
            json_status.append(status_item)

    params["status"] = json_status

    json_template: Union[Unset, list[str]] = UNSET
    if not isinstance(template, Unset):
        json_template = template

    params["template"] = json_template

    json_trigger: Union[Unset, list[str]] = UNSET
    if not isinstance(trigger, Unset):
        json_trigger = trigger

    params["trigger"] = json_trigger

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/call-rounds/{uuid}/export-sent-emails/",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> File:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = File(payload=BytesIO(response.content))

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[File]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    file_format: Union[Unset, QueryFileFormatEnum] = UNSET,
    proposal_uuid: Union[Unset, UUID] = UNSET,
    seen: Union[Unset, bool] = UNSET,
    status: Union[Unset, list[NotificationDeliveryStatusEnum]] = UNSET,
    template: Union[Unset, list[str]] = UNSET,
    trigger: Union[Unset, list[str]] = UNSET,
) -> Response[File]:
    """Export the workflow mail sent for the round's proposals

     The rows of sent-emails, with the same filters, as CSV or as an Excel workbook.

    Args:
        uuid (UUID):
        file_format (Union[Unset, QueryFileFormatEnum]):
        proposal_uuid (Union[Unset, UUID]):
        seen (Union[Unset, bool]):
        status (Union[Unset, list[NotificationDeliveryStatusEnum]]):
        template (Union[Unset, list[str]]):
        trigger (Union[Unset, list[str]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[File]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        file_format=file_format,
        proposal_uuid=proposal_uuid,
        seen=seen,
        status=status,
        template=template,
        trigger=trigger,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    file_format: Union[Unset, QueryFileFormatEnum] = UNSET,
    proposal_uuid: Union[Unset, UUID] = UNSET,
    seen: Union[Unset, bool] = UNSET,
    status: Union[Unset, list[NotificationDeliveryStatusEnum]] = UNSET,
    template: Union[Unset, list[str]] = UNSET,
    trigger: Union[Unset, list[str]] = UNSET,
) -> File:
    """Export the workflow mail sent for the round's proposals

     The rows of sent-emails, with the same filters, as CSV or as an Excel workbook.

    Args:
        uuid (UUID):
        file_format (Union[Unset, QueryFileFormatEnum]):
        proposal_uuid (Union[Unset, UUID]):
        seen (Union[Unset, bool]):
        status (Union[Unset, list[NotificationDeliveryStatusEnum]]):
        template (Union[Unset, list[str]]):
        trigger (Union[Unset, list[str]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        File
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        file_format=file_format,
        proposal_uuid=proposal_uuid,
        seen=seen,
        status=status,
        template=template,
        trigger=trigger,
    ).parsed


async def asyncio_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    file_format: Union[Unset, QueryFileFormatEnum] = UNSET,
    proposal_uuid: Union[Unset, UUID] = UNSET,
    seen: Union[Unset, bool] = UNSET,
    status: Union[Unset, list[NotificationDeliveryStatusEnum]] = UNSET,
    template: Union[Unset, list[str]] = UNSET,
    trigger: Union[Unset, list[str]] = UNSET,
) -> Response[File]:
    """Export the workflow mail sent for the round's proposals

     The rows of sent-emails, with the same filters, as CSV or as an Excel workbook.

    Args:
        uuid (UUID):
        file_format (Union[Unset, QueryFileFormatEnum]):
        proposal_uuid (Union[Unset, UUID]):
        seen (Union[Unset, bool]):
        status (Union[Unset, list[NotificationDeliveryStatusEnum]]):
        template (Union[Unset, list[str]]):
        trigger (Union[Unset, list[str]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[File]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        file_format=file_format,
        proposal_uuid=proposal_uuid,
        seen=seen,
        status=status,
        template=template,
        trigger=trigger,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    file_format: Union[Unset, QueryFileFormatEnum] = UNSET,
    proposal_uuid: Union[Unset, UUID] = UNSET,
    seen: Union[Unset, bool] = UNSET,
    status: Union[Unset, list[NotificationDeliveryStatusEnum]] = UNSET,
    template: Union[Unset, list[str]] = UNSET,
    trigger: Union[Unset, list[str]] = UNSET,
) -> File:
    """Export the workflow mail sent for the round's proposals

     The rows of sent-emails, with the same filters, as CSV or as an Excel workbook.

    Args:
        uuid (UUID):
        file_format (Union[Unset, QueryFileFormatEnum]):
        proposal_uuid (Union[Unset, UUID]):
        seen (Union[Unset, bool]):
        status (Union[Unset, list[NotificationDeliveryStatusEnum]]):
        template (Union[Unset, list[str]]):
        trigger (Union[Unset, list[str]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        File
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            file_format=file_format,
            proposal_uuid=proposal_uuid,
            seen=seen,
            status=status,
            template=template,
            trigger=trigger,
        )
    ).parsed
