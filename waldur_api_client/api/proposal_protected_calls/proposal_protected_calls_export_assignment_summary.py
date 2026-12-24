from http import HTTPStatus
from io import BytesIO
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.query_file_format_enum import QueryFileFormatEnum
from ...types import UNSET, File, Response, Unset


def _get_kwargs(
    uuid: UUID,
    *,
    file_format: Union[Unset, QueryFileFormatEnum] = UNSET,
    panel_uuid: Union[Unset, UUID] = UNSET,
    round_uuid: UUID,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_file_format: Union[Unset, str] = UNSET
    if not isinstance(file_format, Unset):
        json_file_format = file_format.value

    params["file_format"] = json_file_format

    json_panel_uuid: Union[Unset, str] = UNSET
    if not isinstance(panel_uuid, Unset):
        json_panel_uuid = str(panel_uuid)
    params["panel_uuid"] = json_panel_uuid

    json_round_uuid = str(round_uuid)
    params["round_uuid"] = json_round_uuid

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/proposal-protected-calls/{uuid}/export-assignment-summary/",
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
    panel_uuid: Union[Unset, UUID] = UNSET,
    round_uuid: UUID,
) -> Response[File]:
    """Export who holds a round's panel-based evaluator roles

     The assignment-summary as one table, CSV or an Excel workbook: a row per expert and proposal they
    hold a role on, a row per gap and a row per pending conflict, told apart by the Section column.

    Args:
        uuid (UUID):
        file_format (Union[Unset, QueryFileFormatEnum]):
        panel_uuid (Union[Unset, UUID]):
        round_uuid (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[File]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        file_format=file_format,
        panel_uuid=panel_uuid,
        round_uuid=round_uuid,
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
    panel_uuid: Union[Unset, UUID] = UNSET,
    round_uuid: UUID,
) -> File:
    """Export who holds a round's panel-based evaluator roles

     The assignment-summary as one table, CSV or an Excel workbook: a row per expert and proposal they
    hold a role on, a row per gap and a row per pending conflict, told apart by the Section column.

    Args:
        uuid (UUID):
        file_format (Union[Unset, QueryFileFormatEnum]):
        panel_uuid (Union[Unset, UUID]):
        round_uuid (UUID):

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
        panel_uuid=panel_uuid,
        round_uuid=round_uuid,
    ).parsed


async def asyncio_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    file_format: Union[Unset, QueryFileFormatEnum] = UNSET,
    panel_uuid: Union[Unset, UUID] = UNSET,
    round_uuid: UUID,
) -> Response[File]:
    """Export who holds a round's panel-based evaluator roles

     The assignment-summary as one table, CSV or an Excel workbook: a row per expert and proposal they
    hold a role on, a row per gap and a row per pending conflict, told apart by the Section column.

    Args:
        uuid (UUID):
        file_format (Union[Unset, QueryFileFormatEnum]):
        panel_uuid (Union[Unset, UUID]):
        round_uuid (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[File]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        file_format=file_format,
        panel_uuid=panel_uuid,
        round_uuid=round_uuid,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    file_format: Union[Unset, QueryFileFormatEnum] = UNSET,
    panel_uuid: Union[Unset, UUID] = UNSET,
    round_uuid: UUID,
) -> File:
    """Export who holds a round's panel-based evaluator roles

     The assignment-summary as one table, CSV or an Excel workbook: a row per expert and proposal they
    hold a role on, a row per gap and a row per pending conflict, told apart by the Section column.

    Args:
        uuid (UUID):
        file_format (Union[Unset, QueryFileFormatEnum]):
        panel_uuid (Union[Unset, UUID]):
        round_uuid (UUID):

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
            panel_uuid=panel_uuid,
            round_uuid=round_uuid,
        )
    ).parsed
