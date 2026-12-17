import datetime
from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.dr_validation_run import DRValidationRun
from ...models.dr_validation_run_format_enum import DRValidationRunFormatEnum
from ...models.dr_validation_verdict_enum import DRValidationVerdictEnum
from ...types import UNSET, Response, Unset
from ...utils import parse_link_header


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
        "method": "get",
        "url": "/api/infosystem-dr-validations/",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> list["DRValidationRun"]:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = DRValidationRun.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[list["DRValidationRun"]]:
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
) -> Response[list["DRValidationRun"]]:
    """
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
        Response[list['DRValidationRun']]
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
) -> list["DRValidationRun"]:
    """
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
        list['DRValidationRun']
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
) -> Response[list["DRValidationRun"]]:
    """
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
        Response[list['DRValidationRun']]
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
) -> list["DRValidationRun"]:
    """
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
        list['DRValidationRun']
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


def sync_all(
    *,
    client: AuthenticatedClient,
    customer_uuid: Union[Unset, UUID] = UNSET,
    environment_uuid: Union[Unset, UUID] = UNSET,
    finished_after: Union[Unset, datetime.datetime] = UNSET,
    finished_before: Union[Unset, datetime.datetime] = UNSET,
    format_: Union[Unset, DRValidationRunFormatEnum] = UNSET,
    verdict: Union[Unset, list[DRValidationVerdictEnum]] = UNSET,
) -> list["DRValidationRun"]:
    """Get All Pages

     Fetch all pages of paginated results. This function automatically handles pagination
     by following the 'next' link in the Link header until all results are retrieved.

     Note: page_size will be set to 100 (the maximum allowed) automatically.

    Args:
        customer_uuid (Union[Unset, UUID]):
        environment_uuid (Union[Unset, UUID]):
        finished_after (Union[Unset, datetime.datetime]):
        finished_before (Union[Unset, datetime.datetime]):
        format_ (Union[Unset, DRValidationRunFormatEnum]):
        verdict (Union[Unset, list[DRValidationVerdictEnum]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['DRValidationRun']: Combined results from all pages
    """
    from urllib.parse import parse_qs, urlparse

    all_results: list[DRValidationRun] = []

    # Get initial request kwargs
    kwargs = _get_kwargs(
        customer_uuid=customer_uuid,
        environment_uuid=environment_uuid,
        finished_after=finished_after,
        finished_before=finished_before,
        format_=format_,
        verdict=verdict,
    )

    # Set page_size to maximum
    if "params" not in kwargs:
        kwargs["params"] = {}
    kwargs["params"]["page_size"] = 100

    # Make initial request
    response = client.get_httpx_client().request(**kwargs)
    parsed_response = _parse_response(client=client, response=response)

    if parsed_response:
        all_results.extend(parsed_response)

    # Follow pagination links
    while True:
        link_header = response.headers.get("Link", "")
        links = parse_link_header(link_header)

        if "next" not in links:
            break

        # Extract page number from next URL
        next_url = links["next"]
        parsed_url = urlparse(next_url)
        next_params = parse_qs(parsed_url.query)

        if "page" not in next_params:
            break

        # Update only the page parameter, keep all other params
        page_number = next_params["page"][0]
        kwargs["params"]["page"] = page_number

        # Fetch next page
        response = client.get_httpx_client().request(**kwargs)
        parsed_response = _parse_response(client=client, response=response)

        if parsed_response:
            all_results.extend(parsed_response)

    return all_results


async def asyncio_all(
    *,
    client: AuthenticatedClient,
    customer_uuid: Union[Unset, UUID] = UNSET,
    environment_uuid: Union[Unset, UUID] = UNSET,
    finished_after: Union[Unset, datetime.datetime] = UNSET,
    finished_before: Union[Unset, datetime.datetime] = UNSET,
    format_: Union[Unset, DRValidationRunFormatEnum] = UNSET,
    verdict: Union[Unset, list[DRValidationVerdictEnum]] = UNSET,
) -> list["DRValidationRun"]:
    """Get All Pages (Async)

     Fetch all pages of paginated results asynchronously. This function automatically handles pagination
     by following the 'next' link in the Link header until all results are retrieved.

     Note: page_size will be set to 100 (the maximum allowed) automatically.

    Args:
        customer_uuid (Union[Unset, UUID]):
        environment_uuid (Union[Unset, UUID]):
        finished_after (Union[Unset, datetime.datetime]):
        finished_before (Union[Unset, datetime.datetime]):
        format_ (Union[Unset, DRValidationRunFormatEnum]):
        verdict (Union[Unset, list[DRValidationVerdictEnum]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['DRValidationRun']: Combined results from all pages
    """
    from urllib.parse import parse_qs, urlparse

    all_results: list[DRValidationRun] = []

    # Get initial request kwargs
    kwargs = _get_kwargs(
        customer_uuid=customer_uuid,
        environment_uuid=environment_uuid,
        finished_after=finished_after,
        finished_before=finished_before,
        format_=format_,
        verdict=verdict,
    )

    # Set page_size to maximum
    if "params" not in kwargs:
        kwargs["params"] = {}
    kwargs["params"]["page_size"] = 100

    # Make initial request
    response = await client.get_async_httpx_client().request(**kwargs)
    parsed_response = _parse_response(client=client, response=response)

    if parsed_response:
        all_results.extend(parsed_response)

    # Follow pagination links
    while True:
        link_header = response.headers.get("Link", "")
        links = parse_link_header(link_header)

        if "next" not in links:
            break

        # Extract page number from next URL
        next_url = links["next"]
        parsed_url = urlparse(next_url)
        next_params = parse_qs(parsed_url.query)

        if "page" not in next_params:
            break

        # Update only the page parameter, keep all other params
        page_number = next_params["page"][0]
        kwargs["params"]["page"] = page_number

        # Fetch next page
        response = await client.get_async_httpx_client().request(**kwargs)
        parsed_response = _parse_response(client=client, response=response)

        if parsed_response:
            all_results.extend(parsed_response)

    return all_results
