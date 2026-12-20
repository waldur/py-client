from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.panel_assignment_summary import PanelAssignmentSummary
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: UUID,
    *,
    panel_uuid: Union[Unset, UUID] = UNSET,
    round_uuid: UUID,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_panel_uuid: Union[Unset, str] = UNSET
    if not isinstance(panel_uuid, Unset):
        json_panel_uuid = str(panel_uuid)
    params["panel_uuid"] = json_panel_uuid

    json_round_uuid = str(round_uuid)
    params["round_uuid"] = json_round_uuid

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/proposal-protected-calls/{uuid}/assignment-summary/",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> PanelAssignmentSummary:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = PanelAssignmentSummary.from_dict(response.json())

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[PanelAssignmentSummary]:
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
    panel_uuid: Union[Unset, UUID] = UNSET,
    round_uuid: UUID,
) -> Response[PanelAssignmentSummary]:
    """Who holds a round's panel-based evaluator roles, per panel

     For one round and one panel (or every panel, for those overseeing the call): each of the panel's
    experts with their availability for the round, how many proposals of the round they hold the call's
    panel-member evaluator roles on (lead and second apart, against the call's workload limit) and the
    panel's proposals they hold one on; the panel's proposals short of a role's required holders or of
    its lead, or with picks waiting for approval; and the conflicts of interest recorded and not yet
    reviewed between the panel's experts and its proposals -- the last for those overseeing the call
    only, null for a chair. Open to those overseeing the call and to a panel's chair for their panel.
    Never lists a proposal the caller applies with.

    Args:
        uuid (UUID):
        panel_uuid (Union[Unset, UUID]):
        round_uuid (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PanelAssignmentSummary]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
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
    panel_uuid: Union[Unset, UUID] = UNSET,
    round_uuid: UUID,
) -> PanelAssignmentSummary:
    """Who holds a round's panel-based evaluator roles, per panel

     For one round and one panel (or every panel, for those overseeing the call): each of the panel's
    experts with their availability for the round, how many proposals of the round they hold the call's
    panel-member evaluator roles on (lead and second apart, against the call's workload limit) and the
    panel's proposals they hold one on; the panel's proposals short of a role's required holders or of
    its lead, or with picks waiting for approval; and the conflicts of interest recorded and not yet
    reviewed between the panel's experts and its proposals -- the last for those overseeing the call
    only, null for a chair. Open to those overseeing the call and to a panel's chair for their panel.
    Never lists a proposal the caller applies with.

    Args:
        uuid (UUID):
        panel_uuid (Union[Unset, UUID]):
        round_uuid (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PanelAssignmentSummary
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        panel_uuid=panel_uuid,
        round_uuid=round_uuid,
    ).parsed


async def asyncio_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    panel_uuid: Union[Unset, UUID] = UNSET,
    round_uuid: UUID,
) -> Response[PanelAssignmentSummary]:
    """Who holds a round's panel-based evaluator roles, per panel

     For one round and one panel (or every panel, for those overseeing the call): each of the panel's
    experts with their availability for the round, how many proposals of the round they hold the call's
    panel-member evaluator roles on (lead and second apart, against the call's workload limit) and the
    panel's proposals they hold one on; the panel's proposals short of a role's required holders or of
    its lead, or with picks waiting for approval; and the conflicts of interest recorded and not yet
    reviewed between the panel's experts and its proposals -- the last for those overseeing the call
    only, null for a chair. Open to those overseeing the call and to a panel's chair for their panel.
    Never lists a proposal the caller applies with.

    Args:
        uuid (UUID):
        panel_uuid (Union[Unset, UUID]):
        round_uuid (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PanelAssignmentSummary]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        panel_uuid=panel_uuid,
        round_uuid=round_uuid,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    panel_uuid: Union[Unset, UUID] = UNSET,
    round_uuid: UUID,
) -> PanelAssignmentSummary:
    """Who holds a round's panel-based evaluator roles, per panel

     For one round and one panel (or every panel, for those overseeing the call): each of the panel's
    experts with their availability for the round, how many proposals of the round they hold the call's
    panel-member evaluator roles on (lead and second apart, against the call's workload limit) and the
    panel's proposals they hold one on; the panel's proposals short of a role's required holders or of
    its lead, or with picks waiting for approval; and the conflicts of interest recorded and not yet
    reviewed between the panel's experts and its proposals -- the last for those overseeing the call
    only, null for a chair. Open to those overseeing the call and to a panel's chair for their panel.
    Never lists a proposal the caller applies with.

    Args:
        uuid (UUID):
        panel_uuid (Union[Unset, UUID]):
        round_uuid (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PanelAssignmentSummary
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            panel_uuid=panel_uuid,
            round_uuid=round_uuid,
        )
    ).parsed
