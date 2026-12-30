from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.server_component_usage import ServerComponentUsage
from ...types import UNSET, Response, Unset
from ...utils import parse_link_header


def _get_kwargs(
    *,
    billing_period_month: Union[Unset, float] = UNSET,
    billing_period_year: Union[Unset, float] = UNSET,
    component_type: Union[Unset, str] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    plan_uuid: Union[Unset, UUID] = UNSET,
    resource_uuid: Union[Unset, UUID] = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["billing_period_month"] = billing_period_month

    params["billing_period_year"] = billing_period_year

    params["component_type"] = component_type

    params["page"] = page

    params["page_size"] = page_size

    json_plan_uuid: Union[Unset, str] = UNSET
    if not isinstance(plan_uuid, Unset):
        json_plan_uuid = str(plan_uuid)
    params["plan_uuid"] = json_plan_uuid

    json_resource_uuid: Union[Unset, str] = UNSET
    if not isinstance(resource_uuid, Unset):
        json_resource_uuid = str(resource_uuid)
    params["resource_uuid"] = json_resource_uuid

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/marketplace-openstack-server-usages/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> list["ServerComponentUsage"]:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = ServerComponentUsage.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[list["ServerComponentUsage"]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    billing_period_month: Union[Unset, float] = UNSET,
    billing_period_year: Union[Unset, float] = UNSET,
    component_type: Union[Unset, str] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    plan_uuid: Union[Unset, UUID] = UNSET,
    resource_uuid: Union[Unset, UUID] = UNSET,
) -> Response[list["ServerComponentUsage"]]:
    """
    Args:
        billing_period_month (Union[Unset, float]):
        billing_period_year (Union[Unset, float]):
        component_type (Union[Unset, str]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        plan_uuid (Union[Unset, UUID]):
        resource_uuid (Union[Unset, UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list['ServerComponentUsage']]
    """

    kwargs = _get_kwargs(
        billing_period_month=billing_period_month,
        billing_period_year=billing_period_year,
        component_type=component_type,
        page=page,
        page_size=page_size,
        plan_uuid=plan_uuid,
        resource_uuid=resource_uuid,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    billing_period_month: Union[Unset, float] = UNSET,
    billing_period_year: Union[Unset, float] = UNSET,
    component_type: Union[Unset, str] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    plan_uuid: Union[Unset, UUID] = UNSET,
    resource_uuid: Union[Unset, UUID] = UNSET,
) -> list["ServerComponentUsage"]:
    """
    Args:
        billing_period_month (Union[Unset, float]):
        billing_period_year (Union[Unset, float]):
        component_type (Union[Unset, str]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        plan_uuid (Union[Unset, UUID]):
        resource_uuid (Union[Unset, UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['ServerComponentUsage']
    """

    return sync_detailed(
        client=client,
        billing_period_month=billing_period_month,
        billing_period_year=billing_period_year,
        component_type=component_type,
        page=page,
        page_size=page_size,
        plan_uuid=plan_uuid,
        resource_uuid=resource_uuid,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    billing_period_month: Union[Unset, float] = UNSET,
    billing_period_year: Union[Unset, float] = UNSET,
    component_type: Union[Unset, str] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    plan_uuid: Union[Unset, UUID] = UNSET,
    resource_uuid: Union[Unset, UUID] = UNSET,
) -> Response[list["ServerComponentUsage"]]:
    """
    Args:
        billing_period_month (Union[Unset, float]):
        billing_period_year (Union[Unset, float]):
        component_type (Union[Unset, str]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        plan_uuid (Union[Unset, UUID]):
        resource_uuid (Union[Unset, UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list['ServerComponentUsage']]
    """

    kwargs = _get_kwargs(
        billing_period_month=billing_period_month,
        billing_period_year=billing_period_year,
        component_type=component_type,
        page=page,
        page_size=page_size,
        plan_uuid=plan_uuid,
        resource_uuid=resource_uuid,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    billing_period_month: Union[Unset, float] = UNSET,
    billing_period_year: Union[Unset, float] = UNSET,
    component_type: Union[Unset, str] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    plan_uuid: Union[Unset, UUID] = UNSET,
    resource_uuid: Union[Unset, UUID] = UNSET,
) -> list["ServerComponentUsage"]:
    """
    Args:
        billing_period_month (Union[Unset, float]):
        billing_period_year (Union[Unset, float]):
        component_type (Union[Unset, str]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        plan_uuid (Union[Unset, UUID]):
        resource_uuid (Union[Unset, UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['ServerComponentUsage']
    """

    return (
        await asyncio_detailed(
            client=client,
            billing_period_month=billing_period_month,
            billing_period_year=billing_period_year,
            component_type=component_type,
            page=page,
            page_size=page_size,
            plan_uuid=plan_uuid,
            resource_uuid=resource_uuid,
        )
    ).parsed


def sync_all(
    *,
    client: AuthenticatedClient,
    billing_period_month: Union[Unset, float] = UNSET,
    billing_period_year: Union[Unset, float] = UNSET,
    component_type: Union[Unset, str] = UNSET,
    plan_uuid: Union[Unset, UUID] = UNSET,
    resource_uuid: Union[Unset, UUID] = UNSET,
) -> list["ServerComponentUsage"]:
    """Get All Pages

     Fetch all pages of paginated results. This function automatically handles pagination
     by following the 'next' link in the Link header until all results are retrieved.

     Note: page_size will be set to 100 (the maximum allowed) automatically.

    Args:
        billing_period_month (Union[Unset, float]):
        billing_period_year (Union[Unset, float]):
        component_type (Union[Unset, str]):
        plan_uuid (Union[Unset, UUID]):
        resource_uuid (Union[Unset, UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['ServerComponentUsage']: Combined results from all pages
    """
    from urllib.parse import parse_qs, urlparse

    all_results: list[ServerComponentUsage] = []

    # Get initial request kwargs
    kwargs = _get_kwargs(
        billing_period_month=billing_period_month,
        billing_period_year=billing_period_year,
        component_type=component_type,
        plan_uuid=plan_uuid,
        resource_uuid=resource_uuid,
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
    billing_period_month: Union[Unset, float] = UNSET,
    billing_period_year: Union[Unset, float] = UNSET,
    component_type: Union[Unset, str] = UNSET,
    plan_uuid: Union[Unset, UUID] = UNSET,
    resource_uuid: Union[Unset, UUID] = UNSET,
) -> list["ServerComponentUsage"]:
    """Get All Pages (Async)

     Fetch all pages of paginated results asynchronously. This function automatically handles pagination
     by following the 'next' link in the Link header until all results are retrieved.

     Note: page_size will be set to 100 (the maximum allowed) automatically.

    Args:
        billing_period_month (Union[Unset, float]):
        billing_period_year (Union[Unset, float]):
        component_type (Union[Unset, str]):
        plan_uuid (Union[Unset, UUID]):
        resource_uuid (Union[Unset, UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['ServerComponentUsage']: Combined results from all pages
    """
    from urllib.parse import parse_qs, urlparse

    all_results: list[ServerComponentUsage] = []

    # Get initial request kwargs
    kwargs = _get_kwargs(
        billing_period_month=billing_period_month,
        billing_period_year=billing_period_year,
        component_type=component_type,
        plan_uuid=plan_uuid,
        resource_uuid=resource_uuid,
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
