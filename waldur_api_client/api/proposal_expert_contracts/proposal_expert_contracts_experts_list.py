from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.expert_contract_row import ExpertContractRow
from ...types import UNSET, Response, Unset
from ...utils import parse_link_header


def _get_kwargs(
    *,
    call_uuid: UUID,
    for_whole_call: Union[Unset, bool] = UNSET,
    has_access: Union[Unset, bool] = UNSET,
    is_signed: Union[Unset, bool] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    query: Union[Unset, str] = UNSET,
    round_uuid: Union[Unset, UUID] = UNSET,
    user_uuid: Union[Unset, UUID] = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_call_uuid = str(call_uuid)
    params["call_uuid"] = json_call_uuid

    params["for_whole_call"] = for_whole_call

    params["has_access"] = has_access

    params["is_signed"] = is_signed

    params["page"] = page

    params["page_size"] = page_size

    params["query"] = query

    json_round_uuid: Union[Unset, str] = UNSET
    if not isinstance(round_uuid, Unset):
        json_round_uuid = str(round_uuid)
    params["round_uuid"] = json_round_uuid

    json_user_uuid: Union[Unset, str] = UNSET
    if not isinstance(user_uuid, Unset):
        json_user_uuid = str(user_uuid)
    params["user_uuid"] = json_user_uuid

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/proposal-expert-contracts/experts/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> list["ExpertContractRow"]:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = ExpertContractRow.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[list["ExpertContractRow"]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    call_uuid: UUID,
    for_whole_call: Union[Unset, bool] = UNSET,
    has_access: Union[Unset, bool] = UNSET,
    is_signed: Union[Unset, bool] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    query: Union[Unset, str] = UNSET,
    round_uuid: Union[Unset, UUID] = UNSET,
    user_uuid: Union[Unset, UUID] = UNSET,
) -> Response[list["ExpertContractRow"]]:
    """A call's experts and their contracts, per round

     Every expert named on the call -- a panel member or reviewer of the call or of a round, a panel
    chair or vice-chair, the holder of an evaluator role on one of its proposals -- or with a contract
    recorded, one row per round: what they were named for there, the contract covering it with each
    party's signature, and whether their assignments still wait for it (``pending``). For the call's
    managers.

    Args:
        call_uuid (UUID):
        for_whole_call (Union[Unset, bool]):
        has_access (Union[Unset, bool]):
        is_signed (Union[Unset, bool]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        query (Union[Unset, str]):
        round_uuid (Union[Unset, UUID]):
        user_uuid (Union[Unset, UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list['ExpertContractRow']]
    """

    kwargs = _get_kwargs(
        call_uuid=call_uuid,
        for_whole_call=for_whole_call,
        has_access=has_access,
        is_signed=is_signed,
        page=page,
        page_size=page_size,
        query=query,
        round_uuid=round_uuid,
        user_uuid=user_uuid,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    call_uuid: UUID,
    for_whole_call: Union[Unset, bool] = UNSET,
    has_access: Union[Unset, bool] = UNSET,
    is_signed: Union[Unset, bool] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    query: Union[Unset, str] = UNSET,
    round_uuid: Union[Unset, UUID] = UNSET,
    user_uuid: Union[Unset, UUID] = UNSET,
) -> list["ExpertContractRow"]:
    """A call's experts and their contracts, per round

     Every expert named on the call -- a panel member or reviewer of the call or of a round, a panel
    chair or vice-chair, the holder of an evaluator role on one of its proposals -- or with a contract
    recorded, one row per round: what they were named for there, the contract covering it with each
    party's signature, and whether their assignments still wait for it (``pending``). For the call's
    managers.

    Args:
        call_uuid (UUID):
        for_whole_call (Union[Unset, bool]):
        has_access (Union[Unset, bool]):
        is_signed (Union[Unset, bool]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        query (Union[Unset, str]):
        round_uuid (Union[Unset, UUID]):
        user_uuid (Union[Unset, UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['ExpertContractRow']
    """

    return sync_detailed(
        client=client,
        call_uuid=call_uuid,
        for_whole_call=for_whole_call,
        has_access=has_access,
        is_signed=is_signed,
        page=page,
        page_size=page_size,
        query=query,
        round_uuid=round_uuid,
        user_uuid=user_uuid,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    call_uuid: UUID,
    for_whole_call: Union[Unset, bool] = UNSET,
    has_access: Union[Unset, bool] = UNSET,
    is_signed: Union[Unset, bool] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    query: Union[Unset, str] = UNSET,
    round_uuid: Union[Unset, UUID] = UNSET,
    user_uuid: Union[Unset, UUID] = UNSET,
) -> Response[list["ExpertContractRow"]]:
    """A call's experts and their contracts, per round

     Every expert named on the call -- a panel member or reviewer of the call or of a round, a panel
    chair or vice-chair, the holder of an evaluator role on one of its proposals -- or with a contract
    recorded, one row per round: what they were named for there, the contract covering it with each
    party's signature, and whether their assignments still wait for it (``pending``). For the call's
    managers.

    Args:
        call_uuid (UUID):
        for_whole_call (Union[Unset, bool]):
        has_access (Union[Unset, bool]):
        is_signed (Union[Unset, bool]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        query (Union[Unset, str]):
        round_uuid (Union[Unset, UUID]):
        user_uuid (Union[Unset, UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list['ExpertContractRow']]
    """

    kwargs = _get_kwargs(
        call_uuid=call_uuid,
        for_whole_call=for_whole_call,
        has_access=has_access,
        is_signed=is_signed,
        page=page,
        page_size=page_size,
        query=query,
        round_uuid=round_uuid,
        user_uuid=user_uuid,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    call_uuid: UUID,
    for_whole_call: Union[Unset, bool] = UNSET,
    has_access: Union[Unset, bool] = UNSET,
    is_signed: Union[Unset, bool] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    query: Union[Unset, str] = UNSET,
    round_uuid: Union[Unset, UUID] = UNSET,
    user_uuid: Union[Unset, UUID] = UNSET,
) -> list["ExpertContractRow"]:
    """A call's experts and their contracts, per round

     Every expert named on the call -- a panel member or reviewer of the call or of a round, a panel
    chair or vice-chair, the holder of an evaluator role on one of its proposals -- or with a contract
    recorded, one row per round: what they were named for there, the contract covering it with each
    party's signature, and whether their assignments still wait for it (``pending``). For the call's
    managers.

    Args:
        call_uuid (UUID):
        for_whole_call (Union[Unset, bool]):
        has_access (Union[Unset, bool]):
        is_signed (Union[Unset, bool]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        query (Union[Unset, str]):
        round_uuid (Union[Unset, UUID]):
        user_uuid (Union[Unset, UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['ExpertContractRow']
    """

    return (
        await asyncio_detailed(
            client=client,
            call_uuid=call_uuid,
            for_whole_call=for_whole_call,
            has_access=has_access,
            is_signed=is_signed,
            page=page,
            page_size=page_size,
            query=query,
            round_uuid=round_uuid,
            user_uuid=user_uuid,
        )
    ).parsed


def sync_all(
    *,
    client: AuthenticatedClient,
    call_uuid: UUID,
    for_whole_call: Union[Unset, bool] = UNSET,
    has_access: Union[Unset, bool] = UNSET,
    is_signed: Union[Unset, bool] = UNSET,
    query: Union[Unset, str] = UNSET,
    round_uuid: Union[Unset, UUID] = UNSET,
    user_uuid: Union[Unset, UUID] = UNSET,
) -> list["ExpertContractRow"]:
    """Get All Pages

     Fetch all pages of paginated results. This function automatically handles pagination
     by following the 'next' link in the Link header until all results are retrieved.

     Note: page_size will be set to 100 (the maximum allowed) automatically.

    Args:
        call_uuid (UUID):
        for_whole_call (Union[Unset, bool]):
        has_access (Union[Unset, bool]):
        is_signed (Union[Unset, bool]):
        query (Union[Unset, str]):
        round_uuid (Union[Unset, UUID]):
        user_uuid (Union[Unset, UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['ExpertContractRow']: Combined results from all pages
    """
    from urllib.parse import parse_qs, urlparse

    all_results: list[ExpertContractRow] = []

    # Get initial request kwargs
    kwargs = _get_kwargs(
        call_uuid=call_uuid,
        for_whole_call=for_whole_call,
        has_access=has_access,
        is_signed=is_signed,
        query=query,
        round_uuid=round_uuid,
        user_uuid=user_uuid,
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
    call_uuid: UUID,
    for_whole_call: Union[Unset, bool] = UNSET,
    has_access: Union[Unset, bool] = UNSET,
    is_signed: Union[Unset, bool] = UNSET,
    query: Union[Unset, str] = UNSET,
    round_uuid: Union[Unset, UUID] = UNSET,
    user_uuid: Union[Unset, UUID] = UNSET,
) -> list["ExpertContractRow"]:
    """Get All Pages (Async)

     Fetch all pages of paginated results asynchronously. This function automatically handles pagination
     by following the 'next' link in the Link header until all results are retrieved.

     Note: page_size will be set to 100 (the maximum allowed) automatically.

    Args:
        call_uuid (UUID):
        for_whole_call (Union[Unset, bool]):
        has_access (Union[Unset, bool]):
        is_signed (Union[Unset, bool]):
        query (Union[Unset, str]):
        round_uuid (Union[Unset, UUID]):
        user_uuid (Union[Unset, UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['ExpertContractRow']: Combined results from all pages
    """
    from urllib.parse import parse_qs, urlparse

    all_results: list[ExpertContractRow] = []

    # Get initial request kwargs
    kwargs = _get_kwargs(
        call_uuid=call_uuid,
        for_whole_call=for_whole_call,
        has_access=has_access,
        is_signed=is_signed,
        query=query,
        round_uuid=round_uuid,
        user_uuid=user_uuid,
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
