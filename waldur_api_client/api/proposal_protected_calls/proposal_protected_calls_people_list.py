from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.call_person import CallPerson
from ...models.call_person_kind_enum import CallPersonKindEnum
from ...types import UNSET, Response, Unset
from ...utils import parse_link_header


def _get_kwargs(
    uuid: UUID,
    *,
    evaluator_role_uuid: Union[Unset, UUID] = UNSET,
    kind: Union[Unset, list[CallPersonKindEnum]] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    panel_uuid: Union[Unset, UUID] = UNSET,
    search_string: Union[Unset, str] = UNSET,
    user_uuid: Union[Unset, UUID] = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_evaluator_role_uuid: Union[Unset, str] = UNSET
    if not isinstance(evaluator_role_uuid, Unset):
        json_evaluator_role_uuid = str(evaluator_role_uuid)
    params["evaluator_role_uuid"] = json_evaluator_role_uuid

    json_kind: Union[Unset, list[str]] = UNSET
    if not isinstance(kind, Unset):
        json_kind = []
        for kind_item_data in kind:
            kind_item = kind_item_data.value
            json_kind.append(kind_item)

    params["kind"] = json_kind

    params["page"] = page

    params["page_size"] = page_size

    json_panel_uuid: Union[Unset, str] = UNSET
    if not isinstance(panel_uuid, Unset):
        json_panel_uuid = str(panel_uuid)
    params["panel_uuid"] = json_panel_uuid

    params["search_string"] = search_string

    json_user_uuid: Union[Unset, str] = UNSET
    if not isinstance(user_uuid, Unset):
        json_user_uuid = str(user_uuid)
    params["user_uuid"] = json_user_uuid

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/proposal-protected-calls/{uuid}/people/",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> list["CallPerson"]:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = CallPerson.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[list["CallPerson"]]:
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
    evaluator_role_uuid: Union[Unset, UUID] = UNSET,
    kind: Union[Unset, list[CallPersonKindEnum]] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    panel_uuid: Union[Unset, UUID] = UNSET,
    search_string: Union[Unset, str] = UNSET,
    user_uuid: Union[Unset, UUID] = UNSET,
) -> Response[list["CallPerson"]]:
    """List the call's people and their positions

     One row per person and position on the call: roles granted on the call or its rounds, the panel
    chairs and vice-chairs of the call, its rounds and its domain panels, domain panel members,
    evaluator roles held on its proposals, and expert contracts. Ordered by kind, scope and name.
    Positions are changed where they are managed, not here.

    Args:
        uuid (UUID):
        evaluator_role_uuid (Union[Unset, UUID]):
        kind (Union[Unset, list[CallPersonKindEnum]]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        panel_uuid (Union[Unset, UUID]):
        search_string (Union[Unset, str]):
        user_uuid (Union[Unset, UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list['CallPerson']]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        evaluator_role_uuid=evaluator_role_uuid,
        kind=kind,
        page=page,
        page_size=page_size,
        panel_uuid=panel_uuid,
        search_string=search_string,
        user_uuid=user_uuid,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    evaluator_role_uuid: Union[Unset, UUID] = UNSET,
    kind: Union[Unset, list[CallPersonKindEnum]] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    panel_uuid: Union[Unset, UUID] = UNSET,
    search_string: Union[Unset, str] = UNSET,
    user_uuid: Union[Unset, UUID] = UNSET,
) -> list["CallPerson"]:
    """List the call's people and their positions

     One row per person and position on the call: roles granted on the call or its rounds, the panel
    chairs and vice-chairs of the call, its rounds and its domain panels, domain panel members,
    evaluator roles held on its proposals, and expert contracts. Ordered by kind, scope and name.
    Positions are changed where they are managed, not here.

    Args:
        uuid (UUID):
        evaluator_role_uuid (Union[Unset, UUID]):
        kind (Union[Unset, list[CallPersonKindEnum]]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        panel_uuid (Union[Unset, UUID]):
        search_string (Union[Unset, str]):
        user_uuid (Union[Unset, UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['CallPerson']
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        evaluator_role_uuid=evaluator_role_uuid,
        kind=kind,
        page=page,
        page_size=page_size,
        panel_uuid=panel_uuid,
        search_string=search_string,
        user_uuid=user_uuid,
    ).parsed


async def asyncio_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    evaluator_role_uuid: Union[Unset, UUID] = UNSET,
    kind: Union[Unset, list[CallPersonKindEnum]] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    panel_uuid: Union[Unset, UUID] = UNSET,
    search_string: Union[Unset, str] = UNSET,
    user_uuid: Union[Unset, UUID] = UNSET,
) -> Response[list["CallPerson"]]:
    """List the call's people and their positions

     One row per person and position on the call: roles granted on the call or its rounds, the panel
    chairs and vice-chairs of the call, its rounds and its domain panels, domain panel members,
    evaluator roles held on its proposals, and expert contracts. Ordered by kind, scope and name.
    Positions are changed where they are managed, not here.

    Args:
        uuid (UUID):
        evaluator_role_uuid (Union[Unset, UUID]):
        kind (Union[Unset, list[CallPersonKindEnum]]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        panel_uuid (Union[Unset, UUID]):
        search_string (Union[Unset, str]):
        user_uuid (Union[Unset, UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list['CallPerson']]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        evaluator_role_uuid=evaluator_role_uuid,
        kind=kind,
        page=page,
        page_size=page_size,
        panel_uuid=panel_uuid,
        search_string=search_string,
        user_uuid=user_uuid,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    evaluator_role_uuid: Union[Unset, UUID] = UNSET,
    kind: Union[Unset, list[CallPersonKindEnum]] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    panel_uuid: Union[Unset, UUID] = UNSET,
    search_string: Union[Unset, str] = UNSET,
    user_uuid: Union[Unset, UUID] = UNSET,
) -> list["CallPerson"]:
    """List the call's people and their positions

     One row per person and position on the call: roles granted on the call or its rounds, the panel
    chairs and vice-chairs of the call, its rounds and its domain panels, domain panel members,
    evaluator roles held on its proposals, and expert contracts. Ordered by kind, scope and name.
    Positions are changed where they are managed, not here.

    Args:
        uuid (UUID):
        evaluator_role_uuid (Union[Unset, UUID]):
        kind (Union[Unset, list[CallPersonKindEnum]]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        panel_uuid (Union[Unset, UUID]):
        search_string (Union[Unset, str]):
        user_uuid (Union[Unset, UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['CallPerson']
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            evaluator_role_uuid=evaluator_role_uuid,
            kind=kind,
            page=page,
            page_size=page_size,
            panel_uuid=panel_uuid,
            search_string=search_string,
            user_uuid=user_uuid,
        )
    ).parsed


def sync_all(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    evaluator_role_uuid: Union[Unset, UUID] = UNSET,
    kind: Union[Unset, list[CallPersonKindEnum]] = UNSET,
    panel_uuid: Union[Unset, UUID] = UNSET,
    search_string: Union[Unset, str] = UNSET,
    user_uuid: Union[Unset, UUID] = UNSET,
) -> list["CallPerson"]:
    """Get All Pages

     Fetch all pages of paginated results. This function automatically handles pagination
     by following the 'next' link in the Link header until all results are retrieved.

     Note: page_size will be set to 100 (the maximum allowed) automatically.

    Args:
        uuid (UUID):
        evaluator_role_uuid (Union[Unset, UUID]):
        kind (Union[Unset, list[CallPersonKindEnum]]):
        panel_uuid (Union[Unset, UUID]):
        search_string (Union[Unset, str]):
        user_uuid (Union[Unset, UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['CallPerson']: Combined results from all pages
    """
    from urllib.parse import parse_qs, urlparse

    all_results: list[CallPerson] = []

    # Get initial request kwargs
    kwargs = _get_kwargs(
        uuid=uuid,
        evaluator_role_uuid=evaluator_role_uuid,
        kind=kind,
        panel_uuid=panel_uuid,
        search_string=search_string,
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
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    evaluator_role_uuid: Union[Unset, UUID] = UNSET,
    kind: Union[Unset, list[CallPersonKindEnum]] = UNSET,
    panel_uuid: Union[Unset, UUID] = UNSET,
    search_string: Union[Unset, str] = UNSET,
    user_uuid: Union[Unset, UUID] = UNSET,
) -> list["CallPerson"]:
    """Get All Pages (Async)

     Fetch all pages of paginated results asynchronously. This function automatically handles pagination
     by following the 'next' link in the Link header until all results are retrieved.

     Note: page_size will be set to 100 (the maximum allowed) automatically.

    Args:
        uuid (UUID):
        evaluator_role_uuid (Union[Unset, UUID]):
        kind (Union[Unset, list[CallPersonKindEnum]]):
        panel_uuid (Union[Unset, UUID]):
        search_string (Union[Unset, str]):
        user_uuid (Union[Unset, UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['CallPerson']: Combined results from all pages
    """
    from urllib.parse import parse_qs, urlparse

    all_results: list[CallPerson] = []

    # Get initial request kwargs
    kwargs = _get_kwargs(
        uuid=uuid,
        evaluator_role_uuid=evaluator_role_uuid,
        kind=kind,
        panel_uuid=panel_uuid,
        search_string=search_string,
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
