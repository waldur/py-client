import datetime
from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.dr_validation_run_format_enum import DRValidationRunFormatEnum
from ...models.dr_validation_verdict_enum import DRValidationVerdictEnum
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    customer_uuid: Union[Unset, UUID] = UNSET,
    environment_uuid: Union[Unset, UUID] = UNSET,
    finished_after: Union[Unset, datetime.datetime] = UNSET,
    finished_before: Union[Unset, datetime.datetime] = UNSET,
    format_: Union[Unset, DRValidationRunFormatEnum] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    verdict: Union[Unset, list[DRValidationVerdictEnum]] = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_customer_uuid: Union[Unset, str] = UNSET
    if not isinstance(customer_uuid, Unset):
        json_customer_uuid = str(customer_uuid)
    params["customer_uuid"] = json_customer_uuid

    json_environment_uuid: Union[Unset, str] = UNSET
    if not isinstance(environment_uuid, Unset):
        json_environment_uuid = str(environment_uuid)
    params["environment_uuid"] = json_environment_uuid

    json_finished_after: Union[Unset, str] = UNSET
    if not isinstance(finished_after, Unset):
        json_finished_after = finished_after.isoformat()
    params["finished_after"] = json_finished_after

    json_finished_before: Union[Unset, str] = UNSET
    if not isinstance(finished_before, Unset):
        json_finished_before = finished_before.isoformat()
    params["finished_before"] = json_finished_before

    json_format_: Union[Unset, str] = UNSET
    if not isinstance(format_, Unset):
        json_format_ = format_.value

    params["format"] = json_format_

    params["page"] = page

    params["page_size"] = page_size

    json_verdict: Union[Unset, list[str]] = UNSET
    if not isinstance(verdict, Unset):
        json_verdict = []
        for verdict_item_data in verdict:
            verdict_item = verdict_item_data.value
            json_verdict.append(verdict_item)

    params["verdict"] = json_verdict

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "head",
        "url": "/api/infosystem-dr-validations/",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> int:
    if response.status_code == HTTPStatus.OK:
        try:
            return int(response.headers["x-result-count"])
        except KeyError:
            raise errors.UnexpectedStatus(
                response.status_code,
                b"Expected 'X-Result-Count' header for HEAD request, but it was not found.",
                response.url,
            )
        except ValueError:
            count_val = response.headers.get("x-result-count")
            msg = f"Expected 'X-Result-Count' header to be an integer, but got '{count_val}'."
            raise errors.UnexpectedStatus(response.status_code, msg.encode(), response.url)
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[int]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    customer_uuid: Union[Unset, UUID] = UNSET,
    environment_uuid: Union[Unset, UUID] = UNSET,
    finished_after: Union[Unset, datetime.datetime] = UNSET,
    finished_before: Union[Unset, datetime.datetime] = UNSET,
    format_: Union[Unset, DRValidationRunFormatEnum] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    verdict: Union[Unset, list[DRValidationVerdictEnum]] = UNSET,
) -> Response[int]:
    """Get number of items in the collection matching the request parameters.

    Args:
        customer_uuid (Union[Unset, UUID]):
        environment_uuid (Union[Unset, UUID]):
        finished_after (Union[Unset, datetime.datetime]):
        finished_before (Union[Unset, datetime.datetime]):
        format_ (Union[Unset, DRValidationRunFormatEnum]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        verdict (Union[Unset, list[DRValidationVerdictEnum]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[int]
    """

    kwargs = _get_kwargs(
        customer_uuid=customer_uuid,
        environment_uuid=environment_uuid,
        finished_after=finished_after,
        finished_before=finished_before,
        format_=format_,
        page=page,
        page_size=page_size,
        verdict=verdict,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    customer_uuid: Union[Unset, UUID] = UNSET,
    environment_uuid: Union[Unset, UUID] = UNSET,
    finished_after: Union[Unset, datetime.datetime] = UNSET,
    finished_before: Union[Unset, datetime.datetime] = UNSET,
    format_: Union[Unset, DRValidationRunFormatEnum] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    verdict: Union[Unset, list[DRValidationVerdictEnum]] = UNSET,
) -> int:
    """Get number of items in the collection matching the request parameters.

    Args:
        customer_uuid (Union[Unset, UUID]):
        environment_uuid (Union[Unset, UUID]):
        finished_after (Union[Unset, datetime.datetime]):
        finished_before (Union[Unset, datetime.datetime]):
        format_ (Union[Unset, DRValidationRunFormatEnum]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        verdict (Union[Unset, list[DRValidationVerdictEnum]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        int
    """

    return sync_detailed(
        client=client,
        customer_uuid=customer_uuid,
        environment_uuid=environment_uuid,
        finished_after=finished_after,
        finished_before=finished_before,
        format_=format_,
        page=page,
        page_size=page_size,
        verdict=verdict,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    customer_uuid: Union[Unset, UUID] = UNSET,
    environment_uuid: Union[Unset, UUID] = UNSET,
    finished_after: Union[Unset, datetime.datetime] = UNSET,
    finished_before: Union[Unset, datetime.datetime] = UNSET,
    format_: Union[Unset, DRValidationRunFormatEnum] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    verdict: Union[Unset, list[DRValidationVerdictEnum]] = UNSET,
) -> Response[int]:
    """Get number of items in the collection matching the request parameters.

    Args:
        customer_uuid (Union[Unset, UUID]):
        environment_uuid (Union[Unset, UUID]):
        finished_after (Union[Unset, datetime.datetime]):
        finished_before (Union[Unset, datetime.datetime]):
        format_ (Union[Unset, DRValidationRunFormatEnum]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        verdict (Union[Unset, list[DRValidationVerdictEnum]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[int]
    """

    kwargs = _get_kwargs(
        customer_uuid=customer_uuid,
        environment_uuid=environment_uuid,
        finished_after=finished_after,
        finished_before=finished_before,
        format_=format_,
        page=page,
        page_size=page_size,
        verdict=verdict,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    customer_uuid: Union[Unset, UUID] = UNSET,
    environment_uuid: Union[Unset, UUID] = UNSET,
    finished_after: Union[Unset, datetime.datetime] = UNSET,
    finished_before: Union[Unset, datetime.datetime] = UNSET,
    format_: Union[Unset, DRValidationRunFormatEnum] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    verdict: Union[Unset, list[DRValidationVerdictEnum]] = UNSET,
) -> int:
    """Get number of items in the collection matching the request parameters.

    Args:
        customer_uuid (Union[Unset, UUID]):
        environment_uuid (Union[Unset, UUID]):
        finished_after (Union[Unset, datetime.datetime]):
        finished_before (Union[Unset, datetime.datetime]):
        format_ (Union[Unset, DRValidationRunFormatEnum]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        verdict (Union[Unset, list[DRValidationVerdictEnum]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        int
    """

    return (
        await asyncio_detailed(
            client=client,
            customer_uuid=customer_uuid,
            environment_uuid=environment_uuid,
            finished_after=finished_after,
            finished_before=finished_before,
            format_=format_,
            page=page,
            page_size=page_size,
            verdict=verdict,
        )
    ).parsed
