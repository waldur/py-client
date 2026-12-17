from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.environment_kind_enum import EnvironmentKindEnum
from ...models.infosystem_environment import InfosystemEnvironment
from ...models.infosystem_environment_o_enum import InfosystemEnvironmentOEnum
from ...models.infosystem_state_enum import InfosystemStateEnum
from ...types import UNSET, Response, Unset
from ...utils import parse_link_header


def _get_kwargs(
    *,
    customer_uuid: Union[Unset, UUID] = UNSET,
    infosystem_uuid: Union[Unset, UUID] = UNSET,
    kind: Union[Unset, list[EnvironmentKindEnum]] = UNSET,
    linked_project_uuid: Union[Unset, UUID] = UNSET,
    name: Union[Unset, str] = UNSET,
    o: Union[Unset, list[InfosystemEnvironmentOEnum]] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    project_uuid: Union[Unset, UUID] = UNSET,
    state: Union[Unset, list[InfosystemStateEnum]] = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_customer_uuid: Union[Unset, str] = UNSET
    if not isinstance(customer_uuid, Unset):
        json_customer_uuid = str(customer_uuid)
    params["customer_uuid"] = json_customer_uuid

    json_infosystem_uuid: Union[Unset, str] = UNSET
    if not isinstance(infosystem_uuid, Unset):
        json_infosystem_uuid = str(infosystem_uuid)
    params["infosystem_uuid"] = json_infosystem_uuid

    json_kind: Union[Unset, list[str]] = UNSET
    if not isinstance(kind, Unset):
        json_kind = []
        for kind_item_data in kind:
            kind_item = kind_item_data.value
            json_kind.append(kind_item)

    params["kind"] = json_kind

    json_linked_project_uuid: Union[Unset, str] = UNSET
    if not isinstance(linked_project_uuid, Unset):
        json_linked_project_uuid = str(linked_project_uuid)
    params["linked_project_uuid"] = json_linked_project_uuid

    params["name"] = name

    json_o: Union[Unset, list[str]] = UNSET
    if not isinstance(o, Unset):
        json_o = []
        for o_item_data in o:
            o_item = o_item_data.value
            json_o.append(o_item)

    params["o"] = json_o

    params["page"] = page

    params["page_size"] = page_size

    json_project_uuid: Union[Unset, str] = UNSET
    if not isinstance(project_uuid, Unset):
        json_project_uuid = str(project_uuid)
    params["project_uuid"] = json_project_uuid

    json_state: Union[Unset, list[str]] = UNSET
    if not isinstance(state, Unset):
        json_state = []
        for state_item_data in state:
            state_item = state_item_data.value
            json_state.append(state_item)

    params["state"] = json_state

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/infosystem-environments/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> list["InfosystemEnvironment"]:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = InfosystemEnvironment.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[list["InfosystemEnvironment"]]:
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
    infosystem_uuid: Union[Unset, UUID] = UNSET,
    kind: Union[Unset, list[EnvironmentKindEnum]] = UNSET,
    linked_project_uuid: Union[Unset, UUID] = UNSET,
    name: Union[Unset, str] = UNSET,
    o: Union[Unset, list[InfosystemEnvironmentOEnum]] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    project_uuid: Union[Unset, UUID] = UNSET,
    state: Union[Unset, list[InfosystemStateEnum]] = UNSET,
) -> Response[list["InfosystemEnvironment"]]:
    """
    Args:
        customer_uuid (Union[Unset, UUID]):
        infosystem_uuid (Union[Unset, UUID]):
        kind (Union[Unset, list[EnvironmentKindEnum]]):
        linked_project_uuid (Union[Unset, UUID]):
        name (Union[Unset, str]):
        o (Union[Unset, list[InfosystemEnvironmentOEnum]]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        project_uuid (Union[Unset, UUID]):
        state (Union[Unset, list[InfosystemStateEnum]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list['InfosystemEnvironment']]
    """

    kwargs = _get_kwargs(
        customer_uuid=customer_uuid,
        infosystem_uuid=infosystem_uuid,
        kind=kind,
        linked_project_uuid=linked_project_uuid,
        name=name,
        o=o,
        page=page,
        page_size=page_size,
        project_uuid=project_uuid,
        state=state,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    customer_uuid: Union[Unset, UUID] = UNSET,
    infosystem_uuid: Union[Unset, UUID] = UNSET,
    kind: Union[Unset, list[EnvironmentKindEnum]] = UNSET,
    linked_project_uuid: Union[Unset, UUID] = UNSET,
    name: Union[Unset, str] = UNSET,
    o: Union[Unset, list[InfosystemEnvironmentOEnum]] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    project_uuid: Union[Unset, UUID] = UNSET,
    state: Union[Unset, list[InfosystemStateEnum]] = UNSET,
) -> list["InfosystemEnvironment"]:
    """
    Args:
        customer_uuid (Union[Unset, UUID]):
        infosystem_uuid (Union[Unset, UUID]):
        kind (Union[Unset, list[EnvironmentKindEnum]]):
        linked_project_uuid (Union[Unset, UUID]):
        name (Union[Unset, str]):
        o (Union[Unset, list[InfosystemEnvironmentOEnum]]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        project_uuid (Union[Unset, UUID]):
        state (Union[Unset, list[InfosystemStateEnum]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['InfosystemEnvironment']
    """

    return sync_detailed(
        client=client,
        customer_uuid=customer_uuid,
        infosystem_uuid=infosystem_uuid,
        kind=kind,
        linked_project_uuid=linked_project_uuid,
        name=name,
        o=o,
        page=page,
        page_size=page_size,
        project_uuid=project_uuid,
        state=state,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    customer_uuid: Union[Unset, UUID] = UNSET,
    infosystem_uuid: Union[Unset, UUID] = UNSET,
    kind: Union[Unset, list[EnvironmentKindEnum]] = UNSET,
    linked_project_uuid: Union[Unset, UUID] = UNSET,
    name: Union[Unset, str] = UNSET,
    o: Union[Unset, list[InfosystemEnvironmentOEnum]] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    project_uuid: Union[Unset, UUID] = UNSET,
    state: Union[Unset, list[InfosystemStateEnum]] = UNSET,
) -> Response[list["InfosystemEnvironment"]]:
    """
    Args:
        customer_uuid (Union[Unset, UUID]):
        infosystem_uuid (Union[Unset, UUID]):
        kind (Union[Unset, list[EnvironmentKindEnum]]):
        linked_project_uuid (Union[Unset, UUID]):
        name (Union[Unset, str]):
        o (Union[Unset, list[InfosystemEnvironmentOEnum]]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        project_uuid (Union[Unset, UUID]):
        state (Union[Unset, list[InfosystemStateEnum]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list['InfosystemEnvironment']]
    """

    kwargs = _get_kwargs(
        customer_uuid=customer_uuid,
        infosystem_uuid=infosystem_uuid,
        kind=kind,
        linked_project_uuid=linked_project_uuid,
        name=name,
        o=o,
        page=page,
        page_size=page_size,
        project_uuid=project_uuid,
        state=state,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    customer_uuid: Union[Unset, UUID] = UNSET,
    infosystem_uuid: Union[Unset, UUID] = UNSET,
    kind: Union[Unset, list[EnvironmentKindEnum]] = UNSET,
    linked_project_uuid: Union[Unset, UUID] = UNSET,
    name: Union[Unset, str] = UNSET,
    o: Union[Unset, list[InfosystemEnvironmentOEnum]] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    project_uuid: Union[Unset, UUID] = UNSET,
    state: Union[Unset, list[InfosystemStateEnum]] = UNSET,
) -> list["InfosystemEnvironment"]:
    """
    Args:
        customer_uuid (Union[Unset, UUID]):
        infosystem_uuid (Union[Unset, UUID]):
        kind (Union[Unset, list[EnvironmentKindEnum]]):
        linked_project_uuid (Union[Unset, UUID]):
        name (Union[Unset, str]):
        o (Union[Unset, list[InfosystemEnvironmentOEnum]]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        project_uuid (Union[Unset, UUID]):
        state (Union[Unset, list[InfosystemStateEnum]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['InfosystemEnvironment']
    """

    return (
        await asyncio_detailed(
            client=client,
            customer_uuid=customer_uuid,
            infosystem_uuid=infosystem_uuid,
            kind=kind,
            linked_project_uuid=linked_project_uuid,
            name=name,
            o=o,
            page=page,
            page_size=page_size,
            project_uuid=project_uuid,
            state=state,
        )
    ).parsed


def sync_all(
    *,
    client: AuthenticatedClient,
    customer_uuid: Union[Unset, UUID] = UNSET,
    infosystem_uuid: Union[Unset, UUID] = UNSET,
    kind: Union[Unset, list[EnvironmentKindEnum]] = UNSET,
    linked_project_uuid: Union[Unset, UUID] = UNSET,
    name: Union[Unset, str] = UNSET,
    o: Union[Unset, list[InfosystemEnvironmentOEnum]] = UNSET,
    project_uuid: Union[Unset, UUID] = UNSET,
    state: Union[Unset, list[InfosystemStateEnum]] = UNSET,
) -> list["InfosystemEnvironment"]:
    """Get All Pages

     Fetch all pages of paginated results. This function automatically handles pagination
     by following the 'next' link in the Link header until all results are retrieved.

     Note: page_size will be set to 100 (the maximum allowed) automatically.

    Args:
        customer_uuid (Union[Unset, UUID]):
        infosystem_uuid (Union[Unset, UUID]):
        kind (Union[Unset, list[EnvironmentKindEnum]]):
        linked_project_uuid (Union[Unset, UUID]):
        name (Union[Unset, str]):
        o (Union[Unset, list[InfosystemEnvironmentOEnum]]):
        project_uuid (Union[Unset, UUID]):
        state (Union[Unset, list[InfosystemStateEnum]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['InfosystemEnvironment']: Combined results from all pages
    """
    from urllib.parse import parse_qs, urlparse

    all_results: list[InfosystemEnvironment] = []

    # Get initial request kwargs
    kwargs = _get_kwargs(
        customer_uuid=customer_uuid,
        infosystem_uuid=infosystem_uuid,
        kind=kind,
        linked_project_uuid=linked_project_uuid,
        name=name,
        o=o,
        project_uuid=project_uuid,
        state=state,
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
    infosystem_uuid: Union[Unset, UUID] = UNSET,
    kind: Union[Unset, list[EnvironmentKindEnum]] = UNSET,
    linked_project_uuid: Union[Unset, UUID] = UNSET,
    name: Union[Unset, str] = UNSET,
    o: Union[Unset, list[InfosystemEnvironmentOEnum]] = UNSET,
    project_uuid: Union[Unset, UUID] = UNSET,
    state: Union[Unset, list[InfosystemStateEnum]] = UNSET,
) -> list["InfosystemEnvironment"]:
    """Get All Pages (Async)

     Fetch all pages of paginated results asynchronously. This function automatically handles pagination
     by following the 'next' link in the Link header until all results are retrieved.

     Note: page_size will be set to 100 (the maximum allowed) automatically.

    Args:
        customer_uuid (Union[Unset, UUID]):
        infosystem_uuid (Union[Unset, UUID]):
        kind (Union[Unset, list[EnvironmentKindEnum]]):
        linked_project_uuid (Union[Unset, UUID]):
        name (Union[Unset, str]):
        o (Union[Unset, list[InfosystemEnvironmentOEnum]]):
        project_uuid (Union[Unset, UUID]):
        state (Union[Unset, list[InfosystemStateEnum]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['InfosystemEnvironment']: Combined results from all pages
    """
    from urllib.parse import parse_qs, urlparse

    all_results: list[InfosystemEnvironment] = []

    # Get initial request kwargs
    kwargs = _get_kwargs(
        customer_uuid=customer_uuid,
        infosystem_uuid=infosystem_uuid,
        kind=kind,
        linked_project_uuid=linked_project_uuid,
        name=name,
        o=o,
        project_uuid=project_uuid,
        state=state,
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
