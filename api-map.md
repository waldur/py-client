# Waldur API — API Map

Endpoints organized by domain. Each endpoint is available as:
`waldur_api_client.api.<domain>.<operation_id>.sync(client=client, ...)`

---

## _matrix
Module: `waldur_api_client.api._matrix`

- `_matrix_app_v1_ping` POST `/_matrix/app/v1/ping` — Matrix Application Service ping (no params)
- `_matrix_app_v1_transactions_update` PUT `/_matrix/app/v1/transactions/{txn_id}` — Matrix Application Service transaction webhook (path: txn_id)

## access-subnets
Module: `waldur_api_client.api.access_subnets`

- `access_subnets_list` GET `/api/access-subnets/` — List access subnets (8 query params)
- `access_subnets_count` HEAD `/api/access-subnets/` — List access subnets (8 query params)
- `access_subnets_create` POST `/api/access-subnets/` — Create an access subnet (request body)
- `access_subnets_resource_impact_retrieve` GET `/api/access-subnets/resource_impact/` — Show which resources the access subnets reach (2 query params)
- `access_subnets_resource_impact_count` HEAD `/api/access-subnets/resource_impact/` — Show which resources the access subnets reach (2 query params)
- `access_subnets_retrieve` GET `/api/access-subnets/{uuid}/` — Retrieve access subnet (path: uuid)
- `access_subnets_update` PUT `/api/access-subnets/{uuid}/` — Update an access subnet (path: uuid | request body)
- `access_subnets_partial_update` PATCH `/api/access-subnets/{uuid}/` — Partially update an access subnet (path: uuid | request body)
- `access_subnets_destroy` DELETE `/api/access-subnets/{uuid}/` — Delete an access subnet (path: uuid)

## admin
Module: `waldur_api_client.api.admin`

- `admin_arrow_billing_sync_items_list` GET `/api/admin/arrow/billing-sync-items/` (8 query params)
- `admin_arrow_billing_sync_items_count` HEAD `/api/admin/arrow/billing-sync-items/` — Get number of items in the collection matching the request parameters (8 query params)
- `admin_arrow_billing_sync_items_retrieve` GET `/api/admin/arrow/billing-sync-items/{uuid}/` (path: uuid)
- `admin_arrow_billing_syncs_list` GET `/api/admin/arrow/billing-syncs/` (10 query params)
- `admin_arrow_billing_syncs_count` HEAD `/api/admin/arrow/billing-syncs/` — Get number of items in the collection matching the request parameters (10 query params)
- `admin_arrow_billing_syncs_billing_changes` POST `/api/admin/arrow/billing-syncs/billing_changes/` — Start an Arrow billing action as a background job that reports the invoice items it creates, changes or deletes (request body)
- `admin_arrow_billing_syncs_billing_changes_job_retrieve` GET `/api/admin/arrow/billing-syncs/billing_changes_job/` — State and report of a Billing changes job (1 query param)
- `admin_arrow_billing_syncs_billing_changes_job_count` HEAD `/api/admin/arrow/billing-syncs/billing_changes_job/` — Get number of items in the collection matching the request parameters (1 query param)
- `admin_arrow_billing_syncs_cleanup_consumption` POST `/api/admin/arrow/billing-syncs/cleanup_consumption/` — Delete consumption records with optional dry-run preview (request body)
- `admin_arrow_billing_syncs_consumption_statistics_retrieve` GET `/api/admin/arrow/billing-syncs/consumption_statistics/` — Get consumption statistics (no params)
- `admin_arrow_billing_syncs_consumption_statistics_count` HEAD `/api/admin/arrow/billing-syncs/consumption_statistics/` — Get number of items in the collection matching the request parameters (no params)
- `admin_arrow_billing_syncs_consumption_status_retrieve` GET `/api/admin/arrow/billing-syncs/consumption_status/` — Get current consumption sync status (no params)
- `admin_arrow_billing_syncs_consumption_status_count` HEAD `/api/admin/arrow/billing-syncs/consumption_status/` — Get number of items in the collection matching the request parameters (no params)
- `admin_arrow_billing_syncs_fetch_billing_export` POST `/api/admin/arrow/billing-syncs/fetch_billing_export/` — Fetch raw billing export from Arrow API (request body)
- `admin_arrow_billing_syncs_fetch_consumption` POST `/api/admin/arrow/billing-syncs/fetch_consumption/` — Fetch raw consumption data from Arrow API (request body)
- `admin_arrow_billing_syncs_fetch_license_info` POST `/api/admin/arrow/billing-syncs/fetch_license_info/` — Fetch license details from Arrow API (request body)
- `admin_arrow_billing_syncs_pause_sync` POST `/api/admin/arrow/billing-syncs/pause_sync/` — Pause consumption sync operations (request body)
- `admin_arrow_billing_syncs_pending_records_list` GET `/api/admin/arrow/billing-syncs/pending_records/` — List pending consumption records (not yet finalized) (10 query params)
- `admin_arrow_billing_syncs_pending_records_count` HEAD `/api/admin/arrow/billing-syncs/pending_records/` — Get number of items in the collection matching the request parameters (10 query params)
- `admin_arrow_billing_syncs_reconcile` POST `/api/admin/arrow/billing-syncs/reconcile/` — Trigger reconciliation for a specific period (request body)
- `admin_arrow_billing_syncs_resume_sync` POST `/api/admin/arrow/billing-syncs/resume_sync/` — Resume consumption sync operations (request body)
- `admin_arrow_billing_syncs_sync_resource_historical_consumption` POST `/api/admin/arrow/billing-syncs/sync_resource_historical_consumption/` — Sync historical consumption for a specific resource from Arrow (request body)
- `admin_arrow_billing_syncs_sync_resources` POST `/api/admin/arrow/billing-syncs/sync_resources/` — Sync Arrow IAAS subscriptions to Waldur Resources (request body)
- `admin_arrow_billing_syncs_trigger_consumption_sync` POST `/api/admin/arrow/billing-syncs/trigger_consumption_sync/` — Trigger consumption sync for a specific period (request body)
- `admin_arrow_billing_syncs_trigger_reconciliation` POST `/api/admin/arrow/billing-syncs/trigger_reconciliation/` — Trigger reconciliation (check billing export and apply adjustments) (request body)
- `admin_arrow_billing_syncs_trigger_sync` POST `/api/admin/arrow/billing-syncs/trigger_sync/` — Trigger billing sync for a specific period (request body)
- `admin_arrow_billing_syncs_retrieve` GET `/api/admin/arrow/billing-syncs/{uuid}/` (path: uuid)
- `admin_arrow_consumption_records_list` GET `/api/admin/arrow/consumption-records/` (10 query params)
- `admin_arrow_consumption_records_count` HEAD `/api/admin/arrow/consumption-records/` — Get number of items in the collection matching the request parameters (10 query params)
- `admin_arrow_consumption_records_retrieve` GET `/api/admin/arrow/consumption-records/{uuid}/` (path: uuid)
- `admin_arrow_customer_mappings_list` GET `/api/admin/arrow/customer-mappings/` (8 query params)
- `admin_arrow_customer_mappings_count` HEAD `/api/admin/arrow/customer-mappings/` — Get number of items in the collection matching the request parameters (8 query params)
- `admin_arrow_customer_mappings_create` POST `/api/admin/arrow/customer-mappings/` (request body)
- `admin_arrow_customer_mappings_available_customers_retrieve` GET `/api/admin/arrow/customer-mappings/available_customers/` — Get available Arrow customers that are not yet mapped, with suggestions for Waldur organization matches (no params)
- `admin_arrow_customer_mappings_available_customers_count` HEAD `/api/admin/arrow/customer-mappings/available_customers/` — Get number of items in the collection matching the request parameters (no params)
- `admin_arrow_customer_mappings_sync_from_arrow` POST `/api/admin/arrow/customer-mappings/sync_from_arrow/` — Sync customer list from Arrow and update arrow_company_name (request body)
- `admin_arrow_customer_mappings_retrieve` GET `/api/admin/arrow/customer-mappings/{uuid}/` (path: uuid)
- `admin_arrow_customer_mappings_update` PUT `/api/admin/arrow/customer-mappings/{uuid}/` (path: uuid | request body)
- `admin_arrow_customer_mappings_partial_update` PATCH `/api/admin/arrow/customer-mappings/{uuid}/` (path: uuid | request body)
- `admin_arrow_customer_mappings_destroy` DELETE `/api/admin/arrow/customer-mappings/{uuid}/` (path: uuid)
- `admin_arrow_customer_mappings_billing_summary_retrieve` GET `/api/admin/arrow/customer-mappings/{uuid}/billing_summary/` — Get billing and consumption summary for this customer mapping (path: uuid)
- `admin_arrow_customer_mappings_discover_licenses_retrieve` GET `/api/admin/arrow/customer-mappings/{uuid}/discover_licenses/` — Discover Arrow licenses for this customer and show linkable Waldur resources (path: uuid)
- `admin_arrow_customer_mappings_fetch_arrow_data_retrieve` GET `/api/admin/arrow/customer-mappings/{uuid}/fetch_arrow_data/` — Fetch fresh consumption and billing data from Arrow API for this customer (path: uuid)
- `admin_arrow_customer_mappings_import_license` POST `/api/admin/arrow/customer-mappings/{uuid}/import_license/` — Import an Arrow license as a new Waldur resource (path: uuid | request body)
- `admin_arrow_customer_mappings_link_resource` POST `/api/admin/arrow/customer-mappings/{uuid}/link_resource/` — Link a Waldur resource to an Arrow license (its arrow_license_reference attribute) (path: uuid | request body)
- `admin_arrow_settings_list` GET `/api/admin/arrow/settings/` (2 query params)
- `admin_arrow_settings_count` HEAD `/api/admin/arrow/settings/` — Get number of items in the collection matching the request parameters (2 query params)
- `admin_arrow_settings_create` POST `/api/admin/arrow/settings/` (request body)
- `admin_arrow_settings_discover_customers` POST `/api/admin/arrow/settings/discover_customers/` — Discover Arrow customers and suggest mappings to Waldur customers (request body)
- `admin_arrow_settings_preview_settings` POST `/api/admin/arrow/settings/preview_settings/` — Preview settings configuration before saving (request body)
- `admin_arrow_settings_save_settings` POST `/api/admin/arrow/settings/save_settings/` — Save Arrow settings and customer mappings (request body)
- `admin_arrow_settings_validate_credentials` POST `/api/admin/arrow/settings/validate_credentials/` — Validate Arrow API credentials without saving them (request body)
- `admin_arrow_settings_retrieve` GET `/api/admin/arrow/settings/{uuid}/` (path: uuid)
- `admin_arrow_settings_update` PUT `/api/admin/arrow/settings/{uuid}/` (path: uuid | request body)
- `admin_arrow_settings_partial_update` PATCH `/api/admin/arrow/settings/{uuid}/` (path: uuid | request body)
- `admin_arrow_settings_destroy` DELETE `/api/admin/arrow/settings/{uuid}/` (path: uuid)
- `admin_arrow_vendor_offering_mappings_list` GET `/api/admin/arrow/vendor-offering-mappings/` (6 query params)
- `admin_arrow_vendor_offering_mappings_count` HEAD `/api/admin/arrow/vendor-offering-mappings/` — Get number of items in the collection matching the request parameters (6 query params)
- `admin_arrow_vendor_offering_mappings_create` POST `/api/admin/arrow/vendor-offering-mappings/` (request body)
- `admin_arrow_vendor_offering_mappings_vendor_choices_list` GET `/api/admin/arrow/vendor-offering-mappings/vendor_choices/` — Get vendor names from Arrow catalog API (IAAS category) (6 query params)
- `admin_arrow_vendor_offering_mappings_vendor_choices_count` HEAD `/api/admin/arrow/vendor-offering-mappings/vendor_choices/` — Get number of items in the collection matching the request parameters (6 query params)
- `admin_arrow_vendor_offering_mappings_retrieve` GET `/api/admin/arrow/vendor-offering-mappings/{uuid}/` (path: uuid)
- `admin_arrow_vendor_offering_mappings_update` PUT `/api/admin/arrow/vendor-offering-mappings/{uuid}/` (path: uuid | request body)
- `admin_arrow_vendor_offering_mappings_partial_update` PATCH `/api/admin/arrow/vendor-offering-mappings/{uuid}/` (path: uuid | request body)
- `admin_arrow_vendor_offering_mappings_destroy` DELETE `/api/admin/arrow/vendor-offering-mappings/{uuid}/` (path: uuid)
- `admin_matrix_appservice_setup` POST `/api/admin/matrix-appservice/setup/` — Setup Matrix appservice registration (request body)
- `admin_matrix_appservice_status_retrieve` GET `/api/admin/matrix-appservice/status/` — Get Matrix appservice status (no params)
- `admin_matrix_diagnostics_retrieve` GET `/api/admin/matrix/diagnostics/` — Run Matrix connectivity diagnostics (no params)
- `admin_matrix_livekit_overview_retrieve` GET `/api/admin/matrix/livekit/overview/` — Get LiveKit calls overview (no params)
- `admin_matrix_livekit_participants_list` GET `/api/admin/matrix/livekit/participants/` — List participants in a LiveKit room (1 query param)
- `admin_matrix_reprovision` POST `/api/admin/matrix/reprovision/` — Reprovision all active Matrix rooms on a new homeserver (no params)

## admin-announcements
Module: `waldur_api_client.api.admin_announcements`

- `admin_announcements_list` GET `/api/admin-announcements/` (5 query params)
- `admin_announcements_count` HEAD `/api/admin-announcements/` — Get number of items in the collection matching the request parameters (4 query params)
- `admin_announcements_create` POST `/api/admin-announcements/` (request body)
- `admin_announcements_retrieve` GET `/api/admin-announcements/{uuid}/` (path: uuid | 1 query param)
- `admin_announcements_update` PUT `/api/admin-announcements/{uuid}/` (path: uuid | request body)
- `admin_announcements_partial_update` PATCH `/api/admin-announcements/{uuid}/` (path: uuid | request body)
- `admin_announcements_destroy` DELETE `/api/admin-announcements/{uuid}/` (path: uuid)

## affiliated-organizations
Module: `waldur_api_client.api.affiliated_organizations`

- `affiliated_organizations_list` GET `/api/affiliated-organizations/` (9 query params)
- `affiliated_organizations_count` HEAD `/api/affiliated-organizations/` — Get number of items in the collection matching the request parameters (8 query params)
- `affiliated_organizations_create` POST `/api/affiliated-organizations/` (request body)
- `affiliated_organizations_report_list` GET `/api/affiliated-organizations/report/` — Get affiliated organizations report (8 query params)
- `affiliated_organizations_report_count` HEAD `/api/affiliated-organizations/report/` — Get affiliated organizations report (8 query params)
- `affiliated_organizations_retrieve` GET `/api/affiliated-organizations/{uuid}/` (path: uuid | 1 query param)
- `affiliated_organizations_update` PUT `/api/affiliated-organizations/{uuid}/` (path: uuid | request body)
- `affiliated_organizations_partial_update` PATCH `/api/affiliated-organizations/{uuid}/` (path: uuid | request body)
- `affiliated_organizations_destroy` DELETE `/api/affiliated-organizations/{uuid}/` (path: uuid)
- `affiliated_organizations_stats_retrieve` GET `/api/affiliated-organizations/{uuid}/stats/` — Get affiliated organization statistics (path: uuid)

## anonymous-chat-feedbacks
Module: `waldur_api_client.api.anonymous_chat_feedbacks`

- `anonymous_chat_feedbacks_list` GET `/api/anonymous-chat-feedbacks/` (6 query params)
- `anonymous_chat_feedbacks_retrieve` GET `/api/anonymous-chat-feedbacks/{interaction_uuid}/` (path: interaction_uuid)

## anonymous-chat-interactions
Module: `waldur_api_client.api.anonymous_chat_interactions`

- `anonymous_chat_interactions_list` GET `/api/anonymous-chat-interactions/` (9 query params)
- `anonymous_chat_interactions_budget_retrieve` GET `/api/anonymous-chat-interactions/budget/` — Today's global tenant budget snapshot (no params)
- `anonymous_chat_interactions_by_session_list` GET `/api/anonymous-chat-interactions/by-session/{session_id}/` — Full transcript for one anonymous session (path: session_id | 9 query params)
- `anonymous_chat_interactions_by_user_aggregate` GET `/api/anonymous-chat-interactions/by-user/` — Aggregate user list (no slug) (9 query params)
- `anonymous_chat_interactions_by_user_list` GET `/api/anonymous-chat-interactions/by-user/{user_slug}/` — All sessions for one pseudonymous user (path: user_slug | 9 query params)
- `anonymous_chat_interactions_conversations_list` GET `/api/anonymous-chat-interactions/conversations/` — Conversations grouped by session (18 query params)
- `anonymous_chat_interactions_kpi_retrieve` GET `/api/anonymous-chat-interactions/kpi/` — Aggregate KPI roll-up (18 query params)
- `anonymous_chat_interactions_retrieve` GET `/api/anonymous-chat-interactions/{uuid}/` (path: uuid)

## api-auth
Module: `waldur_api_client.api.api_auth`

- `api_auth_default_init_retrieve` GET `/api-auth/default/init/` — Redirect user to the authorization endpoint of the default identity provider (3 query params)
- `api_auth_eduteams_complete_retrieve` GET `/api-auth/eduteams/complete/` (2 query params)
- `api_auth_eduteams_init_retrieve` GET `/api-auth/eduteams/init/` — Redirect user to OIDC authorization endpoint (no params)
- `api_auth_keycloak_complete_retrieve` GET `/api-auth/keycloak/complete/` (2 query params)
- `api_auth_keycloak_init_retrieve` GET `/api-auth/keycloak/init/` — Redirect user to OIDC authorization endpoint (no params)
- `api_auth_logout` POST `/api-auth/logout/` — Log out (no params)
- `api_auth_password` POST `/api-auth/password/` — Obtain authentication token (request body)
- `api_auth_saml2_login` POST `/api-auth/saml2/login/` (request body)
- `api_auth_saml2_login_complete` POST `/api-auth/saml2/login/complete/` (request body)
- `api_auth_saml2_logout_retrieve` GET `/api-auth/saml2/logout/` (no params)
- `api_auth_saml2_logout_complete_retrieve` GET `/api-auth/saml2/logout/complete/` — For IdPs which send GET requests (no params)
- `api_auth_saml2_logout_complete` POST `/api-auth/saml2/logout/complete/` — For IdPs which send POST requests (request body)
- `api_auth_saml2_providers_list` GET `/api-auth/saml2/providers/` (1 query param)
- `api_auth_tara_complete_retrieve` GET `/api-auth/tara/complete/` (2 query params)
- `api_auth_tara_init_retrieve` GET `/api-auth/tara/init/` — Redirect user to OIDC authorization endpoint (no params)
- `api_auth_token_exchange` POST `/api-auth/token-exchange/` — Exchange code for token (request body)

## assignment-batches
Module: `waldur_api_client.api.assignment_batches`

- `assignment_batches_list` GET `/api/assignment-batches/` (8 query params)
- `assignment_batches_count` HEAD `/api/assignment-batches/` — Get number of items in the collection matching the request parameters (8 query params)
- `assignment_batches_retrieve` GET `/api/assignment-batches/{uuid}/` (path: uuid)
- `assignment_batches_update` PUT `/api/assignment-batches/{uuid}/` (path: uuid | request body)
- `assignment_batches_partial_update` PATCH `/api/assignment-batches/{uuid}/` (path: uuid | request body)
- `assignment_batches_destroy` DELETE `/api/assignment-batches/{uuid}/` (path: uuid)
- `assignment_batches_cancel` POST `/api/assignment-batches/{uuid}/cancel/` — Cancel this assignment batch (path: uuid)
- `assignment_batches_extend_deadline` POST `/api/assignment-batches/{uuid}/extend-deadline/` — Extend or modify the expiration date for an assignment batch (path: uuid | request body)
- `assignment_batches_send` POST `/api/assignment-batches/{uuid}/send/` — Send this assignment batch invitation to the reviewer (path: uuid | request body)

## assignment-items
Module: `waldur_api_client.api.assignment_items`

- `assignment_items_list` GET `/api/assignment-items/` (8 query params)
- `assignment_items_count` HEAD `/api/assignment-items/` — Get number of items in the collection matching the request parameters (8 query params)
- `assignment_items_retrieve` GET `/api/assignment-items/{uuid}/` (path: uuid)
- `assignment_items_update` PUT `/api/assignment-items/{uuid}/` (path: uuid | request body)
- `assignment_items_partial_update` PATCH `/api/assignment-items/{uuid}/` (path: uuid | request body)
- `assignment_items_destroy` DELETE `/api/assignment-items/{uuid}/` (path: uuid)
- `assignment_items_accept` POST `/api/assignment-items/{uuid}/accept/` — Accept this assignment item (path: uuid | request body)
- `assignment_items_decline` POST `/api/assignment-items/{uuid}/decline/` — Decline this assignment item (path: uuid | request body)
- `assignment_items_force_unblock` POST `/api/assignment-items/{uuid}/force-unblock/` — Force-unblock a COI-blocked assignment item (manager override) (path: uuid | request body)
- `assignment_items_reassign` POST `/api/assignment-items/{uuid}/reassign/` — Reassign this item to a different reviewer (path: uuid | request body)
- `assignment_items_report_conflict` POST `/api/assignment-items/{uuid}/report-conflict/` — Report a conflict of interest with the proposal instead of accepting the assignment (path: uuid | request body)
- `assignment_items_suggest_alternatives_retrieve` GET `/api/assignment-items/{uuid}/suggest_alternatives/` — Suggest alternative reviewers for a declined assignment (path: uuid)

## auth-tokens
Module: `waldur_api_client.api.auth_tokens`

- `auth_tokens_list` GET `/api/auth-tokens/` (no params)
- `auth_tokens_count` HEAD `/api/auth-tokens/` — Get number of items in the collection matching the request parameters (no params)
- `auth_tokens_retrieve` GET `/api/auth-tokens/{user_id}/` (path: user_id)
- `auth_tokens_destroy` DELETE `/api/auth-tokens/{user_id}/` (path: user_id)

## auth-valimo
Module: `waldur_api_client.api.auth_valimo`

- `auth_valimo_create` POST `/api/auth-valimo/` (request body)
- `auth_valimo_result` POST `/api/auth-valimo/result/` — To get PKI login status and details - issue post request against /api/auth-valimo/result/
        with uuid in parameters (request body)

## autoprovisioning-rules
Module: `waldur_api_client.api.autoprovisioning_rules`

- `autoprovisioning_rules_list` GET `/api/autoprovisioning-rules/` — Manage autoprovisioning rules (no params)
- `autoprovisioning_rules_count` HEAD `/api/autoprovisioning-rules/` — Get number of items in the collection matching the request parameters (no params)
- `autoprovisioning_rules_create` POST `/api/autoprovisioning-rules/` — Manage autoprovisioning rules (request body)
- `autoprovisioning_rules_retrieve` GET `/api/autoprovisioning-rules/{uuid}/` — Manage autoprovisioning rules (path: uuid)
- `autoprovisioning_rules_update` PUT `/api/autoprovisioning-rules/{uuid}/` — Manage autoprovisioning rules (path: uuid | request body)
- `autoprovisioning_rules_partial_update` PATCH `/api/autoprovisioning-rules/{uuid}/` — Manage autoprovisioning rules (path: uuid | request body)
- `autoprovisioning_rules_destroy` DELETE `/api/autoprovisioning-rules/{uuid}/` — Manage autoprovisioning rules (path: uuid)
- `autoprovisioning_rules_test_match` POST `/api/autoprovisioning-rules/{uuid}/test-match/` — Dry-run rule evaluation against a target user. (path: uuid | request body)

## aws-images
Module: `waldur_api_client.api.aws_images`

- `aws_images_list` GET `/api/aws-images/` (3 query params)
- `aws_images_count` HEAD `/api/aws-images/` — Get number of items in the collection matching the request parameters (3 query params)
- `aws_images_retrieve` GET `/api/aws-images/{uuid}/` (path: uuid)

## aws-instances
Module: `waldur_api_client.api.aws_instances`

- `aws_instances_list` GET `/api/aws-instances/` (18 query params)
- `aws_instances_count` HEAD `/api/aws-instances/` — Get number of items in the collection matching the request parameters (17 query params)
- `aws_instances_create` POST `/api/aws-instances/` (request body)
- `aws_instances_retrieve` GET `/api/aws-instances/{uuid}/` (path: uuid | 1 query param)
- `aws_instances_update` PUT `/api/aws-instances/{uuid}/` (path: uuid | request body)
- `aws_instances_partial_update` PATCH `/api/aws-instances/{uuid}/` (path: uuid | request body)
- `aws_instances_destroy` DELETE `/api/aws-instances/{uuid}/` (path: uuid)
- `aws_instances_pull` POST `/api/aws-instances/{uuid}/pull/` — Synchronize resource state (path: uuid)
- `aws_instances_resize` POST `/api/aws-instances/{uuid}/resize/` (path: uuid | request body)
- `aws_instances_restart` POST `/api/aws-instances/{uuid}/restart/` (path: uuid)
- `aws_instances_set_erred` POST `/api/aws-instances/{uuid}/set_erred/` — Mark resource as ERRED (path: uuid | request body)
- `aws_instances_set_ok` POST `/api/aws-instances/{uuid}/set_ok/` — Mark resource as OK (path: uuid)
- `aws_instances_start` POST `/api/aws-instances/{uuid}/start/` (path: uuid)
- `aws_instances_stop` POST `/api/aws-instances/{uuid}/stop/` (path: uuid)
- `aws_instances_unlink` POST `/api/aws-instances/{uuid}/unlink/` — Unlink resource (path: uuid)

## aws-regions
Module: `waldur_api_client.api.aws_regions`

- `aws_regions_list` GET `/api/aws-regions/` (2 query params)
- `aws_regions_count` HEAD `/api/aws-regions/` — Get number of items in the collection matching the request parameters (2 query params)
- `aws_regions_retrieve` GET `/api/aws-regions/{uuid}/` (path: uuid)

## aws-sizes
Module: `waldur_api_client.api.aws_sizes`

- `aws_sizes_list` GET `/api/aws-sizes/` (3 query params)
- `aws_sizes_count` HEAD `/api/aws-sizes/` — Get number of items in the collection matching the request parameters (3 query params)
- `aws_sizes_retrieve` GET `/api/aws-sizes/{uuid}/` (path: uuid)

## aws-volumes
Module: `waldur_api_client.api.aws_volumes`

- `aws_volumes_list` GET `/api/aws-volumes/` (1 query param)
- `aws_volumes_count` HEAD `/api/aws-volumes/` — Get number of items in the collection matching the request parameters (no params)
- `aws_volumes_create` POST `/api/aws-volumes/` (request body)
- `aws_volumes_retrieve` GET `/api/aws-volumes/{uuid}/` (path: uuid | 1 query param)
- `aws_volumes_update` PUT `/api/aws-volumes/{uuid}/` (path: uuid | request body)
- `aws_volumes_partial_update` PATCH `/api/aws-volumes/{uuid}/` (path: uuid)
- `aws_volumes_destroy` DELETE `/api/aws-volumes/{uuid}/` (path: uuid)
- `aws_volumes_attach` POST `/api/aws-volumes/{uuid}/attach/` (path: uuid | request body)
- `aws_volumes_detach` POST `/api/aws-volumes/{uuid}/detach/` (path: uuid)
- `aws_volumes_pull` POST `/api/aws-volumes/{uuid}/pull/` — Synchronize resource state (path: uuid)
- `aws_volumes_set_erred` POST `/api/aws-volumes/{uuid}/set_erred/` — Mark resource as ERRED (path: uuid | request body)
- `aws_volumes_set_ok` POST `/api/aws-volumes/{uuid}/set_ok/` — Mark resource as OK (path: uuid)
- `aws_volumes_unlink` POST `/api/aws-volumes/{uuid}/unlink/` — Unlink resource (path: uuid)

## backend-resource-requests
Module: `waldur_api_client.api.backend_resource_requests`

- `backend_resource_requests_list` GET `/api/backend-resource-requests/` — List backend resource requests (9 query params)
- `backend_resource_requests_count` HEAD `/api/backend-resource-requests/` — List backend resource requests (9 query params)
- `backend_resource_requests_create` POST `/api/backend-resource-requests/` — Create a backend resource request (request body)
- `backend_resource_requests_retrieve` GET `/api/backend-resource-requests/{uuid}/` — Retrieve a backend resource request (path: uuid)
- `backend_resource_requests_set_done` POST `/api/backend-resource-requests/{uuid}/set_done/` — Mark a request as done (path: uuid)
- `backend_resource_requests_set_erred` POST `/api/backend-resource-requests/{uuid}/set_erred/` — Mark a request as erred (path: uuid | request body)
- `backend_resource_requests_start_processing` POST `/api/backend-resource-requests/{uuid}/start_processing/` — Start processing a request (path: uuid)

## backend-resources
Module: `waldur_api_client.api.backend_resources`

- `backend_resources_list` GET `/api/backend-resources/` — List backend resources (10 query params)
- `backend_resources_count` HEAD `/api/backend-resources/` — List backend resources (10 query params)
- `backend_resources_create` POST `/api/backend-resources/` — Create a backend resource (request body)
- `backend_resources_retrieve` GET `/api/backend-resources/{uuid}/` — Retrieve a backend resource (path: uuid)
- `backend_resources_destroy` DELETE `/api/backend-resources/{uuid}/` — Delete a backend resource (path: uuid)
- `backend_resources_import_resource` POST `/api/backend-resources/{uuid}/import_resource/` — Import a backend resource (staff only) (path: uuid | request body)

## billing-total-cost
Module: `waldur_api_client.api.billing_total_cost`

- `billing_total_cost_retrieve` GET `/api/billing-total-cost/` (5 query params)

## booking-offerings
Module: `waldur_api_client.api.booking_offerings`

- `booking_offerings_list` GET `/api/booking-offerings/` (1 query param)
- `booking_offerings_count` HEAD `/api/booking-offerings/` — Get number of items in the collection matching the request parameters (no params)
- `booking_offerings_retrieve` GET `/api/booking-offerings/{uuid}/` (path: uuid | 1 query param)

## booking-resources
Module: `waldur_api_client.api.booking_resources`

- `booking_resources_list` GET `/api/booking-resources/` (51 query params)
- `booking_resources_count` HEAD `/api/booking-resources/` — Get number of items in the collection matching the request parameters (50 query params)
- `booking_resources_retrieve` GET `/api/booking-resources/{uuid}/` (path: uuid | 1 query param)
- `booking_resources_accept` POST `/api/booking-resources/{uuid}/accept/` (path: uuid)
- `booking_resources_reject` POST `/api/booking-resources/{uuid}/reject/` (path: uuid)

## broadcast-message-templates
Module: `waldur_api_client.api.broadcast_message_templates`

- `broadcast_message_templates_list` GET `/api/broadcast-message-templates/` (1 query param)
- `broadcast_message_templates_count` HEAD `/api/broadcast-message-templates/` — Get number of items in the collection matching the request parameters (1 query param)
- `broadcast_message_templates_create` POST `/api/broadcast-message-templates/` (request body)
- `broadcast_message_templates_retrieve` GET `/api/broadcast-message-templates/{uuid}/` (path: uuid)
- `broadcast_message_templates_update` PUT `/api/broadcast-message-templates/{uuid}/` (path: uuid | request body)
- `broadcast_message_templates_partial_update` PATCH `/api/broadcast-message-templates/{uuid}/` (path: uuid | request body)
- `broadcast_message_templates_destroy` DELETE `/api/broadcast-message-templates/{uuid}/` (path: uuid)

## broadcast-messages
Module: `waldur_api_client.api.broadcast_messages`

- `broadcast_messages_list` GET `/api/broadcast-messages/` (4 query params)
- `broadcast_messages_count` HEAD `/api/broadcast-messages/` — Get number of items in the collection matching the request parameters (3 query params)
- `broadcast_messages_create` POST `/api/broadcast-messages/` (request body)
- `broadcast_messages_recipients_retrieve` GET `/api/broadcast-messages/recipients/` (no params)
- `broadcast_messages_recipients_count` HEAD `/api/broadcast-messages/recipients/` — Get number of items in the collection matching the request parameters (no params)
- `broadcast_messages_retrieve` GET `/api/broadcast-messages/{uuid}/` (path: uuid | 1 query param)
- `broadcast_messages_update` PUT `/api/broadcast-messages/{uuid}/` (path: uuid | request body)
- `broadcast_messages_partial_update` PATCH `/api/broadcast-messages/{uuid}/` (path: uuid | request body)
- `broadcast_messages_destroy` DELETE `/api/broadcast-messages/{uuid}/` (path: uuid)
- `broadcast_messages_schedule` POST `/api/broadcast-messages/{uuid}/schedule/` (path: uuid)
- `broadcast_messages_send` POST `/api/broadcast-messages/{uuid}/send/` (path: uuid)

## call-assignment-configurations
Module: `waldur_api_client.api.call_assignment_configurations`

- `call_assignment_configurations_list` GET `/api/call-assignment-configurations/` (no params)
- `call_assignment_configurations_count` HEAD `/api/call-assignment-configurations/` — Get number of items in the collection matching the request parameters (no params)
- `call_assignment_configurations_retrieve` GET `/api/call-assignment-configurations/{uuid}/` (path: uuid)
- `call_assignment_configurations_update` PUT `/api/call-assignment-configurations/{uuid}/` (path: uuid | request body)
- `call_assignment_configurations_partial_update` PATCH `/api/call-assignment-configurations/{uuid}/` (path: uuid | request body)
- `call_assignment_configurations_destroy` DELETE `/api/call-assignment-configurations/{uuid}/` (path: uuid)

## call-managing-organisations
Module: `waldur_api_client.api.call_managing_organisations`

- `call_managing_organisations_list` GET `/api/call-managing-organisations/` (4 query params)
- `call_managing_organisations_count` HEAD `/api/call-managing-organisations/` — Get number of items in the collection matching the request parameters (4 query params)
- `call_managing_organisations_create` POST `/api/call-managing-organisations/` (request body)
- `call_managing_organisations_reports_budgets_global_retrieve` GET `/api/call-managing-organisations/reports/budgets/` — Per resource pool, and per component awarded or asked for without one: what it offers, what was requested, awarded and remains, and what proposals still waiting for their decision ask of it (5 query params)
- `call_managing_organisations_reports_portfolio_global_retrieve` GET `/api/call-managing-organisations/reports/portfolio/` — Per call and round: proposals submitted, the outcome mix, the success rate (accepted out of decided) and the mean overall score of the submitted reviews; with submissions per month (5 query params)
- `call_managing_organisations_reports_reviewers_global_retrieve` GET `/api/call-managing-organisations/reports/reviewers/` — Per reviewer of the proposals: assignments sent and how they were answered, reviews by state and overdue, the median days to answer and to review, and the mean score given (5 query params)
- `call_managing_organisations_reports_rounds_global_retrieve` GET `/api/call-managing-organisations/reports/rounds/` — Per round: the days from its cut-off to the evaluation, deciding, the results' publication and their adoption, and how late the results came against its allocation date (5 query params)
- `call_managing_organisations_reports_workflow_global_retrieve` GET `/api/call-managing-organisations/reports/workflow/` — Per workflow step, summed over the calls by step key: proposals waiting at it, overdue there, completed late, and the median and 90th percentile days it took; with each call's own figures (5 query params)
- `call_managing_organisations_retrieve` GET `/api/call-managing-organisations/{uuid}/` (path: uuid)
- `call_managing_organisations_update` PUT `/api/call-managing-organisations/{uuid}/` (path: uuid | request body)
- `call_managing_organisations_partial_update` PATCH `/api/call-managing-organisations/{uuid}/` (path: uuid | request body)
- `call_managing_organisations_destroy` DELETE `/api/call-managing-organisations/{uuid}/` (path: uuid)
- `call_managing_organisations_add_user` POST `/api/call-managing-organisations/{uuid}/add_user/` — Grant a role to a user (path: uuid | request body)
- `call_managing_organisations_days_off_retrieve` GET `/api/call-managing-organisations/{uuid}/days-off/` — List the organization's days off (path: uuid | 3 query params)
- `call_managing_organisations_delete_user` POST `/api/call-managing-organisations/{uuid}/delete_user/` — Revoke a role from a user (path: uuid | request body)
- `call_managing_organisations_list_users_list` GET `/api/call-managing-organisations/{uuid}/list_users/` — List users and their roles in a scope (path: uuid | 11 query params)
- `call_managing_organisations_list_users_count` HEAD `/api/call-managing-organisations/{uuid}/list_users/` — List users and their roles in a scope (path: uuid | 11 query params)
- `call_managing_organisations_reports_budgets_retrieve` GET `/api/call-managing-organisations/{uuid}/reports/budgets/` — Per resource pool, and per component awarded or asked for without one: what it offers, what was requested, awarded and remains, and what proposals still waiting for their decision ask of it (path: uuid | 4 query params)
- `call_managing_organisations_reports_portfolio_retrieve` GET `/api/call-managing-organisations/{uuid}/reports/portfolio/` — Per call and round: proposals submitted, the outcome mix, the success rate (accepted out of decided) and the mean overall score of the submitted reviews; with submissions per month (path: uuid | 4 query params)
- `call_managing_organisations_reports_reviewers_retrieve` GET `/api/call-managing-organisations/{uuid}/reports/reviewers/` — Per reviewer of the proposals: assignments sent and how they were answered, reviews by state and overdue, the median days to answer and to review, and the mean score given (path: uuid | 4 query params)
- `call_managing_organisations_reports_rounds_retrieve` GET `/api/call-managing-organisations/{uuid}/reports/rounds/` — Per round: the days from its cut-off to the evaluation, deciding, the results' publication and their adoption, and how late the results came against its allocation date (path: uuid | 4 query params)
- `call_managing_organisations_reports_workflow_retrieve` GET `/api/call-managing-organisations/{uuid}/reports/workflow/` — Per workflow step, summed over the calls by step key: proposals waiting at it, overdue there, completed late, and the median and 90th percentile days it took; with each call's own figures (path: uuid | 4 query params)
- `call_managing_organisations_stats_retrieve` GET `/api/call-managing-organisations/{uuid}/stats/` — Return statistics for call managing organization, counted over the active calls the caller may report on, as the organization reports are: a call manager's figures cover their own calls (path: uuid)
- `call_managing_organisations_update_user` POST `/api/call-managing-organisations/{uuid}/update_user/` — Update a user's role expiration (path: uuid | request body)

## call-proposal-project-role-mappings
Module: `waldur_api_client.api.call_proposal_project_role_mappings`

- `call_proposal_project_role_mappings_list` GET `/api/call-proposal-project-role-mappings/` (1 query param)
- `call_proposal_project_role_mappings_count` HEAD `/api/call-proposal-project-role-mappings/` — Get number of items in the collection matching the request parameters (1 query param)
- `call_proposal_project_role_mappings_create` POST `/api/call-proposal-project-role-mappings/` (request body)
- `call_proposal_project_role_mappings_retrieve` GET `/api/call-proposal-project-role-mappings/{uuid}/` (path: uuid)
- `call_proposal_project_role_mappings_update` PUT `/api/call-proposal-project-role-mappings/{uuid}/` (path: uuid | request body)
- `call_proposal_project_role_mappings_partial_update` PATCH `/api/call-proposal-project-role-mappings/{uuid}/` (path: uuid | request body)
- `call_proposal_project_role_mappings_destroy` DELETE `/api/call-proposal-project-role-mappings/{uuid}/` (path: uuid)

## call-reviewer-pools
Module: `waldur_api_client.api.call_reviewer_pools`

- `call_reviewer_pools_list` GET `/api/call-reviewer-pools/` (6 query params)
- `call_reviewer_pools_count` HEAD `/api/call-reviewer-pools/` — Get number of items in the collection matching the request parameters (6 query params)
- `call_reviewer_pools_retrieve` GET `/api/call-reviewer-pools/{uuid}/` (path: uuid)
- `call_reviewer_pools_partial_update` PATCH `/api/call-reviewer-pools/{uuid}/` (path: uuid | request body)
- `call_reviewer_pools_accept` POST `/api/call-reviewer-pools/{uuid}/accept/` — Accept a pool invitation (authenticated users only) (path: uuid | request body)
- `call_reviewer_pools_decline` POST `/api/call-reviewer-pools/{uuid}/decline/` — Decline a pool invitation (authenticated users only) (path: uuid | request body)
- `call_reviewer_pools_force_accept` POST `/api/call-reviewer-pools/{uuid}/force-accept/` — Force-accept a pool invitation (manager override) (path: uuid | request body)
- `call_reviewer_pools_resend_invitation` POST `/api/call-reviewer-pools/{uuid}/resend-invitation/` — Send a pending or expired pool invitation again (path: uuid)

## call-rounds
Module: `waldur_api_client.api.call_rounds`

- `call_rounds_list` GET `/api/call-rounds/` (no params)
- `call_rounds_count` HEAD `/api/call-rounds/` — Get number of items in the collection matching the request parameters (no params)
- `call_rounds_dashboard_deadlines_list` GET `/api/call-rounds/dashboard-deadlines/` — Get upcoming round deadlines for the call manager dashboard (no params)
- `call_rounds_dashboard_deadlines_count` HEAD `/api/call-rounds/dashboard-deadlines/` — Get upcoming round deadlines for the call manager dashboard (no params)
- `call_rounds_retrieve` GET `/api/call-rounds/{uuid}/` (path: uuid)
- `call_rounds_add_user` POST `/api/call-rounds/{uuid}/add_user/` — Grant a role to a user (path: uuid | request body)
- `call_rounds_copy_team` POST `/api/call-rounds/{uuid}/copy_team/` — Copy another round's team to the round (path: uuid | request body)
- `call_rounds_delete_user` POST `/api/call-rounds/{uuid}/delete_user/` — Revoke a role from a user (path: uuid | request body)
- `call_rounds_export_sent_emails` GET `/api/call-rounds/{uuid}/export-sent-emails/` — Export the workflow mail sent for the round's proposals (path: uuid | 6 query params)
- `call_rounds_list_users_list` GET `/api/call-rounds/{uuid}/list_users/` — List users and their roles in a scope (path: uuid | 11 query params)
- `call_rounds_list_users_count` HEAD `/api/call-rounds/{uuid}/list_users/` — List users and their roles in a scope (path: uuid | 11 query params)
- `call_rounds_missing_result_notices_list` GET `/api/call-rounds/{uuid}/missing-result-notices/` — The round's proposals with no result notice sent (path: uuid)
- `call_rounds_reviewers_list` GET `/api/call-rounds/{uuid}/reviewers/` — Return list of reviewers for round (path: uuid)
- `call_rounds_sent_emails_list` GET `/api/call-rounds/{uuid}/sent-emails/` — Workflow mail sent for the round's proposals (path: uuid | 5 query params)
- `call_rounds_set_domain_panel_chair` POST `/api/call-rounds/{uuid}/set_domain_panel_chair/` — Set a domain panel's chair for the round (path: uuid | request body)
- `call_rounds_set_panel_chairs` POST `/api/call-rounds/{uuid}/set_panel_chairs/` — Set the round's panel chair and vice-chair (path: uuid | request body)
- `call_rounds_update_user` POST `/api/call-rounds/{uuid}/update_user/` — Update a user's role expiration (path: uuid | request body)

## call-templates
Module: `waldur_api_client.api.call_templates`

- `call_templates_list` GET `/api/call-templates/` (3 query params)
- `call_templates_count` HEAD `/api/call-templates/` — Get number of items in the collection matching the request parameters (3 query params)
- `call_templates_create` POST `/api/call-templates/` (request body)
- `call_templates_load_preset` POST `/api/call-templates/load_preset/` — Load call template presets (request body)
- `call_templates_presets_list` GET `/api/call-templates/presets/` — List the call template presets (no params)
- `call_templates_presets_count` HEAD `/api/call-templates/presets/` — List the call template presets (no params)
- `call_templates_retrieve` GET `/api/call-templates/{uuid}/` (path: uuid)
- `call_templates_update` PUT `/api/call-templates/{uuid}/` (path: uuid | request body)
- `call_templates_partial_update` PATCH `/api/call-templates/{uuid}/` (path: uuid | request body)
- `call_templates_destroy` DELETE `/api/call-templates/{uuid}/` (path: uuid)
- `call_templates_workflow_check_retrieve` GET `/api/call-templates/{uuid}/workflow-check/` — Check the template's workflow (path: uuid)
- `call_templates_workflow_description_retrieve` GET `/api/call-templates/{uuid}/workflow-description/` — Describe the template's workflow (path: uuid)
- `call_templates_workflow_diff_retrieve` GET `/api/call-templates/{uuid}/workflow-diff/` — Compare two versions of the template (path: uuid | 2 query params)
- `call_templates_workflow_versions_list` GET `/api/call-templates/{uuid}/workflow-versions/` — List the template's versions (path: uuid | 3 query params)
- `call_templates_workflow_versions_retrieve` GET `/api/call-templates/{uuid}/workflow-versions/{number}/` — Get one version of the template (path: number, uuid)

## call-workflow-step-notification-rules
Module: `waldur_api_client.api.call_workflow_step_notification_rules`

- `call_workflow_step_notification_rules_list` GET `/api/call-workflow-step-notification-rules/` (5 query params)
- `call_workflow_step_notification_rules_count` HEAD `/api/call-workflow-step-notification-rules/` — Get number of items in the collection matching the request parameters (5 query params)
- `call_workflow_step_notification_rules_create` POST `/api/call-workflow-step-notification-rules/` (request body)
- `call_workflow_step_notification_rules_retrieve` GET `/api/call-workflow-step-notification-rules/{uuid}/` (path: uuid)
- `call_workflow_step_notification_rules_update` PUT `/api/call-workflow-step-notification-rules/{uuid}/` (path: uuid | request body)
- `call_workflow_step_notification_rules_partial_update` PATCH `/api/call-workflow-step-notification-rules/{uuid}/` (path: uuid | request body)
- `call_workflow_step_notification_rules_destroy` DELETE `/api/call-workflow-step-notification-rules/{uuid}/` (path: uuid)

## celery-stats
Module: `waldur_api_client.api.celery_stats`

- `celery_stats_retrieve` GET `/api/celery-stats/` — Get Celery worker statistics (no params)

## changelog
Module: `waldur_api_client.api.changelog`

- `changelog_compare_retrieve` GET `/api/changelog/compare/{from_version}/{to_version}/` — Compare changelog between two versions (path: from_version, to_version)
- `changelog_pending_retrieve` GET `/api/changelog/pending/` — Get pending changelog (no params)
- `changelog_releases_retrieve` GET `/api/changelog/releases/` — List changelog releases (no params)
- `changelog_retrieve` GET `/api/changelog/{version}/` — Get changelog for a specific version (path: version)
- `changelog_delta_retrieve` GET `/api/changelog/{version}/delta/` — Get changelog delta for a version (path: version)

## changelog-entries
Module: `waldur_api_client.api.changelog_entries`

- `changelog_entries_retrieve` GET `/api/changelog-entries/` — List changelog entries (10 query params)

## changelog-upgrade-report
Module: `waldur_api_client.api.changelog_upgrade_report`

- `changelog_upgrade_report_retrieve` GET `/api/changelog-upgrade-report/` — Get upgrade report (no params)

## chat
Module: `waldur_api_client.api.chat`

- `chat_stream` POST `/api/chat/stream/` (request body)
- `chat_suggestions_retrieve` GET `/api/chat/suggestions/` — Quick prompts for the caller (no params)

## chat-messages
Module: `waldur_api_client.api.chat_messages`

- `chat_messages_list` GET `/api/chat-messages/` (4 query params)
- `chat_messages_feedback` POST `/api/chat-messages/{uuid}/feedback/` — Submit or update feedback for an assistant message (path: uuid | request body)

## chat-quota
Module: `waldur_api_client.api.chat_quota`

- `chat_quota_set_quota` POST `/api/chat-quota/set_quota/` — Set token quota for user (request body)
- `chat_quota_usage_retrieve` GET `/api/chat-quota/usage/` — Get current token quota and usage for the requesting user (1 query param)

## chat-sessions
Module: `waldur_api_client.api.chat_sessions`

- `chat_sessions_list` GET `/api/chat-sessions/` (1 query param)
- `chat_sessions_current_retrieve` GET `/api/chat-sessions/current/` — Get or create current user's chat session (1 query param)
- `chat_sessions_retrieve` GET `/api/chat-sessions/{uuid}/` (path: uuid | 1 query param)

## chat-system-prompts
Module: `waldur_api_client.api.chat_system_prompts`

- `chat_system_prompts_list` GET `/api/chat-system-prompts/` (no params)
- `chat_system_prompts_count` HEAD `/api/chat-system-prompts/` — Get number of items in the collection matching the request parameters (no params)
- `chat_system_prompts_create` POST `/api/chat-system-prompts/` (request body)
- `chat_system_prompts_retrieve` GET `/api/chat-system-prompts/{uuid}/` (path: uuid)
- `chat_system_prompts_update` PUT `/api/chat-system-prompts/{uuid}/` (path: uuid | request body)
- `chat_system_prompts_partial_update` PATCH `/api/chat-system-prompts/{uuid}/` (path: uuid | request body)
- `chat_system_prompts_destroy` DELETE `/api/chat-system-prompts/{uuid}/` (path: uuid)
- `chat_system_prompts_activate` POST `/api/chat-system-prompts/{uuid}/activate/` — Activate a system prompt (path: uuid | request body)
- `chat_system_prompts_deactivate` POST `/api/chat-system-prompts/{uuid}/deactivate/` — Deactivate the active system prompt (path: uuid | request body)

## chat-threads
Module: `waldur_api_client.api.chat_threads`

- `chat_threads_list` GET `/api/chat-threads/` (19 query params)
- `chat_threads_stats_retrieve` GET `/api/chat-threads/stats/` — Get statistics for visible chat threads (18 query params)
- `chat_threads_retrieve` GET `/api/chat-threads/{uuid}/` (path: uuid | 1 query param)
- `chat_threads_archive` POST `/api/chat-threads/{uuid}/archive/` — Archive thread (path: uuid)
- `chat_threads_cancel` POST `/api/chat-threads/{uuid}/cancel/` — Cancel active stream (path: uuid | request body)
- `chat_threads_unarchive` POST `/api/chat-threads/{uuid}/unarchive/` — Unarchive thread (path: uuid)

## chat-tools
Module: `waldur_api_client.api.chat_tools`

- `chat_tools_execute` POST `/api/chat-tools/execute/` — Execute a tool and return the result (request body)

## checklists-admin
Module: `waldur_api_client.api.checklists_admin`

- `checklists_admin_list` GET `/api/checklists-admin/` (6 query params)
- `checklists_admin_count` HEAD `/api/checklists-admin/` — Get number of items in the collection matching the request parameters (6 query params)
- `checklists_admin_create` POST `/api/checklists-admin/` (request body)
- `checklists_admin_retrieve` GET `/api/checklists-admin/{uuid}/` (path: uuid)
- `checklists_admin_update` PUT `/api/checklists-admin/{uuid}/` (path: uuid | request body)
- `checklists_admin_partial_update` PATCH `/api/checklists-admin/{uuid}/` (path: uuid | request body)
- `checklists_admin_destroy` DELETE `/api/checklists-admin/{uuid}/` (path: uuid)
- `checklists_admin_duplicate` POST `/api/checklists-admin/{uuid}/duplicate/` — Copy the checklist, with its questions, their options and their conditions, as '<name> (copy)' or the name given, for the same organization or the one given (path: uuid | request body)
- `checklists_admin_checklist_questions` GET `/api/checklists-admin/{uuid}/questions/` — Return checklist questions (path: uuid | 6 query params)
- `checklists_admin_reorder` POST `/api/checklists-admin/{uuid}/reorder/` — Put the checklist's top-level questions in the given order, each in the given section or in none (path: uuid | 6 query params | request body)

## checklists-admin-question-dependencies
Module: `waldur_api_client.api.checklists_admin_question_dependencies`

- `checklists_admin_question_dependencies_list` GET `/api/checklists-admin-question-dependencies/` (2 query params)
- `checklists_admin_question_dependencies_count` HEAD `/api/checklists-admin-question-dependencies/` — Get number of items in the collection matching the request parameters (2 query params)
- `checklists_admin_question_dependencies_create` POST `/api/checklists-admin-question-dependencies/` (request body)
- `checklists_admin_question_dependencies_retrieve` GET `/api/checklists-admin-question-dependencies/{uuid}/` (path: uuid)
- `checklists_admin_question_dependencies_update` PUT `/api/checklists-admin-question-dependencies/{uuid}/` (path: uuid | request body)
- `checklists_admin_question_dependencies_partial_update` PATCH `/api/checklists-admin-question-dependencies/{uuid}/` (path: uuid | request body)
- `checklists_admin_question_dependencies_destroy` DELETE `/api/checklists-admin-question-dependencies/{uuid}/` (path: uuid)

## checklists-admin-question-options
Module: `waldur_api_client.api.checklists_admin_question_options`

- `checklists_admin_question_options_list` GET `/api/checklists-admin-question-options/` (1 query param)
- `checklists_admin_question_options_count` HEAD `/api/checklists-admin-question-options/` — Get number of items in the collection matching the request parameters (1 query param)
- `checklists_admin_question_options_create` POST `/api/checklists-admin-question-options/` (request body)
- `checklists_admin_question_options_retrieve` GET `/api/checklists-admin-question-options/{uuid}/` (path: uuid)
- `checklists_admin_question_options_update` PUT `/api/checklists-admin-question-options/{uuid}/` (path: uuid | request body)
- `checklists_admin_question_options_partial_update` PATCH `/api/checklists-admin-question-options/{uuid}/` (path: uuid | request body)
- `checklists_admin_question_options_destroy` DELETE `/api/checklists-admin-question-options/{uuid}/` (path: uuid)

## checklists-admin-questions
Module: `waldur_api_client.api.checklists_admin_questions`

- `checklists_admin_questions_list` GET `/api/checklists-admin-questions/` (3 query params)
- `checklists_admin_questions_count` HEAD `/api/checklists-admin-questions/` — Get number of items in the collection matching the request parameters (3 query params)
- `checklists_admin_questions_create` POST `/api/checklists-admin-questions/` (request body)
- `checklists_admin_questions_retrieve` GET `/api/checklists-admin-questions/{uuid}/` (path: uuid)
- `checklists_admin_questions_update` PUT `/api/checklists-admin-questions/{uuid}/` (path: uuid | request body)
- `checklists_admin_questions_partial_update` PATCH `/api/checklists-admin-questions/{uuid}/` (path: uuid | request body)
- `checklists_admin_questions_destroy` DELETE `/api/checklists-admin-questions/{uuid}/` (path: uuid)
- `checklists_admin_questions_duplicate` POST `/api/checklists-admin-questions/{uuid}/duplicate/` — Copy the question right after it in its checklist, as '<text> (copy)', with its options and its own conditions; a repeating group is copied with its questions (path: uuid)

## coi-detection-jobs
Module: `waldur_api_client.api.coi_detection_jobs`

- `coi_detection_jobs_list` GET `/api/coi-detection-jobs/` (4 query params)
- `coi_detection_jobs_count` HEAD `/api/coi-detection-jobs/` — Get number of items in the collection matching the request parameters (4 query params)
- `coi_detection_jobs_retrieve` GET `/api/coi-detection-jobs/{uuid}/` (path: uuid)

## coi-disclosures
Module: `waldur_api_client.api.coi_disclosures`

- `coi_disclosures_list` GET `/api/coi-disclosures/` (5 query params)
- `coi_disclosures_count` HEAD `/api/coi-disclosures/` — Get number of items in the collection matching the request parameters (5 query params)
- `coi_disclosures_create` POST `/api/coi-disclosures/` (request body)
- `coi_disclosures_retrieve` GET `/api/coi-disclosures/{uuid}/` (path: uuid)
- `coi_disclosures_withdraw` POST `/api/coi-disclosures/{uuid}/withdraw/` — Withdraw a disclosure the caller filed (path: uuid)

## component-user-usage-limits
Module: `waldur_api_client.api.component_user_usage_limits`

- `component_user_usage_limits_list` GET `/api/component-user-usage-limits/` — List component usage limits for users (5 query params)
- `component_user_usage_limits_count` HEAD `/api/component-user-usage-limits/` — List component usage limits for users (5 query params)
- `component_user_usage_limits_create` POST `/api/component-user-usage-limits/` — Create a component usage limit for a user (request body)
- `component_user_usage_limits_retrieve` GET `/api/component-user-usage-limits/{uuid}/` — Retrieve a component usage limit (path: uuid)
- `component_user_usage_limits_update` PUT `/api/component-user-usage-limits/{uuid}/` — Update a component usage limit (path: uuid | request body)
- `component_user_usage_limits_partial_update` PATCH `/api/component-user-usage-limits/{uuid}/` — Partially update a component usage limit (path: uuid | request body)
- `component_user_usage_limits_destroy` DELETE `/api/component-user-usage-limits/{uuid}/` — Delete a component usage limit (path: uuid)

## configuration
Module: `waldur_api_client.api.configuration`

- `configuration_retrieve` GET `/api/configuration/` — Get public configuration (no params)

## conflicts-of-interest
Module: `waldur_api_client.api.conflicts_of_interest`

- `conflicts_of_interest_list` GET `/api/conflicts-of-interest/` (10 query params)
- `conflicts_of_interest_count` HEAD `/api/conflicts-of-interest/` — Get number of items in the collection matching the request parameters (10 query params)
- `conflicts_of_interest_retrieve` GET `/api/conflicts-of-interest/{uuid}/` (path: uuid)
- `conflicts_of_interest_update` PUT `/api/conflicts-of-interest/{uuid}/` (path: uuid | request body)
- `conflicts_of_interest_partial_update` PATCH `/api/conflicts-of-interest/{uuid}/` (path: uuid | request body)
- `conflicts_of_interest_dismiss` POST `/api/conflicts-of-interest/{uuid}/dismiss/` — Dismiss a pending conflict of interest (not a real conflict) (path: uuid | request body)
- `conflicts_of_interest_recuse` POST `/api/conflicts-of-interest/{uuid}/recuse/` — Recuse the reviewer from the proposal over a pending conflict (path: uuid | request body)
- `conflicts_of_interest_waive` POST `/api/conflicts-of-interest/{uuid}/waive/` — Waive a pending conflict with a management plan (path: uuid | request body)

## credit-transactions
Module: `waldur_api_client.api.credit_transactions`

- `credit_transactions_list` GET `/api/credit-transactions/` (11 query params)
- `credit_transactions_count` HEAD `/api/credit-transactions/` — Get number of items in the collection matching the request parameters (11 query params)
- `credit_transactions_retrieve` GET `/api/credit-transactions/{uuid}/` (path: uuid)

## customer-affiliates
Module: `waldur_api_client.api.customer_affiliates`

- `customer_affiliates_list` GET `/api/customer-affiliates/` (6 query params)
- `customer_affiliates_count` HEAD `/api/customer-affiliates/` — Get number of items in the collection matching the request parameters (6 query params)
- `customer_affiliates_create` POST `/api/customer-affiliates/` (request body)
- `customer_affiliates_retrieve` GET `/api/customer-affiliates/{uuid}/` (path: uuid)
- `customer_affiliates_update` PUT `/api/customer-affiliates/{uuid}/` (path: uuid | request body)
- `customer_affiliates_partial_update` PATCH `/api/customer-affiliates/{uuid}/` (path: uuid | request body)
- `customer_affiliates_destroy` DELETE `/api/customer-affiliates/{uuid}/` (path: uuid)
- `customer_affiliates_accruals_list` GET `/api/customer-affiliates/{uuid}/accruals/` — List fees accrued from this affiliate link (path: uuid | 6 query params)
- `customer_affiliates_earnings_retrieve` GET `/api/customer-affiliates/{uuid}/earnings/` — Earnings summary of this affiliate link: lifetime total, per-month series, the affiliate organization's withdrawable credit balance and the fee the current month is expected to earn (path: uuid)

## customer-credits
Module: `waldur_api_client.api.customer_credits`

- `customer_credits_list` GET `/api/customer-credits/` (5 query params)
- `customer_credits_count` HEAD `/api/customer-credits/` — Get number of items in the collection matching the request parameters (5 query params)
- `customer_credits_create` POST `/api/customer-credits/` (request body)
- `customer_credits_retrieve` GET `/api/customer-credits/{uuid}/` (path: uuid)
- `customer_credits_update` PUT `/api/customer-credits/{uuid}/` (path: uuid | request body)
- `customer_credits_partial_update` PATCH `/api/customer-credits/{uuid}/` (path: uuid | request body)
- `customer_credits_destroy` DELETE `/api/customer-credits/{uuid}/` (path: uuid)
- `customer_credits_adjust_withdrawable` POST `/api/customer-credits/{uuid}/adjust_withdrawable/` — Staff adjustment of the withdrawable part of the credit (path: uuid | request body)
- `customer_credits_apply_compensations` POST `/api/customer-credits/{uuid}/apply_compensations/` (path: uuid)
- `customer_credits_clear_compensations` POST `/api/customer-credits/{uuid}/clear_compensations/` (path: uuid)
- `customer_credits_consumptions_list` GET `/api/customer-credits/{uuid}/consumptions/` — Get credit consumption history grouped by month (path: uuid | 5 query params)
- `customer_credits_reclassify` POST `/api/customer-credits/{uuid}/reclassify/` — Mark part of the granted credit as paid, e (path: uuid | request body)
- `customer_credits_top_up` POST `/api/customer-credits/{uuid}/top_up/` — Record a customer prepayment as paid credit (path: uuid | request body)

## customer-permissions-reviews
Module: `waldur_api_client.api.customer_permissions_reviews`

- `customer_permissions_reviews_list` GET `/api/customer-permissions-reviews/` (5 query params)
- `customer_permissions_reviews_count` HEAD `/api/customer-permissions-reviews/` — Get number of items in the collection matching the request parameters (5 query params)
- `customer_permissions_reviews_retrieve` GET `/api/customer-permissions-reviews/{uuid}/` (path: uuid)
- `customer_permissions_reviews_close` POST `/api/customer-permissions-reviews/{uuid}/close/` — Close customer permission review (path: uuid)

## customer-quotas
Module: `waldur_api_client.api.customer_quotas`

- `customer_quotas_list` GET `/api/customer-quotas/` — List customer quotas (2 query params)
- `customer_quotas_count` HEAD `/api/customer-quotas/` — Get number of items in the collection matching the request parameters (2 query params)

## customer-role-concealments
Module: `waldur_api_client.api.customer_role_concealments`

- `customer_role_concealments_list` GET `/api/customer-role-concealments/` (2 query params)
- `customer_role_concealments_count` HEAD `/api/customer-role-concealments/` — Get number of items in the collection matching the request parameters (2 query params)
- `customer_role_concealments_create` POST `/api/customer-role-concealments/` (request body)
- `customer_role_concealments_retrieve` GET `/api/customer-role-concealments/{uuid}/` (path: uuid)
- `customer_role_concealments_destroy` DELETE `/api/customer-role-concealments/{uuid}/` (path: uuid)

## customers
Module: `waldur_api_client.api.customers`

- `customers_list` GET `/api/customers/` — List customers (24 query params)
- `customers_count` HEAD `/api/customers/` — List customers (23 query params)
- `customers_create` POST `/api/customers/` — Create a new customer (request body)
- `customers_countries_list` GET `/api/customers/countries/` — Get list of available countries (23 query params)
- `customers_countries_count` HEAD `/api/customers/countries/` — Get list of available countries (23 query params)
- `customers_project_metadata_compliance_details_list` GET `/api/customers/{customer_uuid}/project-metadata-compliance-details/` — Get detailed project metadata compliance (path: customer_uuid | 1 query param)
- `customers_project_metadata_compliance_details_count` HEAD `/api/customers/{customer_uuid}/project-metadata-compliance-details/` — Get detailed project metadata compliance (path: customer_uuid | 1 query param)
- `customers_project_metadata_compliance_overview_list` GET `/api/customers/{customer_uuid}/project-metadata-compliance-overview/` — Get project metadata compliance overview (path: customer_uuid)
- `customers_project_metadata_compliance_overview_count` HEAD `/api/customers/{customer_uuid}/project-metadata-compliance-overview/` — Get project metadata compliance overview (path: customer_uuid)
- `customers_project_metadata_compliance_projects_list` GET `/api/customers/{customer_uuid}/project-metadata-compliance-projects/` — List projects with compliance data (path: customer_uuid)
- `customers_project_metadata_compliance_projects_count` HEAD `/api/customers/{customer_uuid}/project-metadata-compliance-projects/` — List projects with compliance data (path: customer_uuid)
- `customers_project_metadata_question_answers_list` GET `/api/customers/{customer_uuid}/project-metadata-question-answers/` — List questions with project answers (path: customer_uuid)
- `customers_project_metadata_question_answers_count` HEAD `/api/customers/{customer_uuid}/project-metadata-question-answers/` — List questions with project answers (path: customer_uuid)
- `customers_users_list` GET `/api/customers/{customer_uuid}/users/` — List users of a customer (path: customer_uuid | 19 query params)
- `customers_users_count` HEAD `/api/customers/{customer_uuid}/users/` — List users of a customer (path: customer_uuid | 18 query params)
- `customers_retrieve` GET `/api/customers/{uuid}/` — Retrieve customer details (path: uuid | 1 query param)
- `customers_update` PUT `/api/customers/{uuid}/` — Update a customer (path: uuid | request body)
- `customers_partial_update` PATCH `/api/customers/{uuid}/` — Partially update a customer (path: uuid | request body)
- `customers_destroy` DELETE `/api/customers/{uuid}/` — Delete a customer (path: uuid)
- `customers_add_user` POST `/api/customers/{uuid}/add_user/` — Grant a role to a user (path: uuid | request body)
- `customers_contact` POST `/api/customers/{uuid}/contact/` — Update customer contact details (path: uuid | request body)
- `customers_delete_user` POST `/api/customers/{uuid}/delete_user/` — Revoke a role from a user (path: uuid | request body)
- `customers_history_list` GET `/api/customers/{uuid}/history/` — Get version history (path: uuid | 25 query params)
- `customers_history_at_retrieve` GET `/api/customers/{uuid}/history/at/` — Get object state at a specific timestamp (path: uuid | 1 query param)
- `customers_list_users_list` GET `/api/customers/{uuid}/list_users/` — List users and their roles in a scope (path: uuid | 11 query params)
- `customers_list_users_count` HEAD `/api/customers/{uuid}/list_users/` — List users and their roles in a scope (path: uuid | 11 query params)
- `customers_membership_review` POST `/api/customers/{uuid}/membership-review/` — Update membership review settings (path: uuid | request body)
- `customers_project_digest_config_retrieve` GET `/api/customers/{uuid}/project-digest-config/` — Get project digest configuration (path: uuid)
- `customers_project_digest_config_preview` POST `/api/customers/{uuid}/project-digest-config/preview/` — Preview digest for a project (path: uuid | request body)
- `customers_project_digest_config_send_test` POST `/api/customers/{uuid}/project-digest-config/send-test/` — Send a test digest email (path: uuid)
- `customers_providers_list` GET `/api/customers/{uuid}/providers/` — List service providers serving this customer (path: uuid | 24 query params)
- `customers_stats_retrieve` GET `/api/customers/{uuid}/stats/` — Get customer resource usage statistics (path: uuid | 2 query params)
- `customers_update_project_digest_config_update` PUT `/api/customers/{uuid}/update-project-digest-config/` — Update project digest configuration (path: uuid | request body)
- `customers_update_project_digest_config_partial_update` PATCH `/api/customers/{uuid}/update-project-digest-config/` — Update project digest configuration (path: uuid | request body)
- `customers_update_default_affiliations` POST `/api/customers/{uuid}/update_default_affiliations/` — Update default affiliations for an organization (path: uuid | request body)
- `customers_update_organization_groups` POST `/api/customers/{uuid}/update_organization_groups/` — Update organization groups for a customer (path: uuid | request body)
- `customers_update_user` POST `/api/customers/{uuid}/update_user/` — Update a user's role expiration (path: uuid | request body)

## daily-quotas
Module: `waldur_api_client.api.daily_quotas`

- `daily_quotas_retrieve` GET `/api/daily-quotas/` (4 query params)

## data-access-logs
Module: `waldur_api_client.api.data_access_logs`

- `data_access_logs_list` GET `/api/data-access-logs/` (7 query params)
- `data_access_logs_count` HEAD `/api/data-access-logs/` — Get number of items in the collection matching the request parameters (7 query params)
- `data_access_logs_retrieve` GET `/api/data-access-logs/{uuid}/` (path: uuid)
- `data_access_logs_destroy` DELETE `/api/data-access-logs/{uuid}/` (path: uuid)

## database-stats
Module: `waldur_api_client.api.database_stats`

- `database_stats_retrieve` GET `/api/database-stats/` — Get comprehensive database statistics (no params)

## debug
Module: `waldur_api_client.api.debug`

- `debug_email_config_retrieve` GET `/api/debug/email/config/` — Audit the outgoing email configuration (no params)
- `debug_email_config_count` HEAD `/api/debug/email/config/` — Audit the outgoing email configuration (no params)
- `debug_email_probe` POST `/api/debug/email/probe/` — Test the SMTP connection (no params)
- `debug_email_send_test` POST `/api/debug/email/send_test/` — Send a test email (request body)
- `debug_pubsub_circuit_breaker_retrieve` GET `/api/debug/pubsub/circuit_breaker/` — Get circuit breaker state (no params)
- `debug_pubsub_circuit_breaker_count` HEAD `/api/debug/pubsub/circuit_breaker/` — Get circuit breaker state (no params)
- `debug_pubsub_circuit_breaker_reset` POST `/api/debug/pubsub/circuit_breaker_reset/` — Reset circuit breaker (no params)
- `debug_pubsub_dead_letter_queue_retrieve` GET `/api/debug/pubsub/dead_letter_queue/` — Get dead letter queue status (no params)
- `debug_pubsub_dead_letter_queue_count` HEAD `/api/debug/pubsub/dead_letter_queue/` — Get dead letter queue status (no params)
- `debug_pubsub_message_state_cache_retrieve` GET `/api/debug/pubsub/message_state_cache/` — Get message state cache statistics (no params)
- `debug_pubsub_message_state_cache_count` HEAD `/api/debug/pubsub/message_state_cache/` — Get message state cache statistics (no params)
- `debug_pubsub_metrics_retrieve` GET `/api/debug/pubsub/metrics/` — Get publishing metrics (no params)
- `debug_pubsub_metrics_count` HEAD `/api/debug/pubsub/metrics/` — Get publishing metrics (no params)
- `debug_pubsub_metrics_reset` POST `/api/debug/pubsub/metrics_reset/` — Reset publishing metrics (no params)
- `debug_pubsub_overview_retrieve` GET `/api/debug/pubsub/overview/` — Get pubsub system health overview (no params)
- `debug_pubsub_overview_count` HEAD `/api/debug/pubsub/overview/` — Get pubsub system health overview (no params)
- `debug_pubsub_queues_retrieve` GET `/api/debug/pubsub/queues/` — Get subscription queues overview (no params)
- `debug_pubsub_queues_count` HEAD `/api/debug/pubsub/queues/` — Get subscription queues overview (no params)

## demo-preset-status
Module: `waldur_api_client.api.demo_preset_status`

- `demo_preset_status_retrieve` GET `/api/demo-preset-status/` — Demo preset load status (no params)

## digitalocean-droplets
Module: `waldur_api_client.api.digitalocean_droplets`

- `digitalocean_droplets_list` GET `/api/digitalocean-droplets/` (18 query params)
- `digitalocean_droplets_count` HEAD `/api/digitalocean-droplets/` — Get number of items in the collection matching the request parameters (17 query params)
- `digitalocean_droplets_create` POST `/api/digitalocean-droplets/` (request body)
- `digitalocean_droplets_retrieve` GET `/api/digitalocean-droplets/{uuid}/` (path: uuid | 1 query param)
- `digitalocean_droplets_update` PUT `/api/digitalocean-droplets/{uuid}/` (path: uuid | request body)
- `digitalocean_droplets_partial_update` PATCH `/api/digitalocean-droplets/{uuid}/` (path: uuid | request body)
- `digitalocean_droplets_destroy` DELETE `/api/digitalocean-droplets/{uuid}/` (path: uuid)
- `digitalocean_droplets_pull` POST `/api/digitalocean-droplets/{uuid}/pull/` — Synchronize resource state (path: uuid)
- `digitalocean_droplets_resize` POST `/api/digitalocean-droplets/{uuid}/resize/` — To resize droplet, submit a POST request to the instance URL, specifying URI of a target size (path: uuid | request body)
- `digitalocean_droplets_restart` POST `/api/digitalocean-droplets/{uuid}/restart/` (path: uuid)
- `digitalocean_droplets_set_erred` POST `/api/digitalocean-droplets/{uuid}/set_erred/` — Mark resource as ERRED (path: uuid | request body)
- `digitalocean_droplets_set_ok` POST `/api/digitalocean-droplets/{uuid}/set_ok/` — Mark resource as OK (path: uuid)
- `digitalocean_droplets_start` POST `/api/digitalocean-droplets/{uuid}/start/` (path: uuid)
- `digitalocean_droplets_stop` POST `/api/digitalocean-droplets/{uuid}/stop/` (path: uuid)
- `digitalocean_droplets_unlink` POST `/api/digitalocean-droplets/{uuid}/unlink/` — Unlink resource (path: uuid)

## digitalocean-images
Module: `waldur_api_client.api.digitalocean_images`

- `digitalocean_images_list` GET `/api/digitalocean-images/` (5 query params)
- `digitalocean_images_count` HEAD `/api/digitalocean-images/` — Get number of items in the collection matching the request parameters (5 query params)
- `digitalocean_images_retrieve` GET `/api/digitalocean-images/{uuid}/` (path: uuid)

## digitalocean-regions
Module: `waldur_api_client.api.digitalocean_regions`

- `digitalocean_regions_list` GET `/api/digitalocean-regions/` (2 query params)
- `digitalocean_regions_count` HEAD `/api/digitalocean-regions/` — Get number of items in the collection matching the request parameters (2 query params)
- `digitalocean_regions_retrieve` GET `/api/digitalocean-regions/{uuid}/` (path: uuid)

## digitalocean-sizes
Module: `waldur_api_client.api.digitalocean_sizes`

- `digitalocean_sizes_list` GET `/api/digitalocean-sizes/` (5 query params)
- `digitalocean_sizes_count` HEAD `/api/digitalocean-sizes/` — Get number of items in the collection matching the request parameters (5 query params)
- `digitalocean_sizes_retrieve` GET `/api/digitalocean-sizes/{uuid}/` (path: uuid)

## docs-search
Module: `waldur_api_client.api.docs_search`

- `docs_search_retrieve` GET `/api/docs-search/` — Search the documentation of this release (2 query params)

## email-logs
Module: `waldur_api_client.api.email_logs`

- `email_logs_list` GET `/api/email-logs/` (5 query params)
- `email_logs_count` HEAD `/api/email-logs/` — Get number of items in the collection matching the request parameters (5 query params)
- `email_logs_retrieve` GET `/api/email-logs/{uuid}/` (path: uuid)

## event-consumers
Module: `waldur_api_client.api.event_consumers`

- `event_consumers_list` GET `/api/event-consumers/` (5 query params)
- `event_consumers_count` HEAD `/api/event-consumers/` — Get number of items in the collection matching the request parameters (5 query params)
- `event_consumers_register` POST `/api/event-consumers/register/` — Register (or refresh) an event-consumer queue for the calling user (request body)
- `event_consumers_register_webhook` POST `/api/event-consumers/register_webhook/` — Create a webhook event consumer: the same messages a queue consumer receives are POSTed as JSON to `webhook_url` instead (request body)
- `event_consumers_destroy` DELETE `/api/event-consumers/{uuid}/` (path: uuid)
- `event_consumers_resync` POST `/api/event-consumers/{uuid}/resync/` — Replay the current state to a global consumer, through its own transport and filters, so a receiver that starts late can seed itself (path: uuid)
- `event_consumers_update_webhook` POST `/api/event-consumers/{uuid}/update_webhook/` — Change a webhook consumer's destination URL, object types or payload filters (path: uuid | request body)

## event-subscription-queues
Module: `waldur_api_client.api.event_subscription_queues`

- `event_subscription_queues_list` GET `/api/event-subscription-queues/` (4 query params)
- `event_subscription_queues_count` HEAD `/api/event-subscription-queues/` — Get number of items in the collection matching the request parameters (4 query params)
- `event_subscription_queues_retrieve` GET `/api/event-subscription-queues/{uuid}/` — DEPRECATED: superseded by the unified EventConsumer path (POST /api/event-consumers/register/) (path: uuid)
- `event_subscription_queues_destroy` DELETE `/api/event-subscription-queues/{uuid}/` (path: uuid)

## event-subscriptions
Module: `waldur_api_client.api.event_subscriptions`

- `event_subscriptions_list` GET `/api/event-subscriptions/` (3 query params)
- `event_subscriptions_count` HEAD `/api/event-subscriptions/` — Get number of items in the collection matching the request parameters (3 query params)
- `event_subscriptions_create` POST `/api/event-subscriptions/` — DEPRECATED: superseded by the unified EventConsumer path (POST /api/event-consumers/register/) (request body)
- `event_subscriptions_retrieve` GET `/api/event-subscriptions/{uuid}/` (path: uuid)
- `event_subscriptions_destroy` DELETE `/api/event-subscriptions/{uuid}/` (path: uuid)
- `event_subscriptions_create_queue` POST `/api/event-subscriptions/{uuid}/create_queue/` — Create a RabbitMQ queue for receiving events for a specific offering and object type (path: uuid | request body)

## events
Module: `waldur_api_client.api.events`

- `events_list` GET `/api/events/` — Events, newest first (15 query params)
- `events_count` HEAD `/api/events/` — Get number of items in the collection matching the request parameters (14 query params)
- `events_count_retrieve` GET `/api/events/count/` (no params)
- `events_count_count` HEAD `/api/events/count/` — Get number of items in the collection matching the request parameters (no params)
- `events_event_groups_retrieve` GET `/api/events/event_groups/` — Returns a list of groups with event types (no params)
- `events_event_groups_count` HEAD `/api/events/event_groups/` — Get number of items in the collection matching the request parameters (no params)
- `events_scope_types_retrieve` GET `/api/events/scope_types/` — Returns a list of scope types acceptable by events filter (no params)
- `events_scope_types_count` HEAD `/api/events/scope_types/` — Get number of items in the collection matching the request parameters (no params)
- `events_retrieve` GET `/api/events/{id}/` (path: id | 1 query param)

## events-stats
Module: `waldur_api_client.api.events_stats`

- `events_stats_list` GET `/api/events-stats/` (4 query params)
- `events_stats_count` HEAD `/api/events-stats/` — Get number of items in the collection matching the request parameters (4 query params)

## expertise-categories
Module: `waldur_api_client.api.expertise_categories`

- `expertise_categories_list` GET `/api/expertise-categories/` (5 query params)
- `expertise_categories_count` HEAD `/api/expertise-categories/` — Get number of items in the collection matching the request parameters (5 query params)
- `expertise_categories_retrieve` GET `/api/expertise-categories/{uuid}/` (path: uuid)

## export-pdf
Module: `waldur_api_client.api.export_pdf`

- `export_pdf` POST `/api/export-pdf/` — Export a table or chart as PDF (request body)

## external-links
Module: `waldur_api_client.api.external_links`

- `external_links_list` GET `/api/external-links/` — List external links (2 query params)
- `external_links_count` HEAD `/api/external-links/` — List external links (2 query params)
- `external_links_create` POST `/api/external-links/` — Create an external link (request body)
- `external_links_retrieve` GET `/api/external-links/{uuid}/` — Retrieve external link (path: uuid)
- `external_links_update` PUT `/api/external-links/{uuid}/` — Update an external link (path: uuid | request body)
- `external_links_partial_update` PATCH `/api/external-links/{uuid}/` — Partially update an external link (path: uuid | request body)
- `external_links_destroy` DELETE `/api/external-links/{uuid}/` — Delete an external link (path: uuid)

## feature-rules
Module: `waldur_api_client.api.feature_rules`

- `feature_rules_list` GET `/api/feature-rules/` — Rules that turn a user-scoped feature flag, or a micro-app, on for the users they match (3 query params)
- `feature_rules_count` HEAD `/api/feature-rules/` — Get number of items in the collection matching the request parameters (3 query params)
- `feature_rules_create` POST `/api/feature-rules/` — Rules that turn a user-scoped feature flag, or a micro-app, on for the users they match (request body)
- `feature_rules_retrieve` GET `/api/feature-rules/{uuid}/` — Rules that turn a user-scoped feature flag, or a micro-app, on for the users they match (path: uuid)
- `feature_rules_update` PUT `/api/feature-rules/{uuid}/` — Rules that turn a user-scoped feature flag, or a micro-app, on for the users they match (path: uuid | request body)
- `feature_rules_partial_update` PATCH `/api/feature-rules/{uuid}/` — Rules that turn a user-scoped feature flag, or a micro-app, on for the users they match (path: uuid | request body)
- `feature_rules_destroy` DELETE `/api/feature-rules/{uuid}/` — Rules that turn a user-scoped feature flag, or a micro-app, on for the users they match (path: uuid)
- `feature_rules_matched_users_retrieve` GET `/api/feature-rules/{uuid}/matched-users/` — Users a feature rule matches (path: uuid)
- `feature_rules_test_match` POST `/api/feature-rules/{uuid}/test-match/` — Evaluate a feature rule against a user (path: uuid | request body)

## feature-values
Module: `waldur_api_client.api.feature_values`

- `feature_values` POST `/api/feature-values/` — Update feature flags (request body)

## feedback-collectors
Module: `waldur_api_client.api.feedback_collectors`

- `feedback_collectors_list` GET `/api/feedback-collectors/` (3 query params)
- `feedback_collectors_count` HEAD `/api/feedback-collectors/` — Get number of items in the collection matching the request parameters (3 query params)
- `feedback_collectors_create` POST `/api/feedback-collectors/` (request body)
- `feedback_collectors_audience_preview` POST `/api/feedback-collectors/audience_preview/` — Who rules being edited would reach, for collectors and surveys alike, before they are saved (request body)
- `feedback_collectors_available_retrieve` GET `/api/feedback-collectors/available/` — The collector the current user would send feedback to now, if any (no params)
- `feedback_collectors_available_count` HEAD `/api/feedback-collectors/available/` — Get number of items in the collection matching the request parameters (no params)
- `feedback_collectors_retrieve` GET `/api/feedback-collectors/{uuid}/` (path: uuid)
- `feedback_collectors_update` PUT `/api/feedback-collectors/{uuid}/` (path: uuid | request body)
- `feedback_collectors_partial_update` PATCH `/api/feedback-collectors/{uuid}/` (path: uuid | request body)
- `feedback_collectors_destroy` DELETE `/api/feedback-collectors/{uuid}/` (path: uuid)
- `feedback_collectors_audience_size_retrieve` GET `/api/feedback-collectors/{uuid}/audience_size/` (path: uuid)
- `feedback_collectors_check_user_retrieve` GET `/api/feedback-collectors/{uuid}/check_user/` (path: uuid | 1 query param)

## feedback-reports
Module: `waldur_api_client.api.feedback_reports`

- `feedback_reports_list` GET `/api/feedback-reports/` (20 query params)
- `feedback_reports_count` HEAD `/api/feedback-reports/` — Get number of items in the collection matching the request parameters (20 query params)
- `feedback_reports_create` POST `/api/feedback-reports/` (request body)
- `feedback_reports_bulk_delete` POST `/api/feedback-reports/bulk_delete/` — Delete every listed report, or none of them if any is unknown (request body)
- `feedback_reports_export` POST `/api/feedback-reports/export/` — Download an anonymised zip of the reports the list filters match, or of the listed ones, to share with vendors (20 query params | request body)
- `feedback_reports_facets_list` GET `/api/feedback-reports/facets/` — Count the values each filter can still take (23 query params)
- `feedback_reports_import_backend_ids` POST `/api/feedback-reports/import_backend_ids/` — Set vendor ticket ids from a list of rows (request body)
- `feedback_reports_retrieve` GET `/api/feedback-reports/{uuid}/` (path: uuid)
- `feedback_reports_partial_update` PATCH `/api/feedback-reports/{uuid}/` (path: uuid | request body)
- `feedback_reports_destroy` DELETE `/api/feedback-reports/{uuid}/` (path: uuid)
- `feedback_reports_escalate` POST `/api/feedback-reports/{uuid}/escalate/` — Create a support request from the report, with the author as caller and the screenshot attached, and link it to the report (path: uuid)
- `feedback_reports_set_backend_id` POST `/api/feedback-reports/{uuid}/set_backend_id/` — Set the id of the ticket a vendor opened for the report (path: uuid | request body)

## feedback-requests
Module: `waldur_api_client.api.feedback_requests`

- `feedback_requests_list` GET `/api/feedback-requests/` (6 query params)
- `feedback_requests_count` HEAD `/api/feedback-requests/` — Get number of items in the collection matching the request parameters (6 query params)
- `feedback_requests_retrieve` GET `/api/feedback-requests/{uuid}/` (path: uuid)
- `feedback_requests_checklist_retrieve` GET `/api/feedback-requests/{uuid}/checklist/` — Get checklist with questions and existing answers (path: uuid | 1 query param)
- `feedback_requests_completion_status_retrieve` GET `/api/feedback-requests/{uuid}/completion_status/` — Get checklist completion status (path: uuid)
- `feedback_requests_dismiss` POST `/api/feedback-requests/{uuid}/dismiss/` (path: uuid)
- `feedback_requests_later` POST `/api/feedback-requests/{uuid}/later/` — Postpone the prompt (path: uuid | request body)
- `feedback_requests_submit_answers` POST `/api/feedback-requests/{uuid}/submit_answers/` — Submit answers (path: uuid | request body)
- `feedback_requests_upload_answer_file` POST `/api/feedback-requests/{uuid}/upload_answer_file/` — Upload one file for a FILE or MULTIPLE_FILES question, apart from the answers (path: uuid | request body)

## feedback-surveys
Module: `waldur_api_client.api.feedback_surveys`

- `feedback_surveys_list` GET `/api/feedback-surveys/` (2 query params)
- `feedback_surveys_count` HEAD `/api/feedback-surveys/` — Get number of items in the collection matching the request parameters (2 query params)
- `feedback_surveys_create` POST `/api/feedback-surveys/` (request body)
- `feedback_surveys_prompt` POST `/api/feedback-surveys/prompt/` — Return the survey to show the current user now, if any, and count it as a prompt (no params)
- `feedback_surveys_retrieve` GET `/api/feedback-surveys/{uuid}/` (path: uuid)
- `feedback_surveys_update` PUT `/api/feedback-surveys/{uuid}/` (path: uuid | request body)
- `feedback_surveys_partial_update` PATCH `/api/feedback-surveys/{uuid}/` (path: uuid | request body)
- `feedback_surveys_destroy` DELETE `/api/feedback-surveys/{uuid}/` (path: uuid)
- `feedback_surveys_audience_size_retrieve` GET `/api/feedback-surveys/{uuid}/audience_size/` (path: uuid)
- `feedback_surveys_check_user_retrieve` GET `/api/feedback-surveys/{uuid}/check_user/` (path: uuid | 1 query param)
- `feedback_surveys_summary_retrieve` GET `/api/feedback-surveys/{uuid}/summary/` (path: uuid)

## financial-reports
Module: `waldur_api_client.api.financial_reports`

- `financial_reports_list` GET `/api/financial-reports/` (25 query params)
- `financial_reports_count` HEAD `/api/financial-reports/` — Get number of items in the collection matching the request parameters (25 query params)
- `financial_reports_retrieve` GET `/api/financial-reports/{uuid}/` (path: uuid)

## freeipa-profiles
Module: `waldur_api_client.api.freeipa_profiles`

- `freeipa_profiles_list` GET `/api/freeipa-profiles/` (2 query params)
- `freeipa_profiles_count` HEAD `/api/freeipa-profiles/` — Get number of items in the collection matching the request parameters (2 query params)
- `freeipa_profiles_create` POST `/api/freeipa-profiles/` (request body)
- `freeipa_profiles_retrieve` GET `/api/freeipa-profiles/{uuid}/` (path: uuid)
- `freeipa_profiles_update` PUT `/api/freeipa-profiles/{uuid}/` (path: uuid | request body)
- `freeipa_profiles_partial_update` PATCH `/api/freeipa-profiles/{uuid}/` (path: uuid)
- `freeipa_profiles_update_ssh_keys` POST `/api/freeipa-profiles/{uuid}/update_ssh_keys/` — Update SSH keys for profile (path: uuid)

## global-user-roles
Module: `waldur_api_client.api.global_user_roles`

- `global_user_roles_list` GET `/api/global-user-roles/` (no params)
- `global_user_roles_count` HEAD `/api/global-user-roles/` — Get number of items in the collection matching the request parameters (no params)
- `global_user_roles_create` POST `/api/global-user-roles/` — Grant a site-wide role (request body)
- `global_user_roles_retrieve` GET `/api/global-user-roles/{uuid}/` (path: uuid)
- `global_user_roles_destroy` DELETE `/api/global-user-roles/{uuid}/` (path: uuid)

## helpdesk-health
Module: `waldur_api_client.api.helpdesk_health`

- `helpdesk_health_list` GET `/api/helpdesk-health/` (no params)

## helpdesk-stats
Module: `waldur_api_client.api.helpdesk_stats`

- `helpdesk_stats_retrieve` GET `/api/helpdesk-stats/` (no params)

## hooks
Module: `waldur_api_client.api.hooks`

- `hooks_list` GET `/api/hooks/` (7 query params)
- `hooks_count` HEAD `/api/hooks/` — Get number of items in the collection matching the request parameters (7 query params)

## hooks-email
Module: `waldur_api_client.api.hooks_email`

- `hooks_email_list` GET `/api/hooks-email/` (8 query params)
- `hooks_email_count` HEAD `/api/hooks-email/` — Get number of items in the collection matching the request parameters (8 query params)
- `hooks_email_create` POST `/api/hooks-email/` (request body)
- `hooks_email_retrieve` GET `/api/hooks-email/{uuid}/` (path: uuid)
- `hooks_email_update` PUT `/api/hooks-email/{uuid}/` (path: uuid | request body)
- `hooks_email_partial_update` PATCH `/api/hooks-email/{uuid}/` (path: uuid | request body)
- `hooks_email_destroy` DELETE `/api/hooks-email/{uuid}/` (path: uuid)

## hooks-web
Module: `waldur_api_client.api.hooks_web`

- `hooks_web_list` GET `/api/hooks-web/` (9 query params)
- `hooks_web_count` HEAD `/api/hooks-web/` — Get number of items in the collection matching the request parameters (9 query params)
- `hooks_web_create` POST `/api/hooks-web/` — When hook is activated, POST request is issued against destination URL with the following data: (request body)
- `hooks_web_retrieve` GET `/api/hooks-web/{uuid}/` (path: uuid)
- `hooks_web_update` PUT `/api/hooks-web/{uuid}/` (path: uuid | request body)
- `hooks_web_partial_update` PATCH `/api/hooks-web/{uuid}/` (path: uuid | request body)
- `hooks_web_destroy` DELETE `/api/hooks-web/{uuid}/` (path: uuid)

## hpc-workspaces
Module: `waldur_api_client.api.hpc_workspaces`

- `hpc_workspaces_list` GET `/api/hpc-workspaces/` — List HPC workspaces (1 query param)
- `hpc_workspaces_count` HEAD `/api/hpc-workspaces/` — List HPC workspaces (1 query param)
- `hpc_workspaces_retrieve` GET `/api/hpc-workspaces/{uuid}/` — HPC workspace overview (path: uuid)
- `hpc_workspaces_cluster_load_retrieve` GET `/api/hpc-workspaces/{uuid}/cluster_load/` — Node load and reservations of the cluster (path: uuid)
- `hpc_workspaces_file_content_retrieve` GET `/api/hpc-workspaces/{uuid}/file_content/` — View a file on the cluster (path: uuid | 1 query param)
- `hpc_workspaces_files_list` GET `/api/hpc-workspaces/{uuid}/files/` — List a directory on the cluster (path: uuid | 2 query params)
- `hpc_workspaces_job_stats_retrieve` GET `/api/hpc-workspaces/{uuid}/job_stats/` — Job statistics of the allocation (path: uuid | 1 query param)
- `hpc_workspaces_jobs_list` GET `/api/hpc-workspaces/{uuid}/jobs/` — List jobs of the allocation (path: uuid | 1 query param)
- `hpc_workspaces_jobs` POST `/api/hpc-workspaces/{uuid}/jobs/` — Submit a job to the allocation (path: uuid | request body)
- `hpc_workspaces_jobs_retrieve` GET `/api/hpc-workspaces/{uuid}/jobs/{job_id}/` — Get a job of the allocation (path: job_id, uuid)
- `hpc_workspaces_jobs_cancel` POST `/api/hpc-workspaces/{uuid}/jobs/{job_id}/cancel/` — Cancel a job of the allocation (path: job_id, uuid)
- `hpc_workspaces_jobs_output_retrieve` GET `/api/hpc-workspaces/{uuid}/jobs/{job_id}/output/` — Get the script and output of a job (path: job_id, uuid | 1 query param)
- `hpc_workspaces_jobs_performance_retrieve` GET `/api/hpc-workspaces/{uuid}/jobs/{job_id}/performance/` — Get the performance of a job over its run (path: job_id, uuid)
- `hpc_workspaces_jobs_performance_pdf_retrieve` GET `/api/hpc-workspaces/{uuid}/jobs/{job_id}/performance_pdf/` — Download the performance report of a job as PDF (path: job_id, uuid)
- `hpc_workspaces_output_series_retrieve` GET `/api/hpc-workspaces/{uuid}/output_series/` — Plot a job output file (path: uuid | 2 query params)
- `hpc_workspaces_partitions_list` GET `/api/hpc-workspaces/{uuid}/partitions/` — Partitions of the cluster (path: uuid)
- `hpc_workspaces_preview_script` POST `/api/hpc-workspaces/{uuid}/preview_script/` — Preview a batch script (path: uuid | request body)
- `hpc_workspaces_software_list` GET `/api/hpc-workspaces/{uuid}/software/` — Find software available on the cluster (path: uuid | 2 query params)
- `hpc_workspaces_usage_retrieve` GET `/api/hpc-workspaces/{uuid}/usage/` — Usage of the allocation against its limits (path: uuid)

## identity-bridge
Module: `waldur_api_client.api.identity_bridge`

- `identity_bridge` POST `/api/identity-bridge/` — Push user attributes from an ISD (request body)
- `identity_bridge_allowed_fields_retrieve` GET `/api/identity-bridge/allowed-fields/` — Get allowed Identity Bridge fields (no params)
- `identity_bridge_remove` POST `/api/identity-bridge/remove/` — Remove a user from an ISD (request body)
- `identity_bridge_stats_retrieve` GET `/api/identity-bridge/stats/` — Get Identity Bridge statistics (no params)

## identity-providers
Module: `waldur_api_client.api.identity_providers`

- `identity_providers_list` GET `/api/identity-providers/` (no params)
- `identity_providers_count` HEAD `/api/identity-providers/` — Get number of items in the collection matching the request parameters (no params)
- `identity_providers_create` POST `/api/identity-providers/` (request body)
- `identity_providers_discover_metadata` POST `/api/identity-providers/discover_metadata/` — Discover OIDC provider metadata (request body)
- `identity_providers_generate_mapping` POST `/api/identity-providers/generate-mapping/` — Generate default attribute mapping (request body)
- `identity_providers_retrieve` GET `/api/identity-providers/{provider}/` (path: provider)
- `identity_providers_update` PUT `/api/identity-providers/{provider}/` (path: provider | request body)
- `identity_providers_partial_update` PATCH `/api/identity-providers/{provider}/` (path: provider | request body)
- `identity_providers_destroy` DELETE `/api/identity-providers/{provider}/` (path: provider)

## infosystem-bindings
Module: `waldur_api_client.api.infosystem_bindings`

- `infosystem_bindings_list` GET `/api/infosystem-bindings/` (5 query params)
- `infosystem_bindings_count` HEAD `/api/infosystem-bindings/` — Get number of items in the collection matching the request parameters (5 query params)
- `infosystem_bindings_retrieve` GET `/api/infosystem-bindings/{uuid}/` (path: uuid)

## infosystem-components
Module: `waldur_api_client.api.infosystem_components`

- `infosystem_components_list` GET `/api/infosystem-components/` (3 query params)
- `infosystem_components_count` HEAD `/api/infosystem-components/` — Get number of items in the collection matching the request parameters (3 query params)
- `infosystem_components_create` POST `/api/infosystem-components/` (request body)
- `infosystem_components_retrieve` GET `/api/infosystem-components/{uuid}/` (path: uuid)
- `infosystem_components_update` PUT `/api/infosystem-components/{uuid}/` (path: uuid | request body)
- `infosystem_components_partial_update` PATCH `/api/infosystem-components/{uuid}/` (path: uuid | request body)
- `infosystem_components_destroy` DELETE `/api/infosystem-components/{uuid}/` (path: uuid)
- `infosystem_components_bind` POST `/api/infosystem-components/{uuid}/bind/` — Bind a resource, or an object inside it, to the component by hand (path: uuid | request body)
- `infosystem_components_unbind` POST `/api/infosystem-components/{uuid}/unbind/` — End a binding of the component (path: uuid | request body)

## infosystem-dependencies
Module: `waldur_api_client.api.infosystem_dependencies`

- `infosystem_dependencies_list` GET `/api/infosystem-dependencies/` (4 query params)
- `infosystem_dependencies_count` HEAD `/api/infosystem-dependencies/` — Get number of items in the collection matching the request parameters (4 query params)
- `infosystem_dependencies_create` POST `/api/infosystem-dependencies/` (request body)
- `infosystem_dependencies_retrieve` GET `/api/infosystem-dependencies/{uuid}/` (path: uuid)
- `infosystem_dependencies_update` PUT `/api/infosystem-dependencies/{uuid}/` (path: uuid | request body)
- `infosystem_dependencies_partial_update` PATCH `/api/infosystem-dependencies/{uuid}/` (path: uuid | request body)
- `infosystem_dependencies_destroy` DELETE `/api/infosystem-dependencies/{uuid}/` (path: uuid)

## infosystem-dr-gates
Module: `waldur_api_client.api.infosystem_dr_gates`

- `infosystem_dr_gates_list` GET `/api/infosystem-dr-gates/` (3 query params)
- `infosystem_dr_gates_count` HEAD `/api/infosystem-dr-gates/` — Get number of items in the collection matching the request parameters (3 query params)
- `infosystem_dr_gates_create` POST `/api/infosystem-dr-gates/` (request body)
- `infosystem_dr_gates_reorder` POST `/api/infosystem-dr-gates/reorder/` — Set the order of an infosystem's gates; within a position a
recovery passes them in this order (3 query params | request body)
- `infosystem_dr_gates_retrieve` GET `/api/infosystem-dr-gates/{uuid}/` (path: uuid)
- `infosystem_dr_gates_update` PUT `/api/infosystem-dr-gates/{uuid}/` (path: uuid | request body)
- `infosystem_dr_gates_partial_update` PATCH `/api/infosystem-dr-gates/{uuid}/` (path: uuid | request body)
- `infosystem_dr_gates_destroy` DELETE `/api/infosystem-dr-gates/{uuid}/` (path: uuid)

## infosystem-dr-operations
Module: `waldur_api_client.api.infosystem_dr_operations`

- `infosystem_dr_operations_list` GET `/api/infosystem-dr-operations/` (3 query params)
- `infosystem_dr_operations_count` HEAD `/api/infosystem-dr-operations/` — Get number of items in the collection matching the request parameters (3 query params)
- `infosystem_dr_operations_retrieve` GET `/api/infosystem-dr-operations/{uuid}/` (path: uuid)
- `infosystem_dr_operations_abort` POST `/api/infosystem-dr-operations/{uuid}/abort/` (path: uuid)
- `infosystem_dr_operations_command_retrieve` GET `/api/infosystem-dr-operations/{uuid}/command/` — The operation as a DR service executes it (DRIM §9 (path: uuid)
- `infosystem_dr_operations_events` POST `/api/infosystem-dr-operations/{uuid}/events/` — An event from the DR service executing the operation (DRIM §9 (path: uuid | request body)
- `infosystem_dr_operations_gate_approve` POST `/api/infosystem-dr-operations/{uuid}/gate_approve/` — Approve the recovery at an approval gate (path: uuid | request body)
- `infosystem_dr_operations_gate_complete` POST `/api/infosystem-dr-operations/{uuid}/gate_complete/` — Mark a manual step done (path: uuid | request body)
- `infosystem_dr_operations_gate_confirm` POST `/api/infosystem-dr-operations/{uuid}/gate_confirm/` — Confirm, as a custodian, that a secret the gate waits for was
supplied on the target (path: uuid | request body)
- `infosystem_dr_operations_timeline_list` GET `/api/infosystem-dr-operations/{uuid}/timeline/` — The events the DR service reported, in order: what it did, and
where it is (path: uuid | 3 query params)

## infosystem-dr-packages
Module: `waldur_api_client.api.infosystem_dr_packages`

- `infosystem_dr_packages_list` GET `/api/infosystem-dr-packages/` (1 query param)
- `infosystem_dr_packages_count` HEAD `/api/infosystem-dr-packages/` — Get number of items in the collection matching the request parameters (1 query param)
- `infosystem_dr_packages_retrieve` GET `/api/infosystem-dr-packages/{uuid}/` (path: uuid)

## infosystem-dr-profiles
Module: `waldur_api_client.api.infosystem_dr_profiles`

- `infosystem_dr_profiles_list` GET `/api/infosystem-dr-profiles/` (2 query params)
- `infosystem_dr_profiles_count` HEAD `/api/infosystem-dr-profiles/` — Get number of items in the collection matching the request parameters (2 query params)
- `infosystem_dr_profiles_create` POST `/api/infosystem-dr-profiles/` (request body)
- `infosystem_dr_profiles_retrieve` GET `/api/infosystem-dr-profiles/{uuid}/` (path: uuid)
- `infosystem_dr_profiles_update` PUT `/api/infosystem-dr-profiles/{uuid}/` (path: uuid | request body)
- `infosystem_dr_profiles_partial_update` PATCH `/api/infosystem-dr-profiles/{uuid}/` (path: uuid | request body)
- `infosystem_dr_profiles_destroy` DELETE `/api/infosystem-dr-profiles/{uuid}/` (path: uuid)

## infosystem-dr-status-links
Module: `waldur_api_client.api.infosystem_dr_status_links`

- `infosystem_dr_status_links_list` GET `/api/infosystem-dr-status-links/` (1 query param)
- `infosystem_dr_status_links_count` HEAD `/api/infosystem-dr-status-links/` — Get number of items in the collection matching the request parameters (1 query param)
- `infosystem_dr_status_links_create` POST `/api/infosystem-dr-status-links/` (request body)
- `infosystem_dr_status_links_retrieve` GET `/api/infosystem-dr-status-links/{uuid}/` (path: uuid)
- `infosystem_dr_status_links_revoke` POST `/api/infosystem-dr-status-links/{uuid}/revoke/` — End the link now; whoever holds it sees nothing from then on (path: uuid)

## infosystem-dr-stores
Module: `waldur_api_client.api.infosystem_dr_stores`

- `infosystem_dr_stores_list` GET `/api/infosystem-dr-stores/` (2 query params)
- `infosystem_dr_stores_count` HEAD `/api/infosystem-dr-stores/` — Get number of items in the collection matching the request parameters (2 query params)
- `infosystem_dr_stores_create` POST `/api/infosystem-dr-stores/` (request body)
- `infosystem_dr_stores_retrieve` GET `/api/infosystem-dr-stores/{uuid}/` (path: uuid)
- `infosystem_dr_stores_update` PUT `/api/infosystem-dr-stores/{uuid}/` (path: uuid | request body)
- `infosystem_dr_stores_partial_update` PATCH `/api/infosystem-dr-stores/{uuid}/` (path: uuid | request body)
- `infosystem_dr_stores_destroy` DELETE `/api/infosystem-dr-stores/{uuid}/` (path: uuid)

## infosystem-dr-validations
Module: `waldur_api_client.api.infosystem_dr_validations`

- `infosystem_dr_validations_list` GET `/api/infosystem-dr-validations/` (6 query params)
- `infosystem_dr_validations_count` HEAD `/api/infosystem-dr-validations/` — Get number of items in the collection matching the request parameters (6 query params)
- `infosystem_dr_validations_retrieve` GET `/api/infosystem-dr-validations/{uuid}/` (path: uuid | 1 query param)

## infosystem-environments
Module: `waldur_api_client.api.infosystem_environments`

- `infosystem_environments_list` GET `/api/infosystem-environments/` (8 query params)
- `infosystem_environments_count` HEAD `/api/infosystem-environments/` — Get number of items in the collection matching the request parameters (8 query params)
- `infosystem_environments_create` POST `/api/infosystem-environments/` (request body)
- `infosystem_environments_detect_proposed_dependencies` POST `/api/infosystem-environments/detect_dependencies/` — Suggest dependencies between proposed components, each a name and the resources it would hold, before the infosystem exists (request body)
- `infosystem_environments_discover` POST `/api/infosystem-environments/discover/` — Suggest components for a new infosystem from the resources of an
organization (or one of its projects) that no infosystem holds yet (request body)
- `infosystem_environments_retrieve` GET `/api/infosystem-environments/{uuid}/` (path: uuid)
- `infosystem_environments_update` PUT `/api/infosystem-environments/{uuid}/` (path: uuid | request body)
- `infosystem_environments_partial_update` PATCH `/api/infosystem-environments/{uuid}/` (path: uuid | request body)
- `infosystem_environments_destroy` DELETE `/api/infosystem-environments/{uuid}/` (path: uuid)
- `infosystem_environments_add_user` POST `/api/infosystem-environments/{uuid}/add_user/` — Grant a role to a user (path: uuid | request body)
- `infosystem_environments_analysis_retrieve` GET `/api/infosystem-environments/{uuid}/analysis/` — Bindings, count drift and sites of each component, and the
availability of the service calculated from the promises of the
offerings along its service path, with the single points of failure
on that path (path: uuid)
- `infosystem_environments_clone` POST `/api/infosystem-environments/{uuid}/clone/` — A new environment of the same infosystem with this one's
components and dependencies as planned ones, scaled to the kind of
environment: what running a copy of it would cost (path: uuid | request body)
- `infosystem_environments_copy_targets_list` GET `/api/infosystem-environments/{uuid}/copy_targets/` — Where a copy of a resource bound to the infosystem could go: offerings of its provider and category that the organization may order from, other sites first, each with the plan a copy would take (path: uuid | 1 query param)
- `infosystem_environments_delete_user` POST `/api/infosystem-environments/{uuid}/delete_user/` — Revoke a role from a user (path: uuid | request body)
- `infosystem_environments_detect_dependencies` POST `/api/infosystem-environments/{uuid}/detect_dependencies/` — Suggest dependencies between the infosystem's components from the security-group rules of the OpenStack instances bound to them, and store them unconfirmed (path: uuid)
- `infosystem_environments_discover_components` POST `/api/infosystem-environments/{uuid}/discover_components/` — Suggest more components for this infosystem from the resources of
its organization (or its project) that no infosystem holds yet (path: uuid)
- `infosystem_environments_dr_manifest_retrieve` GET `/api/infosystem-environments/{uuid}/dr_manifest/` — The DRIM manifest a backup would freeze now, and why one cannot be
written if it cannot (path: uuid)
- `infosystem_environments_dr_operation` POST `/api/infosystem-environments/{uuid}/dr_operation/` — Start a DR operation; the policy's DR service picks it up (path: uuid | request body)
- `infosystem_environments_dr_plan_retrieve` GET `/api/infosystem-environments/{uuid}/dr_plan/` — The steps a recover, validate or failback operation runs in
order, with the policy's gates of that operation between them,
where another gate may go, the estimates against the RTO, and what
stands in the way of the operation or its gates (path: uuid | 2 query params)
- `infosystem_environments_dr_policy_retrieve` GET `/api/infosystem-environments/{uuid}/dr_policy/` — How the infosystem is protected; defaults until a policy is saved (path: uuid)
- `infosystem_environments_dr_policy_update` PUT `/api/infosystem-environments/{uuid}/dr_policy/` (path: uuid | request body)
- `infosystem_environments_dr_preflight_retrieve` GET `/api/infosystem-environments/{uuid}/dr_preflight/` — What the target can honour of the manifest (DRIM §10 (path: uuid | 1 query param)
- `infosystem_environments_dr_recovery_plan_retrieve` GET `/api/infosystem-environments/{uuid}/dr_recovery_plan/` — The stages a recovery would pass, with the gates between them, an
estimate of each and its basis, the total against the RTO, and what
the recovery would miss (path: uuid | 1 query param)
- `infosystem_environments_dr_validation_report_retrieve` GET `/api/infosystem-environments/{uuid}/dr_validation_report/` — The validation history of a period, as a page to archive or print (path: uuid | 2 query params)
- `infosystem_environments_estimate` POST `/api/infosystem-environments/{uuid}/estimate/` — Price changes to the infosystem as the next invoice will bill them (path: uuid | request body)
- `infosystem_environments_list_users_list` GET `/api/infosystem-environments/{uuid}/list_users/` — List users and their roles in a scope (path: uuid | 11 query params)
- `infosystem_environments_list_users_count` HEAD `/api/infosystem-environments/{uuid}/list_users/` — List users and their roles in a scope (path: uuid | 11 query params)
- `infosystem_environments_preview_selector` POST `/api/infosystem-environments/{uuid}/preview_selector/` — What a selector would bind now, without saving it (path: uuid | request body)
- `infosystem_environments_reevaluate` POST `/api/infosystem-environments/{uuid}/reevaluate/` — Bind the resources the components select now, and end bindings
that no longer fit (path: uuid)
- `infosystem_environments_suggestions_list` GET `/api/infosystem-environments/{uuid}/suggestions/` — What could change in the infosystem: copies of components that rest on one resource or have fewer than expected, planned components to order, cheaper plans in the same offering, scheduled price changes and resources on plans with no price (path: uuid | 1 query param)
- `infosystem_environments_update_user` POST `/api/infosystem-environments/{uuid}/update_user/` — Update a user's role expiration (path: uuid | request body)

## infosystem-offering-promises
Module: `waldur_api_client.api.infosystem_offering_promises`

- `infosystem_offering_promises_list` GET `/api/infosystem-offering-promises/` (1 query param)
- `infosystem_offering_promises_count` HEAD `/api/infosystem-offering-promises/` — Get number of items in the collection matching the request parameters (1 query param)
- `infosystem_offering_promises_create` POST `/api/infosystem-offering-promises/` (request body)
- `infosystem_offering_promises_retrieve` GET `/api/infosystem-offering-promises/{uuid}/` (path: uuid)
- `infosystem_offering_promises_update` PUT `/api/infosystem-offering-promises/{uuid}/` (path: uuid | request body)
- `infosystem_offering_promises_partial_update` PATCH `/api/infosystem-offering-promises/{uuid}/` (path: uuid | request body)
- `infosystem_offering_promises_destroy` DELETE `/api/infosystem-offering-promises/{uuid}/` (path: uuid)

## infosystem-templates
Module: `waldur_api_client.api.infosystem_templates`

- `infosystem_templates_list` GET `/api/infosystem-templates/` (no params)
- `infosystem_templates_count` HEAD `/api/infosystem-templates/` — Get number of items in the collection matching the request parameters (no params)
- `infosystem_templates_create` POST `/api/infosystem-templates/` (request body)
- `infosystem_templates_capacity_quote` POST `/api/infosystem-templates/capacity_quote/` — Price raw capacity for an organization: each sizing (an
environment in a year of a forecast) on the offerings of a category,
with the cheapest plan that covers it (request body)
- `infosystem_templates_draft_apply` POST `/api/infosystem-templates/draft_apply/` — Start an environment from functions put together in the
calculator, as apply starts one from a template: planned components
on the offerings chosen (or the cheapest), in a new infosystem or the
one named (request body)
- `infosystem_templates_draft_cost_plan_pdf` POST `/api/infosystem-templates/draft_cost_plan_pdf/` — The cost plan as PDF of functions put together in the calculator, as cost_plan_pdf makes it of a template (request body)
- `infosystem_templates_draft_quote` POST `/api/infosystem-templates/draft_quote/` — Price functions put together in the calculator, as quote prices a
template's: each with the offerings that can provide it, the one
chosen (or the cheapest), and the total (request body)
- `infosystem_templates_platforms_list` GET `/api/infosystem-templates/platforms/` — The runtime platforms a template's compute functions can be
priced on: Kubernetes, virtual machines, each with the category of
this portal it is priced in (no params)
- `infosystem_templates_platforms_count` HEAD `/api/infosystem-templates/platforms/` — Get number of items in the collection matching the request parameters (no params)
- `infosystem_templates_service_offerings_list` GET `/api/infosystem-templates/service_offerings/` — The offerings of service categories, support, consulting, key
management and data exchange, with the plans the organization may
order and how each of their components is billed (2 query params)
- `infosystem_templates_service_offerings_count` HEAD `/api/infosystem-templates/service_offerings/` — Get number of items in the collection matching the request parameters (2 query params)
- `infosystem_templates_service_quote` POST `/api/infosystem-templates/service_quote/` — Price services ordered with an infosystem: each a month and once,
at the quantities given, and their totals (request body)
- `infosystem_templates_retrieve` GET `/api/infosystem-templates/{uuid}/` (path: uuid)
- `infosystem_templates_update` PUT `/api/infosystem-templates/{uuid}/` (path: uuid | request body)
- `infosystem_templates_partial_update` PATCH `/api/infosystem-templates/{uuid}/` (path: uuid | request body)
- `infosystem_templates_destroy` DELETE `/api/infosystem-templates/{uuid}/` (path: uuid)
- `infosystem_templates_apply` POST `/api/infosystem-templates/{uuid}/apply/` — Start an environment from the template: planned components on the
offerings chosen (or the cheapest), with the template's
dependencies, in a new infosystem or the one named (path: uuid | request body)
- `infosystem_templates_cost_plan_pdf` POST `/api/infosystem-templates/{uuid}/cost_plan_pdf/` — The template's cost plan as PDF: each function on the offering chosen for it, priced a month in test, staging and production (path: uuid | request body)
- `infosystem_templates_extend` POST `/api/infosystem-templates/{uuid}/extend/` — Add the template's functions to an environment that exists, as
planned components sized for its kind, on the offerings chosen (or
the cheapest), with the template's connections between them (path: uuid | request body)
- `infosystem_templates_quote` POST `/api/infosystem-templates/{uuid}/quote/` — Price the template for an organization: every function with the
offerings that can provide it at the template's sizing, the one
chosen (or the cheapest), and the total (path: uuid | request body)

## infosystems
Module: `waldur_api_client.api.infosystems`

- `infosystems_list` GET `/api/infosystems/` (2 query params)
- `infosystems_count` HEAD `/api/infosystems/` — Get number of items in the collection matching the request parameters (2 query params)
- `infosystems_create` POST `/api/infosystems/` (request body)
- `infosystems_retrieve` GET `/api/infosystems/{uuid}/` (path: uuid)
- `infosystems_update` PUT `/api/infosystems/{uuid}/` (path: uuid | request body)
- `infosystems_partial_update` PATCH `/api/infosystems/{uuid}/` (path: uuid | request body)
- `infosystems_destroy` DELETE `/api/infosystems/{uuid}/` (path: uuid)
- `infosystems_capacity_retrieve` GET `/api/infosystems/{uuid}/capacity/` — What the infosystem runs on today, to start a capacity forecast
from: each environment the caller may see, with the limits of the
live resources bound to its components in a category, summed by the
category's component types (path: uuid | 1 query param)

## invoice
Module: `waldur_api_client.api.invoice`

- `invoice_send_financial_report_by_mail` POST `/api/invoice/send-financial-report-by-mail/` (request body)

## invoice-items
Module: `waldur_api_client.api.invoice_items`

- `invoice_items_list` GET `/api/invoice-items/` (9 query params)
- `invoice_items_count` HEAD `/api/invoice-items/` — Get number of items in the collection matching the request parameters (9 query params)
- `invoice_items_costs_list` GET `/api/invoice-items/costs/` — Get costs breakdown for a project by year and month (1 query param)
- `invoice_items_costs_count` HEAD `/api/invoice-items/costs/` — Get number of items in the collection matching the request parameters (1 query param)
- `invoice_items_customer_costs_for_period_retrieve` GET `/api/invoice-items/customer_costs_for_period/` (2 query params)
- `invoice_items_customer_costs_for_period_count` HEAD `/api/invoice-items/customer_costs_for_period/` — Get number of items in the collection matching the request parameters (2 query params)
- `invoice_items_project_costs_for_period_retrieve` GET `/api/invoice-items/project_costs_for_period/` — Get resource cost breakdown for a project over a specified period (3 query params)
- `invoice_items_project_costs_for_period_count` HEAD `/api/invoice-items/project_costs_for_period/` — Get number of items in the collection matching the request parameters (3 query params)
- `invoice_items_total_price_retrieve` GET `/api/invoice-items/total_price/` — Calculate total price for filtered invoice items (9 query params)
- `invoice_items_total_price_count` HEAD `/api/invoice-items/total_price/` — Get number of items in the collection matching the request parameters (9 query params)
- `invoice_items_retrieve` GET `/api/invoice-items/{uuid}/` (path: uuid)
- `invoice_items_update` PUT `/api/invoice-items/{uuid}/` (path: uuid | request body)
- `invoice_items_partial_update` PATCH `/api/invoice-items/{uuid}/` (path: uuid | request body)
- `invoice_items_destroy` DELETE `/api/invoice-items/{uuid}/` (path: uuid)
- `invoice_items_create_compensation` POST `/api/invoice-items/{uuid}/create_compensation/` — Create compensation invoice item for selected invoice item (path: uuid | request body)
- `invoice_items_migrate_to` POST `/api/invoice-items/{uuid}/migrate_to/` — Move invoice item from one invoice to another one (path: uuid | request body)

## invoices
Module: `waldur_api_client.api.invoices`

- `invoices_list` GET `/api/invoices/` (11 query params)
- `invoices_count` HEAD `/api/invoices/` — Get number of items in the collection matching the request parameters (10 query params)
- `invoices_growth_retrieve` GET `/api/invoices/growth/` — Analyze invoice trends over time by comparing monthly totals for major customers versus others over the past year (3 query params)
- `invoices_growth_count` HEAD `/api/invoices/growth/` — Get number of items in the collection matching the request parameters (3 query params)
- `invoices_import_usage` POST `/api/invoices/import_usage/` — Import usage data (request body)
- `invoices_retrieve` GET `/api/invoices/{uuid}/` (path: uuid | 1 query param)
- `invoices_history_list` GET `/api/invoices/{uuid}/history/` — Get version history (path: uuid | 12 query params)
- `invoices_history_at_retrieve` GET `/api/invoices/{uuid}/history/at/` — Get object state at a specific timestamp (path: uuid | 1 query param)
- `invoices_items_retrieve` GET `/api/invoices/{uuid}/items/` — Get invoice items (path: uuid | 6 query params)
- `invoices_paid` POST `/api/invoices/{uuid}/paid/` — Mark invoice as paid and optionally create payment record with proof of payment (path: uuid | request body)
- `invoices_send_notification` POST `/api/invoices/{uuid}/send_notification/` — Send invoice notification (path: uuid)
- `invoices_set_backend_id` POST `/api/invoices/{uuid}/set_backend_id/` — Set backend ID for invoice (path: uuid | request body)
- `invoices_set_payment_url` POST `/api/invoices/{uuid}/set_payment_url/` — Set payment URL for invoice (path: uuid | request body)
- `invoices_set_reference_number` POST `/api/invoices/{uuid}/set_reference_number/` — Set reference number for invoice (path: uuid | request body)
- `invoices_stats_list` GET `/api/invoices/{uuid}/stats/` — Spendings grouped by offerings and filtered by provider (path: uuid | 11 query params)

## keycloak-groups
Module: `waldur_api_client.api.keycloak_groups`

- `keycloak_groups_list` GET `/api/keycloak-groups/` (3 query params)
- `keycloak_groups_count` HEAD `/api/keycloak-groups/` — Get number of items in the collection matching the request parameters (3 query params)
- `keycloak_groups_retrieve` GET `/api/keycloak-groups/{uuid}/` (path: uuid)

## keycloak-user-group-memberships
Module: `waldur_api_client.api.keycloak_user_group_memberships`

- `keycloak_user_group_memberships_list` GET `/api/keycloak-user-group-memberships/` (9 query params)
- `keycloak_user_group_memberships_count` HEAD `/api/keycloak-user-group-memberships/` — Get number of items in the collection matching the request parameters (9 query params)
- `keycloak_user_group_memberships_create` POST `/api/keycloak-user-group-memberships/` (request body)
- `keycloak_user_group_memberships_retrieve` GET `/api/keycloak-user-group-memberships/{uuid}/` (path: uuid)
- `keycloak_user_group_memberships_destroy` DELETE `/api/keycloak-user-group-memberships/{uuid}/` (path: uuid)

## keys
Module: `waldur_api_client.api.keys`

- `keys_list` GET `/api/keys/` (13 query params)
- `keys_count` HEAD `/api/keys/` — Get number of items in the collection matching the request parameters (12 query params)
- `keys_create` POST `/api/keys/` (request body)
- `keys_retrieve` GET `/api/keys/{uuid}/` (path: uuid | 1 query param)
- `keys_destroy` DELETE `/api/keys/{uuid}/` (path: uuid)
- `keys_history_list` GET `/api/keys/{uuid}/history/` — Get version history (path: uuid | 13 query params)
- `keys_history_at_retrieve` GET `/api/keys/{uuid}/history/at/` — Get object state at a specific timestamp (path: uuid | 1 query param)

## lexis-links
Module: `waldur_api_client.api.lexis_links`

- `lexis_links_list` GET `/api/lexis-links/` (5 query params)
- `lexis_links_count` HEAD `/api/lexis-links/` — Get number of items in the collection matching the request parameters (5 query params)
- `lexis_links_create` POST `/api/lexis-links/` (request body)
- `lexis_links_retrieve` GET `/api/lexis-links/{uuid}/` (path: uuid)
- `lexis_links_destroy` DELETE `/api/lexis-links/{uuid}/` (path: uuid)

## maintenance-announcement-offerings
Module: `waldur_api_client.api.maintenance_announcement_offerings`

- `maintenance_announcement_offerings_list` GET `/api/maintenance-announcement-offerings/` — List affected offerings for maintenance (no params)
- `maintenance_announcement_offerings_count` HEAD `/api/maintenance-announcement-offerings/` — List affected offerings for maintenance (no params)
- `maintenance_announcement_offerings_create` POST `/api/maintenance-announcement-offerings/` — Link an offering to a maintenance announcement (request body)
- `maintenance_announcement_offerings_retrieve` GET `/api/maintenance-announcement-offerings/{uuid}/` — Retrieve an affected offering link (path: uuid)
- `maintenance_announcement_offerings_update` PUT `/api/maintenance-announcement-offerings/{uuid}/` — Update an affected offering link (path: uuid | request body)
- `maintenance_announcement_offerings_partial_update` PATCH `/api/maintenance-announcement-offerings/{uuid}/` — Partially update an affected offering link (path: uuid | request body)
- `maintenance_announcement_offerings_destroy` DELETE `/api/maintenance-announcement-offerings/{uuid}/` — Unlink an offering from a maintenance announcement (path: uuid)

## maintenance-announcement-template-offerings
Module: `waldur_api_client.api.maintenance_announcement_template_offerings`

- `maintenance_announcement_template_offerings_list` GET `/api/maintenance-announcement-template-offerings/` — List affected offering templates (5 query params)
- `maintenance_announcement_template_offerings_count` HEAD `/api/maintenance-announcement-template-offerings/` — List affected offering templates (5 query params)
- `maintenance_announcement_template_offerings_create` POST `/api/maintenance-announcement-template-offerings/` — Link an offering to a maintenance template (request body)
- `maintenance_announcement_template_offerings_retrieve` GET `/api/maintenance-announcement-template-offerings/{uuid}/` — Retrieve an affected offering template link (path: uuid)
- `maintenance_announcement_template_offerings_update` PUT `/api/maintenance-announcement-template-offerings/{uuid}/` — Update an affected offering template link (path: uuid | request body)
- `maintenance_announcement_template_offerings_partial_update` PATCH `/api/maintenance-announcement-template-offerings/{uuid}/` — Partially update an affected offering template link (path: uuid | request body)
- `maintenance_announcement_template_offerings_destroy` DELETE `/api/maintenance-announcement-template-offerings/{uuid}/` — Unlink an offering from a maintenance template (path: uuid)

## maintenance-announcements
Module: `waldur_api_client.api.maintenance_announcements`

- `maintenance_announcements_list` GET `/api/maintenance-announcements/` — List maintenance announcements (10 query params)
- `maintenance_announcements_count` HEAD `/api/maintenance-announcements/` — List maintenance announcements (10 query params)
- `maintenance_announcements_create` POST `/api/maintenance-announcements/` — Create a maintenance announcement (request body)
- `maintenance_announcements_maintenance_stats_retrieve` GET `/api/maintenance-announcements/maintenance_stats/` — Get maintenance announcement statistics (3 query params)
- `maintenance_announcements_maintenance_stats_count` HEAD `/api/maintenance-announcements/maintenance_stats/` — Get maintenance announcement statistics (3 query params)
- `maintenance_announcements_retrieve` GET `/api/maintenance-announcements/{uuid}/` — Retrieve a maintenance announcement (path: uuid)
- `maintenance_announcements_update` PUT `/api/maintenance-announcements/{uuid}/` — Update a maintenance announcement (path: uuid | request body)
- `maintenance_announcements_partial_update` PATCH `/api/maintenance-announcements/{uuid}/` — Partially update a maintenance announcement (path: uuid | request body)
- `maintenance_announcements_destroy` DELETE `/api/maintenance-announcements/{uuid}/` — Delete a maintenance announcement (path: uuid)
- `maintenance_announcements_cancel_maintenance` POST `/api/maintenance-announcements/{uuid}/cancel_maintenance/` — Cancel the maintenance announcement (path: uuid)
- `maintenance_announcements_complete_maintenance` POST `/api/maintenance-announcements/{uuid}/complete_maintenance/` — Complete the maintenance announcement (path: uuid)
- `maintenance_announcements_schedule` POST `/api/maintenance-announcements/{uuid}/schedule/` — Schedule/publish the maintenance announcement (path: uuid)
- `maintenance_announcements_start_maintenance` POST `/api/maintenance-announcements/{uuid}/start_maintenance/` — Start the maintenance announcement (path: uuid)
- `maintenance_announcements_unschedule` POST `/api/maintenance-announcements/{uuid}/unschedule/` — Unschedule/unpublish the maintenance announcement (path: uuid)

## maintenance-announcements-template
Module: `waldur_api_client.api.maintenance_announcements_template`

- `maintenance_announcements_template_list` GET `/api/maintenance-announcements-template/` — List maintenance announcement templates (3 query params)
- `maintenance_announcements_template_count` HEAD `/api/maintenance-announcements-template/` — List maintenance announcement templates (3 query params)
- `maintenance_announcements_template_create` POST `/api/maintenance-announcements-template/` — Create a maintenance announcement template (request body)
- `maintenance_announcements_template_retrieve` GET `/api/maintenance-announcements-template/{uuid}/` — Retrieve a maintenance announcement template (path: uuid)
- `maintenance_announcements_template_update` PUT `/api/maintenance-announcements-template/{uuid}/` — Update a maintenance announcement template (path: uuid | request body)
- `maintenance_announcements_template_partial_update` PATCH `/api/maintenance-announcements-template/{uuid}/` — Partially update a maintenance announcement template (path: uuid | request body)
- `maintenance_announcements_template_destroy` DELETE `/api/maintenance-announcements-template/{uuid}/` — Delete a maintenance announcement template (path: uuid)

## managed-rancher-cluster-resources
Module: `waldur_api_client.api.managed_rancher_cluster_resources`

- `managed_rancher_cluster_resources_list` GET `/api/managed-rancher-cluster-resources/` (1 query param)
- `managed_rancher_cluster_resources_count` HEAD `/api/managed-rancher-cluster-resources/` — Get number of items in the collection matching the request parameters (no params)
- `managed_rancher_cluster_resources_retrieve` GET `/api/managed-rancher-cluster-resources/{uuid}/` (path: uuid | 1 query param)
- `managed_rancher_cluster_resources_add_node` POST `/api/managed-rancher-cluster-resources/{uuid}/add_node/` (path: uuid | request body)

## marketplace-article-code-update
Module: `waldur_api_client.api.marketplace_article_code_update`

- `marketplace_article_code_update_apply` POST `/api/marketplace-article-code-update/apply/` — Apply article code replacements (request body)
- `marketplace_article_code_update_preview` POST `/api/marketplace-article-code-update/preview/` — Preview article code replacements (request body)

## marketplace-attribute-options
Module: `waldur_api_client.api.marketplace_attribute_options`

- `marketplace_attribute_options_list` GET `/api/marketplace-attribute-options/` — List attribute options (1 query param)
- `marketplace_attribute_options_count` HEAD `/api/marketplace-attribute-options/` — List attribute options (1 query param)
- `marketplace_attribute_options_create` POST `/api/marketplace-attribute-options/` — Create an attribute option (request body)
- `marketplace_attribute_options_retrieve` GET `/api/marketplace-attribute-options/{uuid}/` — Retrieve an attribute option (path: uuid)
- `marketplace_attribute_options_update` PUT `/api/marketplace-attribute-options/{uuid}/` — Update an attribute option (path: uuid | request body)
- `marketplace_attribute_options_partial_update` PATCH `/api/marketplace-attribute-options/{uuid}/` — Partially update an attribute option (path: uuid | request body)
- `marketplace_attribute_options_destroy` DELETE `/api/marketplace-attribute-options/{uuid}/` — Delete an attribute option (path: uuid)

## marketplace-attributes
Module: `waldur_api_client.api.marketplace_attributes`

- `marketplace_attributes_list` GET `/api/marketplace-attributes/` — List attributes (1 query param)
- `marketplace_attributes_count` HEAD `/api/marketplace-attributes/` — List attributes (1 query param)
- `marketplace_attributes_create` POST `/api/marketplace-attributes/` — Create an attribute (request body)
- `marketplace_attributes_retrieve` GET `/api/marketplace-attributes/{uuid}/` — Retrieve an attribute (path: uuid)
- `marketplace_attributes_update` PUT `/api/marketplace-attributes/{uuid}/` — Update an attribute (path: uuid | request body)
- `marketplace_attributes_partial_update` PATCH `/api/marketplace-attributes/{uuid}/` — Partially update an attribute (path: uuid | request body)
- `marketplace_attributes_destroy` DELETE `/api/marketplace-attributes/{uuid}/` — Delete an attribute (path: uuid)

## marketplace-bookings
Module: `waldur_api_client.api.marketplace_bookings`

- `marketplace_bookings_list` GET `/api/marketplace-bookings/{uuid}/` (path: uuid)

## marketplace-categories
Module: `waldur_api_client.api.marketplace_categories`

- `marketplace_categories_list` GET `/api/marketplace-categories/` — List categories (12 query params)
- `marketplace_categories_count` HEAD `/api/marketplace-categories/` — List categories (11 query params)
- `marketplace_categories_create` POST `/api/marketplace-categories/` — Create a category (request body)
- `marketplace_categories_retrieve` GET `/api/marketplace-categories/{uuid}/` — Retrieve a category (path: uuid | 1 query param)
- `marketplace_categories_update` PUT `/api/marketplace-categories/{uuid}/` — Update a category (path: uuid | request body)
- `marketplace_categories_partial_update` PATCH `/api/marketplace-categories/{uuid}/` — Partially update a category (path: uuid | request body)
- `marketplace_categories_destroy` DELETE `/api/marketplace-categories/{uuid}/` — Delete a category (path: uuid)

## marketplace-category-columns
Module: `waldur_api_client.api.marketplace_category_columns`

- `marketplace_category_columns_list` GET `/api/marketplace-category-columns/` — List category columns (2 query params)
- `marketplace_category_columns_count` HEAD `/api/marketplace-category-columns/` — List category columns (2 query params)
- `marketplace_category_columns_create` POST `/api/marketplace-category-columns/` — Create a category column (request body)
- `marketplace_category_columns_retrieve` GET `/api/marketplace-category-columns/{uuid}/` — Retrieve a category column (path: uuid)
- `marketplace_category_columns_update` PUT `/api/marketplace-category-columns/{uuid}/` — Update a category column (path: uuid | request body)
- `marketplace_category_columns_partial_update` PATCH `/api/marketplace-category-columns/{uuid}/` — Partially update a category column (path: uuid | request body)
- `marketplace_category_columns_destroy` DELETE `/api/marketplace-category-columns/{uuid}/` — Delete a category column (path: uuid)

## marketplace-category-component-usages
Module: `waldur_api_client.api.marketplace_category_component_usages`

- `marketplace_category_component_usages_list` GET `/api/marketplace-category-component-usages/` — List aggregated category component usages (4 query params)
- `marketplace_category_component_usages_count` HEAD `/api/marketplace-category-component-usages/` — List aggregated category component usages (3 query params)
- `marketplace_category_component_usages_retrieve` GET `/api/marketplace-category-component-usages/{id}/` — Retrieve an aggregated category component usage record (path: id | 1 query param)

## marketplace-category-components
Module: `waldur_api_client.api.marketplace_category_components`

- `marketplace_category_components_list` GET `/api/marketplace-category-components/` — List category components (no params)
- `marketplace_category_components_count` HEAD `/api/marketplace-category-components/` — List category components (no params)
- `marketplace_category_components_create` POST `/api/marketplace-category-components/` — Create a category component (request body)
- `marketplace_category_components_retrieve` GET `/api/marketplace-category-components/{id}/` — Retrieve a category component (path: id)
- `marketplace_category_components_update` PUT `/api/marketplace-category-components/{id}/` — Update a category component (path: id | request body)
- `marketplace_category_components_partial_update` PATCH `/api/marketplace-category-components/{id}/` — Partially update a category component (path: id | request body)
- `marketplace_category_components_destroy` DELETE `/api/marketplace-category-components/{id}/` — Delete a category component (path: id)

## marketplace-category-groups
Module: `waldur_api_client.api.marketplace_category_groups`

- `marketplace_category_groups_list` GET `/api/marketplace-category-groups/` — List category groups (2 query params)
- `marketplace_category_groups_count` HEAD `/api/marketplace-category-groups/` — List category groups (1 query param)
- `marketplace_category_groups_create` POST `/api/marketplace-category-groups/` — Create a category group (request body)
- `marketplace_category_groups_retrieve` GET `/api/marketplace-category-groups/{uuid}/` — Retrieve a category group (path: uuid | 1 query param)
- `marketplace_category_groups_update` PUT `/api/marketplace-category-groups/{uuid}/` — Update a category group (path: uuid | request body)
- `marketplace_category_groups_partial_update` PATCH `/api/marketplace-category-groups/{uuid}/` — Partially update a category group (path: uuid | request body)
- `marketplace_category_groups_destroy` DELETE `/api/marketplace-category-groups/{uuid}/` — Delete a category group (path: uuid)

## marketplace-category-help-articles
Module: `waldur_api_client.api.marketplace_category_help_articles`

- `marketplace_category_help_articles_list` GET `/api/marketplace-category-help-articles/` — List category help articles (no params)
- `marketplace_category_help_articles_count` HEAD `/api/marketplace-category-help-articles/` — List category help articles (no params)
- `marketplace_category_help_articles_create` POST `/api/marketplace-category-help-articles/` — Create a category help article (request body)
- `marketplace_category_help_articles_retrieve` GET `/api/marketplace-category-help-articles/{id}/` — Retrieve a category help article (path: id)
- `marketplace_category_help_articles_update` PUT `/api/marketplace-category-help-articles/{id}/` — Update a category help article (path: id | request body)
- `marketplace_category_help_articles_partial_update` PATCH `/api/marketplace-category-help-articles/{id}/` — Partially update a category help article (path: id | request body)
- `marketplace_category_help_articles_destroy` DELETE `/api/marketplace-category-help-articles/{id}/` — Delete a category help article (path: id)

## marketplace-chat
Module: `waldur_api_client.api.marketplace_chat`

- `marketplace_chat_click` POST `/api/marketplace-chat/click/` (request body)
- `marketplace_chat_feedback` POST `/api/marketplace-chat/feedback/` (request body)
- `marketplace_chat_stream` POST `/api/marketplace-chat/stream/` — Anonymous chat streaming endpoint (request body)

## marketplace-component-usage-monthly
Module: `waldur_api_client.api.marketplace_component_usage_monthly`

- `marketplace_component_usage_monthly_list` GET `/api/marketplace-component-usage-monthly/` — List monthly component usage summaries globally (11 query params)
- `marketplace_component_usage_monthly_count` HEAD `/api/marketplace-component-usage-monthly/` — List monthly component usage summaries globally (10 query params)

## marketplace-component-usages
Module: `waldur_api_client.api.marketplace_component_usages`

- `marketplace_component_usages_list` GET `/api/marketplace-component-usages/` — List component usage records (14 query params)
- `marketplace_component_usages_count` HEAD `/api/marketplace-component-usages/` — List component usage records (13 query params)
- `marketplace_component_usages_set_usage` POST `/api/marketplace-component-usages/set_usage/` — Set component usage for a resource (request body)
- `marketplace_component_usages_retrieve` GET `/api/marketplace-component-usages/{uuid}/` — Retrieve a component usage record (path: uuid | 1 query param)
- `marketplace_component_usages_set_user_usage` POST `/api/marketplace-component-usages/{uuid}/set_user_usage/` — Set user-specific component usage (path: uuid | request body)
- `marketplace_component_usages_set_user_usages` POST `/api/marketplace-component-usages/{uuid}/set_user_usages/` — Bulk set user-specific component usages (path: uuid | request body)

## marketplace-component-user-usages
Module: `waldur_api_client.api.marketplace_component_user_usages`

- `marketplace_component_user_usages_list` GET `/api/marketplace-component-user-usages/` — List user-specific component usages (14 query params)
- `marketplace_component_user_usages_count` HEAD `/api/marketplace-component-user-usages/` — List user-specific component usages (13 query params)
- `marketplace_component_user_usages_retrieve` GET `/api/marketplace-component-user-usages/{uuid}/` — Retrieve a user-specific component usage record (path: uuid | 1 query param)

## marketplace-course-accounts
Module: `waldur_api_client.api.marketplace_course_accounts`

- `marketplace_course_accounts_list` GET `/api/marketplace-course-accounts/` — List course accounts (9 query params)
- `marketplace_course_accounts_count` HEAD `/api/marketplace-course-accounts/` — List course accounts (9 query params)
- `marketplace_course_accounts_create` POST `/api/marketplace-course-accounts/` — Create a course account (request body)
- `marketplace_course_accounts_create_bulk` POST `/api/marketplace-course-accounts/create_bulk/` — Bulk create course accounts (9 query params | request body)
- `marketplace_course_accounts_retrieve` GET `/api/marketplace-course-accounts/{uuid}/` — Retrieve a course account (path: uuid)
- `marketplace_course_accounts_destroy` DELETE `/api/marketplace-course-accounts/{uuid}/` — Delete (close) a course account (path: uuid)
- `marketplace_course_accounts_retry` POST `/api/marketplace-course-accounts/{uuid}/retry/` — Retry a failed course account (path: uuid)

## marketplace-customer-component-usage-policies
Module: `waldur_api_client.api.marketplace_customer_component_usage_policies`

- `marketplace_customer_component_usage_policies_list` GET `/api/marketplace-customer-component-usage-policies/` (4 query params)
- `marketplace_customer_component_usage_policies_count` HEAD `/api/marketplace-customer-component-usage-policies/` — Get number of items in the collection matching the request parameters (4 query params)
- `marketplace_customer_component_usage_policies_create` POST `/api/marketplace-customer-component-usage-policies/` (request body)
- `marketplace_customer_component_usage_policies_actions_retrieve` GET `/api/marketplace-customer-component-usage-policies/actions/` (no params)
- `marketplace_customer_component_usage_policies_actions_count` HEAD `/api/marketplace-customer-component-usage-policies/actions/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_customer_component_usage_policies_retrieve` GET `/api/marketplace-customer-component-usage-policies/{uuid}/` (path: uuid)
- `marketplace_customer_component_usage_policies_update` PUT `/api/marketplace-customer-component-usage-policies/{uuid}/` (path: uuid | request body)
- `marketplace_customer_component_usage_policies_partial_update` PATCH `/api/marketplace-customer-component-usage-policies/{uuid}/` (path: uuid | request body)
- `marketplace_customer_component_usage_policies_destroy` DELETE `/api/marketplace-customer-component-usage-policies/{uuid}/` (path: uuid)

## marketplace-customer-estimated-cost-policies
Module: `waldur_api_client.api.marketplace_customer_estimated_cost_policies`

- `marketplace_customer_estimated_cost_policies_list` GET `/api/marketplace-customer-estimated-cost-policies/` (5 query params)
- `marketplace_customer_estimated_cost_policies_count` HEAD `/api/marketplace-customer-estimated-cost-policies/` — Get number of items in the collection matching the request parameters (4 query params)
- `marketplace_customer_estimated_cost_policies_create` POST `/api/marketplace-customer-estimated-cost-policies/` (request body)
- `marketplace_customer_estimated_cost_policies_actions_retrieve` GET `/api/marketplace-customer-estimated-cost-policies/actions/` (no params)
- `marketplace_customer_estimated_cost_policies_actions_count` HEAD `/api/marketplace-customer-estimated-cost-policies/actions/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_customer_estimated_cost_policies_retrieve` GET `/api/marketplace-customer-estimated-cost-policies/{uuid}/` (path: uuid | 1 query param)
- `marketplace_customer_estimated_cost_policies_update` PUT `/api/marketplace-customer-estimated-cost-policies/{uuid}/` (path: uuid | request body)
- `marketplace_customer_estimated_cost_policies_partial_update` PATCH `/api/marketplace-customer-estimated-cost-policies/{uuid}/` (path: uuid | request body)
- `marketplace_customer_estimated_cost_policies_destroy` DELETE `/api/marketplace-customer-estimated-cost-policies/{uuid}/` (path: uuid)
- `marketplace_customer_estimated_cost_policies_history_list` GET `/api/marketplace-customer-estimated-cost-policies/{uuid}/history/` — Get version history (path: uuid | 6 query params)
- `marketplace_customer_estimated_cost_policies_history_at_retrieve` GET `/api/marketplace-customer-estimated-cost-policies/{uuid}/history/at/` — Get object state at a specific timestamp (path: uuid | 1 query param)

## marketplace-customer-order-auto-approvals
Module: `waldur_api_client.api.marketplace_customer_order_auto_approvals`

- `marketplace_customer_order_auto_approvals_list` GET `/api/marketplace-customer-order-auto-approvals/` (2 query params)
- `marketplace_customer_order_auto_approvals_count` HEAD `/api/marketplace-customer-order-auto-approvals/` — Get number of items in the collection matching the request parameters (2 query params)
- `marketplace_customer_order_auto_approvals_create` POST `/api/marketplace-customer-order-auto-approvals/` (request body)
- `marketplace_customer_order_auto_approvals_retrieve` GET `/api/marketplace-customer-order-auto-approvals/{uuid}/` (path: uuid)
- `marketplace_customer_order_auto_approvals_update` PUT `/api/marketplace-customer-order-auto-approvals/{uuid}/` (path: uuid | request body)
- `marketplace_customer_order_auto_approvals_partial_update` PATCH `/api/marketplace-customer-order-auto-approvals/{uuid}/` (path: uuid | request body)
- `marketplace_customer_order_auto_approvals_destroy` DELETE `/api/marketplace-customer-order-auto-approvals/{uuid}/` (path: uuid)

## marketplace-customer-service-accounts
Module: `waldur_api_client.api.marketplace_customer_service_accounts`

- `marketplace_customer_service_accounts_list` GET `/api/marketplace-customer-service-accounts/` — List service accounts (5 query params)
- `marketplace_customer_service_accounts_count` HEAD `/api/marketplace-customer-service-accounts/` — List service accounts (5 query params)
- `marketplace_customer_service_accounts_create` POST `/api/marketplace-customer-service-accounts/` — Create a customer service account (request body)
- `marketplace_customer_service_accounts_retrieve` GET `/api/marketplace-customer-service-accounts/{uuid}/` — Retrieve a service account (path: uuid)
- `marketplace_customer_service_accounts_update` PUT `/api/marketplace-customer-service-accounts/{uuid}/` — Update a service account (path: uuid | request body)
- `marketplace_customer_service_accounts_partial_update` PATCH `/api/marketplace-customer-service-accounts/{uuid}/` — Partially update a service account (path: uuid | request body)
- `marketplace_customer_service_accounts_destroy` DELETE `/api/marketplace-customer-service-accounts/{uuid}/` — Close a customer service account (path: uuid)
- `marketplace_customer_service_accounts_rotate_api_key` POST `/api/marketplace-customer-service-accounts/{uuid}/rotate_api_key/` — Rotate API key for a customer service account (path: uuid)

## marketplace-customer-usage
Module: `waldur_api_client.api.marketplace_customer_usage`

- `marketplace_customer_usage_components_usage_by_project_retrieve` GET `/api/marketplace-customer-usage/{uuid}/components-usage-by-project/` — Get per-project usage breakdown for a single offering (path: uuid | 4 query params)
- `marketplace_customer_usage_components_usage_timeseries_retrieve` GET `/api/marketplace-customer-usage/{uuid}/components-usage-timeseries/` — Get monthly usage buckets for a single offering (path: uuid | 4 query params)
- `marketplace_customer_usage_components_usage_retrieve` GET `/api/marketplace-customer-usage/{uuid}/components-usage/` — Get resource usage statistics broken down per offering (path: uuid | 1 query param)

## marketplace-demo-presets
Module: `waldur_api_client.api.marketplace_demo_presets`

- `marketplace_demo_presets_info_retrieve` GET `/api/marketplace-demo-presets/info/{name}/` — Preview a demo preset (path: name)
- `marketplace_demo_presets_info_count` HEAD `/api/marketplace-demo-presets/info/{name}/` — Preview a demo preset (path: name)
- `marketplace_demo_presets_list_list` GET `/api/marketplace-demo-presets/list/` — List demo presets (no params)
- `marketplace_demo_presets_list_count` HEAD `/api/marketplace-demo-presets/list/` — List demo presets (no params)
- `marketplace_demo_presets_load` POST `/api/marketplace-demo-presets/load/{name}/` — Load demo preset (path: name | request body)

## marketplace-global-categories
Module: `waldur_api_client.api.marketplace_global_categories`

- `marketplace_global_categories_retrieve` GET `/api/marketplace-global-categories/` — Get resource counts by category (2 query params)

## marketplace-integration-statuses
Module: `waldur_api_client.api.marketplace_integration_statuses`

- `marketplace_integration_statuses_list` GET `/api/marketplace-integration-statuses/` — List integration statuses (8 query params)
- `marketplace_integration_statuses_count` HEAD `/api/marketplace-integration-statuses/` — List integration statuses (8 query params)
- `marketplace_integration_statuses_retrieve` GET `/api/marketplace-integration-statuses/{uuid}/` — Retrieve an integration status (path: uuid)

## marketplace-metric-breakdown
Module: `waldur_api_client.api.marketplace_metric_breakdown`

- `marketplace_metric_breakdown_list` GET `/api/marketplace-metric-breakdown/` — Break a metric figure down by attributes or by resource (6 query params)

## marketplace-metric-definitions
Module: `waldur_api_client.api.marketplace_metric_definitions`

- `marketplace_metric_definitions_list` GET `/api/marketplace-metric-definitions/` (6 query params)
- `marketplace_metric_definitions_count` HEAD `/api/marketplace-metric-definitions/` — Get number of items in the collection matching the request parameters (6 query params)
- `marketplace_metric_definitions_create` POST `/api/marketplace-metric-definitions/` (request body)
- `marketplace_metric_definitions_retrieve` GET `/api/marketplace-metric-definitions/{uuid}/` (path: uuid)
- `marketplace_metric_definitions_update` PUT `/api/marketplace-metric-definitions/{uuid}/` (path: uuid | request body)
- `marketplace_metric_definitions_partial_update` PATCH `/api/marketplace-metric-definitions/{uuid}/` (path: uuid | request body)
- `marketplace_metric_definitions_destroy` DELETE `/api/marketplace-metric-definitions/{uuid}/` (path: uuid)

## marketplace-metric-goals
Module: `waldur_api_client.api.marketplace_metric_goals`

- `marketplace_metric_goals_list` GET `/api/marketplace-metric-goals/` (4 query params)
- `marketplace_metric_goals_count` HEAD `/api/marketplace-metric-goals/` — Get number of items in the collection matching the request parameters (4 query params)
- `marketplace_metric_goals_create` POST `/api/marketplace-metric-goals/` (request body)
- `marketplace_metric_goals_retrieve` GET `/api/marketplace-metric-goals/{uuid}/` (path: uuid)
- `marketplace_metric_goals_update` PUT `/api/marketplace-metric-goals/{uuid}/` (path: uuid | request body)
- `marketplace_metric_goals_partial_update` PATCH `/api/marketplace-metric-goals/{uuid}/` (path: uuid | request body)
- `marketplace_metric_goals_destroy` DELETE `/api/marketplace-metric-goals/{uuid}/` (path: uuid)

## marketplace-metric-packs
Module: `waldur_api_client.api.marketplace_metric_packs`

- `marketplace_metric_packs_list` GET `/api/marketplace-metric-packs/` (2 query params)
- `marketplace_metric_packs_count` HEAD `/api/marketplace-metric-packs/` — Get number of items in the collection matching the request parameters (2 query params)
- `marketplace_metric_packs_create` POST `/api/marketplace-metric-packs/` (request body)
- `marketplace_metric_packs_retrieve` GET `/api/marketplace-metric-packs/{uuid}/` (path: uuid)
- `marketplace_metric_packs_update` PUT `/api/marketplace-metric-packs/{uuid}/` (path: uuid | request body)
- `marketplace_metric_packs_partial_update` PATCH `/api/marketplace-metric-packs/{uuid}/` (path: uuid | request body)
- `marketplace_metric_packs_destroy` DELETE `/api/marketplace-metric-packs/{uuid}/` (path: uuid)

## marketplace-metric-points
Module: `waldur_api_client.api.marketplace_metric_points`

- `marketplace_metric_points_create` POST `/api/marketplace-metric-points/` — Report metric points (request body)

## marketplace-metric-retention-policies
Module: `waldur_api_client.api.marketplace_metric_retention_policies`

- `marketplace_metric_retention_policies_list` GET `/api/marketplace-metric-retention-policies/` (no params)
- `marketplace_metric_retention_policies_count` HEAD `/api/marketplace-metric-retention-policies/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_metric_retention_policies_create` POST `/api/marketplace-metric-retention-policies/` (request body)
- `marketplace_metric_retention_policies_retrieve` GET `/api/marketplace-metric-retention-policies/{uuid}/` (path: uuid)
- `marketplace_metric_retention_policies_update` PUT `/api/marketplace-metric-retention-policies/{uuid}/` (path: uuid | request body)
- `marketplace_metric_retention_policies_partial_update` PATCH `/api/marketplace-metric-retention-policies/{uuid}/` (path: uuid | request body)
- `marketplace_metric_retention_policies_destroy` DELETE `/api/marketplace-metric-retention-policies/{uuid}/` (path: uuid)

## marketplace-metric-series
Module: `waldur_api_client.api.marketplace_metric_series`

- `marketplace_metric_series_retrieve` GET `/api/marketplace-metric-series/` — Get metric series (8 query params)

## marketplace-offering-access-subnets
Module: `waldur_api_client.api.marketplace_offering_access_subnets`

- `marketplace_offering_access_subnets_list` GET `/api/marketplace-offering-access-subnets/` — List resources (4 query params)
- `marketplace_offering_access_subnets_count` HEAD `/api/marketplace-offering-access-subnets/` — List resources (4 query params)
- `marketplace_offering_access_subnets_create` POST `/api/marketplace-offering-access-subnets/` (request body)
- `marketplace_offering_access_subnets_retrieve` GET `/api/marketplace-offering-access-subnets/{uuid}/` — Retrieve a resource (path: uuid)
- `marketplace_offering_access_subnets_update` PUT `/api/marketplace-offering-access-subnets/{uuid}/` — Update a resource (path: uuid | request body)
- `marketplace_offering_access_subnets_partial_update` PATCH `/api/marketplace-offering-access-subnets/{uuid}/` — Partially update a resource (path: uuid | request body)
- `marketplace_offering_access_subnets_destroy` DELETE `/api/marketplace-offering-access-subnets/{uuid}/` (path: uuid)

## marketplace-offering-estimated-cost-policies
Module: `waldur_api_client.api.marketplace_offering_estimated_cost_policies`

- `marketplace_offering_estimated_cost_policies_list` GET `/api/marketplace-offering-estimated-cost-policies/` (3 query params)
- `marketplace_offering_estimated_cost_policies_count` HEAD `/api/marketplace-offering-estimated-cost-policies/` — Get number of items in the collection matching the request parameters (2 query params)
- `marketplace_offering_estimated_cost_policies_create` POST `/api/marketplace-offering-estimated-cost-policies/` (request body)
- `marketplace_offering_estimated_cost_policies_actions_retrieve` GET `/api/marketplace-offering-estimated-cost-policies/actions/` — List available actions for OfferingEstimatedCostPolicy (no params)
- `marketplace_offering_estimated_cost_policies_actions_count` HEAD `/api/marketplace-offering-estimated-cost-policies/actions/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_offering_estimated_cost_policies_retrieve` GET `/api/marketplace-offering-estimated-cost-policies/{uuid}/` (path: uuid | 1 query param)
- `marketplace_offering_estimated_cost_policies_update` PUT `/api/marketplace-offering-estimated-cost-policies/{uuid}/` (path: uuid | request body)
- `marketplace_offering_estimated_cost_policies_partial_update` PATCH `/api/marketplace-offering-estimated-cost-policies/{uuid}/` (path: uuid | request body)
- `marketplace_offering_estimated_cost_policies_destroy` DELETE `/api/marketplace-offering-estimated-cost-policies/{uuid}/` (path: uuid)
- `marketplace_offering_estimated_cost_policies_history_list` GET `/api/marketplace-offering-estimated-cost-policies/{uuid}/history/` — Get version history (path: uuid | 4 query params)
- `marketplace_offering_estimated_cost_policies_history_at_retrieve` GET `/api/marketplace-offering-estimated-cost-policies/{uuid}/history/at/` — Get object state at a specific timestamp (path: uuid | 1 query param)

## marketplace-offering-files
Module: `waldur_api_client.api.marketplace_offering_files`

- `marketplace_offering_files_list` GET `/api/marketplace-offering-files/` (6 query params)
- `marketplace_offering_files_count` HEAD `/api/marketplace-offering-files/` — Get number of items in the collection matching the request parameters (5 query params)
- `marketplace_offering_files_create` POST `/api/marketplace-offering-files/` (request body)
- `marketplace_offering_files_retrieve` GET `/api/marketplace-offering-files/{uuid}/` (path: uuid | 1 query param)
- `marketplace_offering_files_destroy` DELETE `/api/marketplace-offering-files/{uuid}/` (path: uuid)

## marketplace-offering-groups
Module: `waldur_api_client.api.marketplace_offering_groups`

- `marketplace_offering_groups_list` GET `/api/marketplace-offering-groups/` (3 query params)
- `marketplace_offering_groups_count` HEAD `/api/marketplace-offering-groups/` — Get number of items in the collection matching the request parameters (2 query params)
- `marketplace_offering_groups_create` POST `/api/marketplace-offering-groups/` (request body)
- `marketplace_offering_groups_retrieve` GET `/api/marketplace-offering-groups/{uuid}/` (path: uuid | 1 query param)
- `marketplace_offering_groups_update` PUT `/api/marketplace-offering-groups/{uuid}/` (path: uuid | request body)
- `marketplace_offering_groups_partial_update` PATCH `/api/marketplace-offering-groups/{uuid}/` (path: uuid | request body)
- `marketplace_offering_groups_destroy` DELETE `/api/marketplace-offering-groups/{uuid}/` (path: uuid)

## marketplace-offering-merges
Module: `waldur_api_client.api.marketplace_offering_merges`

- `marketplace_offering_merges_list` GET `/api/marketplace-offering-merges/` (9 query params)
- `marketplace_offering_merges_count` HEAD `/api/marketplace-offering-merges/` — Get number of items in the collection matching the request parameters (9 query params)
- `marketplace_offering_merges_create` POST `/api/marketplace-offering-merges/` (request body)
- `marketplace_offering_merges_suggest_mapping_retrieve` GET `/api/marketplace-offering-merges/suggest_mapping/` — Suggest plan mappings by name and component mappings by type (2 query params)
- `marketplace_offering_merges_retrieve` GET `/api/marketplace-offering-merges/{uuid}/` (path: uuid)
- `marketplace_offering_merges_partial_update` PATCH `/api/marketplace-offering-merges/{uuid}/` (path: uuid | request body)
- `marketplace_offering_merges_destroy` DELETE `/api/marketplace-offering-merges/{uuid}/` (path: uuid)
- `marketplace_offering_merges_affected_list` GET `/api/marketplace-offering-merges/{uuid}/affected/` — List the rows one preview entry changes, newest first (path: uuid | 1 query param)
- `marketplace_offering_merges_execute` POST `/api/marketplace-offering-merges/{uuid}/execute/` — Queue a previewed merge for execution (path: uuid | request body)
- `marketplace_offering_merges_preview` POST `/api/marketplace-offering-merges/{uuid}/preview/` — Compute the merge preview: counts, blockers and warnings (path: uuid)
- `marketplace_offering_merges_undo` POST `/api/marketplace-offering-merges/{uuid}/undo/` — Queue the undo of a completed merge (path: uuid)

## marketplace-offering-metrics
Module: `waldur_api_client.api.marketplace_offering_metrics`

- `marketplace_offering_metrics_list` GET `/api/marketplace-offering-metrics/` (4 query params)
- `marketplace_offering_metrics_count` HEAD `/api/marketplace-offering-metrics/` — Get number of items in the collection matching the request parameters (4 query params)
- `marketplace_offering_metrics_create` POST `/api/marketplace-offering-metrics/` (request body)
- `marketplace_offering_metrics_adopt_pack` POST `/api/marketplace-offering-metrics/adopt_pack/` — Adopt a metric pack (4 query params | request body)
- `marketplace_offering_metrics_retrieve` GET `/api/marketplace-offering-metrics/{uuid}/` (path: uuid)
- `marketplace_offering_metrics_update` PUT `/api/marketplace-offering-metrics/{uuid}/` (path: uuid | request body)
- `marketplace_offering_metrics_partial_update` PATCH `/api/marketplace-offering-metrics/{uuid}/` (path: uuid | request body)
- `marketplace_offering_metrics_destroy` DELETE `/api/marketplace-offering-metrics/{uuid}/` (path: uuid)
- `marketplace_offering_metrics_archive` POST `/api/marketplace-offering-metrics/{uuid}/archive/` — Stop collecting and hide the metric from consuming projects (path: uuid)
- `marketplace_offering_metrics_pause` POST `/api/marketplace-offering-metrics/{uuid}/pause/` — Refuse new points; what was reported stays visible (path: uuid)
- `marketplace_offering_metrics_purge` POST `/api/marketplace-offering-metrics/{uuid}/purge/` — Delete everything an archived metric collected, then the metric (path: uuid)
- `marketplace_offering_metrics_resume` POST `/api/marketplace-offering-metrics/{uuid}/resume/` (path: uuid)

## marketplace-offering-permissions
Module: `waldur_api_client.api.marketplace_offering_permissions`

- `marketplace_offering_permissions_list` GET `/api/marketplace-offering-permissions/` (20 query params)
- `marketplace_offering_permissions_count` HEAD `/api/marketplace-offering-permissions/` — Get number of items in the collection matching the request parameters (20 query params)
- `marketplace_offering_permissions_retrieve` GET `/api/marketplace-offering-permissions/{id}/` (path: id)

## marketplace-offering-permissions-log
Module: `waldur_api_client.api.marketplace_offering_permissions_log`

- `marketplace_offering_permissions_log_list` GET `/api/marketplace-offering-permissions-log/` (20 query params)
- `marketplace_offering_permissions_log_count` HEAD `/api/marketplace-offering-permissions-log/` — Get number of items in the collection matching the request parameters (20 query params)
- `marketplace_offering_permissions_log_retrieve` GET `/api/marketplace-offering-permissions-log/{id}/` (path: id)

## marketplace-offering-profiles
Module: `waldur_api_client.api.marketplace_offering_profiles`

- `marketplace_offering_profiles_list` GET `/api/marketplace-offering-profiles/` (no params)
- `marketplace_offering_profiles_count` HEAD `/api/marketplace-offering-profiles/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_offering_profiles_create` POST `/api/marketplace-offering-profiles/` (request body)
- `marketplace_offering_profiles_retrieve` GET `/api/marketplace-offering-profiles/{uuid}/` (path: uuid)
- `marketplace_offering_profiles_update` PUT `/api/marketplace-offering-profiles/{uuid}/` (path: uuid | request body)
- `marketplace_offering_profiles_partial_update` PATCH `/api/marketplace-offering-profiles/{uuid}/` (path: uuid | request body)
- `marketplace_offering_profiles_destroy` DELETE `/api/marketplace-offering-profiles/{uuid}/` (path: uuid)
- `marketplace_offering_profiles_add_role` POST `/api/marketplace-offering-profiles/{uuid}/add_role/` (path: uuid | request body)
- `marketplace_offering_profiles_remove_role` POST `/api/marketplace-offering-profiles/{uuid}/remove_role/` (path: uuid | request body)

## marketplace-offering-referrals
Module: `waldur_api_client.api.marketplace_offering_referrals`

- `marketplace_offering_referrals_list` GET `/api/marketplace-offering-referrals/` — List Datacite referrals for offerings (2 query params)
- `marketplace_offering_referrals_count` HEAD `/api/marketplace-offering-referrals/` — List Datacite referrals for offerings (2 query params)
- `marketplace_offering_referrals_retrieve` GET `/api/marketplace-offering-referrals/{uuid}/` — Retrieve a specific Datacite referral (path: uuid)

## marketplace-offering-releases
Module: `waldur_api_client.api.marketplace_offering_releases`

- `marketplace_offering_releases_list` GET `/api/marketplace-offering-releases/` — List offering releases (4 query params)
- `marketplace_offering_releases_count` HEAD `/api/marketplace-offering-releases/` — List offering releases (4 query params)
- `marketplace_offering_releases_create` POST `/api/marketplace-offering-releases/` — Create an offering release (request body)
- `marketplace_offering_releases_retrieve` GET `/api/marketplace-offering-releases/{uuid}/` — Retrieve an offering release (path: uuid)
- `marketplace_offering_releases_update` PUT `/api/marketplace-offering-releases/{uuid}/` — Update an offering release (path: uuid | request body)
- `marketplace_offering_releases_partial_update` PATCH `/api/marketplace-offering-releases/{uuid}/` — Partially update an offering release (path: uuid | request body)
- `marketplace_offering_releases_destroy` DELETE `/api/marketplace-offering-releases/{uuid}/` — Delete an offering release (path: uuid)

## marketplace-offering-roles
Module: `waldur_api_client.api.marketplace_offering_roles`

- `marketplace_offering_roles_list` GET `/api/marketplace-offering-roles/` (3 query params)
- `marketplace_offering_roles_count` HEAD `/api/marketplace-offering-roles/` — Get number of items in the collection matching the request parameters (3 query params)
- `marketplace_offering_roles_create` POST `/api/marketplace-offering-roles/` (request body)
- `marketplace_offering_roles_retrieve` GET `/api/marketplace-offering-roles/{uuid}/` (path: uuid)
- `marketplace_offering_roles_update` PUT `/api/marketplace-offering-roles/{uuid}/` (path: uuid | request body)
- `marketplace_offering_roles_partial_update` PATCH `/api/marketplace-offering-roles/{uuid}/` (path: uuid | request body)
- `marketplace_offering_roles_destroy` DELETE `/api/marketplace-offering-roles/{uuid}/` (path: uuid)

## marketplace-offering-templates
Module: `waldur_api_client.api.marketplace_offering_templates`

- `marketplace_offering_templates_list` GET `/api/marketplace-offering-templates/` (4 query params)
- `marketplace_offering_templates_count` HEAD `/api/marketplace-offering-templates/` — Get number of items in the collection matching the request parameters (4 query params)
- `marketplace_offering_templates_create` POST `/api/marketplace-offering-templates/` (request body)
- `marketplace_offering_templates_load_preset` POST `/api/marketplace-offering-templates/load_preset/` — Load offering template presets (request body)
- `marketplace_offering_templates_presets_list` GET `/api/marketplace-offering-templates/presets/` — List the offering template presets (no params)
- `marketplace_offering_templates_presets_count` HEAD `/api/marketplace-offering-templates/presets/` — List the offering template presets (no params)
- `marketplace_offering_templates_retrieve` GET `/api/marketplace-offering-templates/{uuid}/` (path: uuid)
- `marketplace_offering_templates_update` PUT `/api/marketplace-offering-templates/{uuid}/` (path: uuid | request body)
- `marketplace_offering_templates_partial_update` PATCH `/api/marketplace-offering-templates/{uuid}/` (path: uuid | request body)
- `marketplace_offering_templates_destroy` DELETE `/api/marketplace-offering-templates/{uuid}/` (path: uuid)
- `marketplace_offering_templates_create_offering` POST `/api/marketplace-offering-templates/{uuid}/create_offering/` — Create an offering from the template (path: uuid | request body)
- `marketplace_offering_templates_versions_list` GET `/api/marketplace-offering-templates/{uuid}/versions/` — List the template's versions (path: uuid)

## marketplace-offering-terms-of-service
Module: `waldur_api_client.api.marketplace_offering_terms_of_service`

- `marketplace_offering_terms_of_service_list` GET `/api/marketplace-offering-terms-of-service/` — List Terms of Service configurations (6 query params)
- `marketplace_offering_terms_of_service_count` HEAD `/api/marketplace-offering-terms-of-service/` — List Terms of Service configurations (6 query params)
- `marketplace_offering_terms_of_service_create` POST `/api/marketplace-offering-terms-of-service/` — Create a Terms of Service configuration (request body)
- `marketplace_offering_terms_of_service_retrieve` GET `/api/marketplace-offering-terms-of-service/{uuid}/` — Retrieve a Terms of Service configuration (path: uuid)
- `marketplace_offering_terms_of_service_update` PUT `/api/marketplace-offering-terms-of-service/{uuid}/` — Update a Terms of Service configuration (path: uuid | request body)
- `marketplace_offering_terms_of_service_partial_update` PATCH `/api/marketplace-offering-terms-of-service/{uuid}/` — Partially update a Terms of Service configuration (path: uuid | request body)
- `marketplace_offering_terms_of_service_destroy` DELETE `/api/marketplace-offering-terms-of-service/{uuid}/` — Delete a Terms of Service configuration (path: uuid)

## marketplace-offering-usage-policies
Module: `waldur_api_client.api.marketplace_offering_usage_policies`

- `marketplace_offering_usage_policies_list` GET `/api/marketplace-offering-usage-policies/` (2 query params)
- `marketplace_offering_usage_policies_count` HEAD `/api/marketplace-offering-usage-policies/` — Get number of items in the collection matching the request parameters (2 query params)
- `marketplace_offering_usage_policies_create` POST `/api/marketplace-offering-usage-policies/` (request body)
- `marketplace_offering_usage_policies_actions_retrieve` GET `/api/marketplace-offering-usage-policies/actions/` (no params)
- `marketplace_offering_usage_policies_actions_count` HEAD `/api/marketplace-offering-usage-policies/actions/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_offering_usage_policies_retrieve` GET `/api/marketplace-offering-usage-policies/{uuid}/` (path: uuid)
- `marketplace_offering_usage_policies_update` PUT `/api/marketplace-offering-usage-policies/{uuid}/` (path: uuid | request body)
- `marketplace_offering_usage_policies_partial_update` PATCH `/api/marketplace-offering-usage-policies/{uuid}/` (path: uuid | request body)
- `marketplace_offering_usage_policies_destroy` DELETE `/api/marketplace-offering-usage-policies/{uuid}/` (path: uuid)

## marketplace-offering-user-checklist-completions
Module: `waldur_api_client.api.marketplace_offering_user_checklist_completions`

- `marketplace_offering_user_checklist_completions_list` GET `/api/marketplace-offering-user-checklist-completions/` — List checklist completions for offering users (8 query params)
- `marketplace_offering_user_checklist_completions_count` HEAD `/api/marketplace-offering-user-checklist-completions/` — List checklist completions for offering users (8 query params)
- `marketplace_offering_user_checklist_completions_retrieve` GET `/api/marketplace-offering-user-checklist-completions/{id}/` — Retrieve a checklist completion (path: id)

## marketplace-offering-users
Module: `waldur_api_client.api.marketplace_offering_users`

- `marketplace_offering_users_list` GET `/api/marketplace-offering-users/` — List offering users (25 query params)
- `marketplace_offering_users_count` HEAD `/api/marketplace-offering-users/` — List offering users (24 query params)
- `marketplace_offering_users_create` POST `/api/marketplace-offering-users/` — Create an offering user (request body)
- `marketplace_offering_users_facets_list` GET `/api/marketplace-offering-users/facets/` — Count the values each filter can still take (27 query params)
- `marketplace_offering_users_posix_identities_list` GET `/api/marketplace-offering-users/posix_identities/` — List a user's POSIX identities across all their offerings (24 query params)
- `marketplace_offering_users_posix_identities_count` HEAD `/api/marketplace-offering-users/posix_identities/` — List a user's POSIX identities across all their offerings (24 query params)
- `marketplace_offering_users_profile_field_warnings_retrieve` GET `/api/marketplace-offering-users/profile_field_warnings/` — Get profile field warnings (no params)
- `marketplace_offering_users_profile_field_warnings_count` HEAD `/api/marketplace-offering-users/profile_field_warnings/` — Get profile field warnings (no params)
- `marketplace_offering_users_retrieve` GET `/api/marketplace-offering-users/{uuid}/` — Retrieve an offering user (path: uuid | 1 query param)
- `marketplace_offering_users_update` PUT `/api/marketplace-offering-users/{uuid}/` (path: uuid | request body)
- `marketplace_offering_users_partial_update` PATCH `/api/marketplace-offering-users/{uuid}/` (path: uuid | request body)
- `marketplace_offering_users_destroy` DELETE `/api/marketplace-offering-users/{uuid}/` — Delete an offering user (path: uuid)
- `marketplace_offering_users_begin_creating` POST `/api/marketplace-offering-users/{uuid}/begin_creating/` — Begin creation process (path: uuid)
- `marketplace_offering_users_checklist_retrieve` GET `/api/marketplace-offering-users/{uuid}/checklist/` — Get checklist with questions and existing answers (path: uuid | 1 query param)
- `marketplace_offering_users_checklist_review_retrieve` GET `/api/marketplace-offering-users/{uuid}/checklist_review/` — Get checklist with questions and existing answers including review logic (reviewers only) (path: uuid)
- `marketplace_offering_users_clear_initial_password` POST `/api/marketplace-offering-users/{uuid}/clear_initial_password/` — Clear the user's initial password (path: uuid)
- `marketplace_offering_users_completion_review_status_retrieve` GET `/api/marketplace-offering-users/{uuid}/completion_review_status/` — Get checklist completion status with review triggers (reviewers only) (path: uuid)
- `marketplace_offering_users_completion_status_retrieve` GET `/api/marketplace-offering-users/{uuid}/completion_status/` — Get checklist completion status (path: uuid)
- `marketplace_offering_users_posix_allocations_list` GET `/api/marketplace-offering-users/{uuid}/posix_allocations/` — List POSIX UID/GID allocations of an offering user (path: uuid | 24 query params)
- `marketplace_offering_users_posix_groups_list` GET `/api/marketplace-offering-users/{uuid}/posix_groups/` — List project group GIDs an offering user belongs to (path: uuid | 24 query params)
- `marketplace_offering_users_request_deletion` POST `/api/marketplace-offering-users/{uuid}/request_deletion/` — Request deletion of an offering user (path: uuid)
- `marketplace_offering_users_reveal_initial_password` POST `/api/marketplace-offering-users/{uuid}/reveal_initial_password/` — Reveal the user's initial password (path: uuid)
- `marketplace_offering_users_set_deleted` POST `/api/marketplace-offering-users/{uuid}/set_deleted/` — Set state to Deleted (path: uuid)
- `marketplace_offering_users_set_deleting` POST `/api/marketplace-offering-users/{uuid}/set_deleting/` — Begin deletion process (path: uuid)
- `marketplace_offering_users_set_error_creating` POST `/api/marketplace-offering-users/{uuid}/set_error_creating/` — Set state to Error Creating (path: uuid)
- `marketplace_offering_users_set_error_deleting` POST `/api/marketplace-offering-users/{uuid}/set_error_deleting/` — Set state to Error Deleting (path: uuid)
- `marketplace_offering_users_set_initial_password` POST `/api/marketplace-offering-users/{uuid}/set_initial_password/` — Set the user's initial password (path: uuid | request body)
- `marketplace_offering_users_set_ok` POST `/api/marketplace-offering-users/{uuid}/set_ok/` — Set state to OK (path: uuid)
- `marketplace_offering_users_set_pending_account_linking` POST `/api/marketplace-offering-users/{uuid}/set_pending_account_linking/` — Set state to Pending Account Linking (path: uuid | request body)
- `marketplace_offering_users_set_pending_additional_validation` POST `/api/marketplace-offering-users/{uuid}/set_pending_additional_validation/` — Set state to Pending Additional Validation (path: uuid | request body)
- `marketplace_offering_users_set_posix_attributes` POST `/api/marketplace-offering-users/{uuid}/set_posix_attributes/` — Set POSIX attributes for an offering user (path: uuid | request body)
- `marketplace_offering_users_set_validation_complete` POST `/api/marketplace-offering-users/{uuid}/set_validation_complete/` — Set state to Validation Complete (path: uuid)
- `marketplace_offering_users_submit_answers` POST `/api/marketplace-offering-users/{uuid}/submit_answers/` — Submit checklist answers (path: uuid | request body)
- `marketplace_offering_users_update_comments_partial_update` PATCH `/api/marketplace-offering-users/{uuid}/update_comments/` — Update service provider comments (path: uuid | request body)
- `marketplace_offering_users_update_restricted` POST `/api/marketplace-offering-users/{uuid}/update_restricted/` — Update restriction status (path: uuid | request body)
- `marketplace_offering_users_update_runtime_state` POST `/api/marketplace-offering-users/{uuid}/update_runtime_state/` — Update runtime state (path: uuid | request body)
- `marketplace_offering_users_upload_answer_file` POST `/api/marketplace-offering-users/{uuid}/upload_answer_file/` — Upload one file for a FILE or MULTIPLE_FILES question, apart from the answers (path: uuid | request body)

## marketplace-openstack-duplicate-offerings
Module: `waldur_api_client.api.marketplace_openstack_duplicate_offerings`

- `marketplace_openstack_duplicate_offerings_list` GET `/api/marketplace-openstack-duplicate-offerings/` (no params)
- `marketplace_openstack_duplicate_offerings_count` HEAD `/api/marketplace-openstack-duplicate-offerings/` — Get number of items in the collection matching the request parameters (no params)

## marketplace-openstack-instance-metrics
Module: `waldur_api_client.api.marketplace_openstack_instance_metrics`

- `marketplace_openstack_instance_metrics_retrieve` GET `/api/marketplace-openstack-instance-metrics/{uuid}/` — Get how often an instance's or volume's metrics are read (path: uuid)
- `marketplace_openstack_instance_metrics_faster_updates` POST `/api/marketplace-openstack-instance-metrics/{uuid}/faster_updates/` — Read an instance's metrics faster for a while (path: uuid | request body)
- `marketplace_openstack_instance_metrics_normal_updates` POST `/api/marketplace-openstack-instance-metrics/{uuid}/normal_updates/` — Return an instance to the provider's interval (path: uuid)
- `marketplace_openstack_instance_metrics_update_now` POST `/api/marketplace-openstack-instance-metrics/{uuid}/update_now/` — Read an instance's metrics now (path: uuid)

## marketplace-openstack-offering-pci-aliases
Module: `waldur_api_client.api.marketplace_openstack_offering_pci_aliases`

- `marketplace_openstack_offering_pci_aliases_retrieve` GET `/api/marketplace-openstack-offering-pci-aliases/{uuid}/` — List the GPU models of an offering's cloud (path: uuid)

## marketplace-openstack-server-usages
Module: `waldur_api_client.api.marketplace_openstack_server_usages`

- `marketplace_openstack_server_usages_list` GET `/api/marketplace-openstack-server-usages/` (5 query params)
- `marketplace_openstack_server_usages_count` HEAD `/api/marketplace-openstack-server-usages/` — Get number of items in the collection matching the request parameters (5 query params)
- `marketplace_openstack_server_usages_retrieve` GET `/api/marketplace-openstack-server-usages/{uuid}/` (path: uuid)

## marketplace-orders
Module: `waldur_api_client.api.marketplace_orders`

- `marketplace_orders_list` GET `/api/marketplace-orders/` — List orders (27 query params)
- `marketplace_orders_count` HEAD `/api/marketplace-orders/` — List orders (26 query params)
- `marketplace_orders_create` POST `/api/marketplace-orders/` — Create an order (request body)
- `marketplace_orders_dashboard_my_orders_list` GET `/api/marketplace-orders/dashboard-my-orders/` — List current user's unfinished orders (26 query params)
- `marketplace_orders_dashboard_my_orders_count` HEAD `/api/marketplace-orders/dashboard-my-orders/` — List current user's unfinished orders (26 query params)
- `marketplace_orders_facets_list` GET `/api/marketplace-orders/facets/` — Count the values each filter can still take (29 query params)
- `marketplace_orders_retrieve` GET `/api/marketplace-orders/{uuid}/` — Retrieve an order (path: uuid | 1 query param)
- `marketplace_orders_update` PUT `/api/marketplace-orders/{uuid}/` (path: uuid | request body)
- `marketplace_orders_partial_update` PATCH `/api/marketplace-orders/{uuid}/` (path: uuid | request body)
- `marketplace_orders_destroy` DELETE `/api/marketplace-orders/{uuid}/` — Delete a pending order (path: uuid)
- `marketplace_orders_approve_by_consumer` POST `/api/marketplace-orders/{uuid}/approve_by_consumer/` — Approve an order (consumer) (path: uuid)
- `marketplace_orders_approve_by_provider` POST `/api/marketplace-orders/{uuid}/approve_by_provider/` — Approve an order (provider) (path: uuid | request body)
- `marketplace_orders_cancel` POST `/api/marketplace-orders/{uuid}/cancel/` — Cancel an order (path: uuid)
- `marketplace_orders_delete_attachment` POST `/api/marketplace-orders/{uuid}/delete_attachment/` — Delete order attachment (path: uuid)
- `marketplace_orders_offering_retrieve` GET `/api/marketplace-orders/{uuid}/offering/` — Get offering details (path: uuid | 1 query param)
- `marketplace_orders_reject_by_consumer` POST `/api/marketplace-orders/{uuid}/reject_by_consumer/` — Reject an order (consumer) (path: uuid | request body)
- `marketplace_orders_reject_by_provider` POST `/api/marketplace-orders/{uuid}/reject_by_provider/` — Reject an order (provider) (path: uuid | request body)
- `marketplace_orders_resource_retrieve` GET `/api/marketplace-orders/{uuid}/resource/` — Get resource details (path: uuid | 1 query param)
- `marketplace_orders_retry` POST `/api/marketplace-orders/{uuid}/retry/` — Retry an erred order (path: uuid)
- `marketplace_orders_set_backend_id` POST `/api/marketplace-orders/{uuid}/set_backend_id/` — Set order backend ID (path: uuid | request body)
- `marketplace_orders_set_consumer_info` POST `/api/marketplace-orders/{uuid}/set_consumer_info/` — Set consumer info on order (path: uuid | request body)
- `marketplace_orders_set_provider_info` POST `/api/marketplace-orders/{uuid}/set_provider_info/` — Set provider info on order (path: uuid | request body)
- `marketplace_orders_set_state_done` POST `/api/marketplace-orders/{uuid}/set_state_done/` — Set order state to done (agent) (path: uuid)
- `marketplace_orders_set_state_erred` POST `/api/marketplace-orders/{uuid}/set_state_erred/` — Set order state to erred (agent) (path: uuid | request body)
- `marketplace_orders_set_state_executing` POST `/api/marketplace-orders/{uuid}/set_state_executing/` — Set order state to executing (agent) (path: uuid)
- `marketplace_orders_unlink` POST `/api/marketplace-orders/{uuid}/unlink/` — Unlink an order (staff only) (path: uuid)
- `marketplace_orders_update_attachment` POST `/api/marketplace-orders/{uuid}/update_attachment/` — Update order attachment (path: uuid | request body)

## marketplace-plan-components
Module: `waldur_api_client.api.marketplace_plan_components`

- `marketplace_plan_components_list` GET `/api/marketplace-plan-components/` — List plan components (4 query params)
- `marketplace_plan_components_count` HEAD `/api/marketplace-plan-components/` — List plan components (4 query params)
- `marketplace_plan_components_retrieve` GET `/api/marketplace-plan-components/{id}/` — Retrieve a plan component (path: id)

## marketplace-plans
Module: `waldur_api_client.api.marketplace_plans`

- `marketplace_plans_list` GET `/api/marketplace-plans/` — List provider plans (4 query params)
- `marketplace_plans_count` HEAD `/api/marketplace-plans/` — List provider plans (4 query params)
- `marketplace_plans_create` POST `/api/marketplace-plans/` — Create a provider plan (request body)
- `marketplace_plans_usage_stats_list` GET `/api/marketplace-plans/usage_stats/` — Get plan usage statistics (6 query params)
- `marketplace_plans_usage_stats_count` HEAD `/api/marketplace-plans/usage_stats/` — Get plan usage statistics (6 query params)
- `marketplace_plans_retrieve` GET `/api/marketplace-plans/{uuid}/` — Retrieve a provider plan (path: uuid)
- `marketplace_plans_update` PUT `/api/marketplace-plans/{uuid}/` — Update a provider plan (path: uuid | request body)
- `marketplace_plans_partial_update` PATCH `/api/marketplace-plans/{uuid}/` — Partially update a provider plan (path: uuid | request body)
- `marketplace_plans_destroy` DELETE `/api/marketplace-plans/{uuid}/` — Delete a provider plan (path: uuid)
- `marketplace_plans_archive` POST `/api/marketplace-plans/{uuid}/archive/` — Archive a plan (path: uuid)
- `marketplace_plans_delete_organization_groups` POST `/api/marketplace-plans/{uuid}/delete_organization_groups/` — Remove all organization groups from a plan (path: uuid)
- `marketplace_plans_history_list` GET `/api/marketplace-plans/{uuid}/history/` — Get version history (path: uuid | 6 query params)
- `marketplace_plans_history_at_retrieve` GET `/api/marketplace-plans/{uuid}/history/at/` — Get object state at a specific timestamp (path: uuid | 1 query param)
- `marketplace_plans_update_discounts` POST `/api/marketplace-plans/{uuid}/update_discounts/` — Update plan component discounts (path: uuid | request body)
- `marketplace_plans_update_organization_groups` POST `/api/marketplace-plans/{uuid}/update_organization_groups/` — Update organization groups for a plan (path: uuid | request body)
- `marketplace_plans_update_prices` POST `/api/marketplace-plans/{uuid}/update_prices/` — Update plan component prices (path: uuid | request body)
- `marketplace_plans_update_quotas` POST `/api/marketplace-plans/{uuid}/update_quotas/` — Update plan component quotas (path: uuid | request body)

## marketplace-plugins
Module: `waldur_api_client.api.marketplace_plugins`

- `marketplace_plugins_list` GET `/api/marketplace-plugins/` — List available marketplace plugins and their components (no params)

## marketplace-posix-id-pools
Module: `waldur_api_client.api.marketplace_posix_id_pools`

- `marketplace_posix_id_pools_list` GET `/api/marketplace-posix-id-pools/` (4 query params)
- `marketplace_posix_id_pools_count` HEAD `/api/marketplace-posix-id-pools/` — Get number of items in the collection matching the request parameters (3 query params)
- `marketplace_posix_id_pools_create` POST `/api/marketplace-posix-id-pools/` (request body)
- `marketplace_posix_id_pools_retrieve` GET `/api/marketplace-posix-id-pools/{uuid}/` (path: uuid | 1 query param)
- `marketplace_posix_id_pools_update` PUT `/api/marketplace-posix-id-pools/{uuid}/` (path: uuid | request body)
- `marketplace_posix_id_pools_partial_update` PATCH `/api/marketplace-posix-id-pools/{uuid}/` (path: uuid | request body)
- `marketplace_posix_id_pools_destroy` DELETE `/api/marketplace-posix-id-pools/{uuid}/` (path: uuid)
- `marketplace_posix_id_pools_repoint` POST `/api/marketplace-posix-id-pools/{uuid}/repoint/` — Re-point existing accounts onto this pool (path: uuid | request body)
- `marketplace_posix_id_pools_repoint_preview_retrieve` GET `/api/marketplace-posix-id-pools/{uuid}/repoint_preview/` — Preview re-pointing existing accounts onto this pool (path: uuid)
- `marketplace_posix_id_pools_stats_retrieve` GET `/api/marketplace-posix-id-pools/{uuid}/stats/` — Pool utilization statistics (path: uuid)

## marketplace-posix-identities
Module: `waldur_api_client.api.marketplace_posix_identities`

- `marketplace_posix_identities_list` GET `/api/marketplace-posix-identities/` (14 query params)
- `marketplace_posix_identities_count` HEAD `/api/marketplace-posix-identities/` — Get number of items in the collection matching the request parameters (14 query params)
- `marketplace_posix_identities_retrieve` GET `/api/marketplace-posix-identities/{uuid}/` (path: uuid)

## marketplace-project-estimated-cost-policies
Module: `waldur_api_client.api.marketplace_project_estimated_cost_policies`

- `marketplace_project_estimated_cost_policies_list` GET `/api/marketplace-project-estimated-cost-policies/` (11 query params)
- `marketplace_project_estimated_cost_policies_count` HEAD `/api/marketplace-project-estimated-cost-policies/` — Get number of items in the collection matching the request parameters (10 query params)
- `marketplace_project_estimated_cost_policies_create` POST `/api/marketplace-project-estimated-cost-policies/` (request body)
- `marketplace_project_estimated_cost_policies_actions_retrieve` GET `/api/marketplace-project-estimated-cost-policies/actions/` (no params)
- `marketplace_project_estimated_cost_policies_actions_count` HEAD `/api/marketplace-project-estimated-cost-policies/actions/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_project_estimated_cost_policies_retrieve` GET `/api/marketplace-project-estimated-cost-policies/{uuid}/` (path: uuid | 1 query param)
- `marketplace_project_estimated_cost_policies_update` PUT `/api/marketplace-project-estimated-cost-policies/{uuid}/` (path: uuid | request body)
- `marketplace_project_estimated_cost_policies_partial_update` PATCH `/api/marketplace-project-estimated-cost-policies/{uuid}/` (path: uuid | request body)
- `marketplace_project_estimated_cost_policies_destroy` DELETE `/api/marketplace-project-estimated-cost-policies/{uuid}/` (path: uuid)
- `marketplace_project_estimated_cost_policies_history_list` GET `/api/marketplace-project-estimated-cost-policies/{uuid}/history/` — Get version history (path: uuid | 12 query params)
- `marketplace_project_estimated_cost_policies_history_at_retrieve` GET `/api/marketplace-project-estimated-cost-policies/{uuid}/history/at/` — Get object state at a specific timestamp (path: uuid | 1 query param)

## marketplace-project-metrics
Module: `waldur_api_client.api.marketplace_project_metrics`

- `marketplace_project_metrics_list` GET `/api/marketplace-project-metrics/` — Get a project's metric figures (1 query param)

## marketplace-project-order-auto-approvals
Module: `waldur_api_client.api.marketplace_project_order_auto_approvals`

- `marketplace_project_order_auto_approvals_list` GET `/api/marketplace-project-order-auto-approvals/` (3 query params)
- `marketplace_project_order_auto_approvals_count` HEAD `/api/marketplace-project-order-auto-approvals/` — Get number of items in the collection matching the request parameters (3 query params)
- `marketplace_project_order_auto_approvals_create` POST `/api/marketplace-project-order-auto-approvals/` (request body)
- `marketplace_project_order_auto_approvals_retrieve` GET `/api/marketplace-project-order-auto-approvals/{uuid}/` (path: uuid)
- `marketplace_project_order_auto_approvals_update` PUT `/api/marketplace-project-order-auto-approvals/{uuid}/` (path: uuid | request body)
- `marketplace_project_order_auto_approvals_partial_update` PATCH `/api/marketplace-project-order-auto-approvals/{uuid}/` (path: uuid | request body)
- `marketplace_project_order_auto_approvals_destroy` DELETE `/api/marketplace-project-order-auto-approvals/{uuid}/` (path: uuid)

## marketplace-project-posix-groups
Module: `waldur_api_client.api.marketplace_project_posix_groups`

- `marketplace_project_posix_groups_list` GET `/api/marketplace-project-posix-groups/` — List POSIX group GIDs assigned to a project (1 query param)
- `marketplace_project_posix_groups_count` HEAD `/api/marketplace-project-posix-groups/` — List POSIX group GIDs assigned to a project (1 query param)

## marketplace-project-service-accounts
Module: `waldur_api_client.api.marketplace_project_service_accounts`

- `marketplace_project_service_accounts_list` GET `/api/marketplace-project-service-accounts/` — List service accounts (5 query params)
- `marketplace_project_service_accounts_count` HEAD `/api/marketplace-project-service-accounts/` — List service accounts (5 query params)
- `marketplace_project_service_accounts_create` POST `/api/marketplace-project-service-accounts/` — Create a project service account (request body)
- `marketplace_project_service_accounts_retrieve` GET `/api/marketplace-project-service-accounts/{uuid}/` — Retrieve a service account (path: uuid)
- `marketplace_project_service_accounts_update` PUT `/api/marketplace-project-service-accounts/{uuid}/` — Update a service account (path: uuid | request body)
- `marketplace_project_service_accounts_partial_update` PATCH `/api/marketplace-project-service-accounts/{uuid}/` — Partially update a service account (path: uuid | request body)
- `marketplace_project_service_accounts_destroy` DELETE `/api/marketplace-project-service-accounts/{uuid}/` — Close a project service account (path: uuid)
- `marketplace_project_service_accounts_rotate_api_key` POST `/api/marketplace-project-service-accounts/{uuid}/rotate_api_key/` — Rotate API key for a project service account (path: uuid)

## marketplace-project-update-requests
Module: `waldur_api_client.api.marketplace_project_update_requests`

- `marketplace_project_update_requests_list` GET `/api/marketplace-project-update-requests/` (5 query params)
- `marketplace_project_update_requests_count` HEAD `/api/marketplace-project-update-requests/` — Get number of items in the collection matching the request parameters (5 query params)
- `marketplace_project_update_requests_retrieve` GET `/api/marketplace-project-update-requests/{uuid}/` (path: uuid)
- `marketplace_project_update_requests_approve` POST `/api/marketplace-project-update-requests/{uuid}/approve/` — Approve project update request (path: uuid | request body)
- `marketplace_project_update_requests_reject` POST `/api/marketplace-project-update-requests/{uuid}/reject/` — Reject project update request (path: uuid | request body)

## marketplace-project-usage
Module: `waldur_api_client.api.marketplace_project_usage`

- `marketplace_project_usage_components_usage_timeseries_retrieve` GET `/api/marketplace-project-usage/{uuid}/components-usage-timeseries/` — Get monthly usage buckets for a single offering (path: uuid | 4 query params)
- `marketplace_project_usage_components_usage_retrieve` GET `/api/marketplace-project-usage/{uuid}/components-usage/` — Get resource usage statistics broken down per offering (path: uuid | 1 query param)

## marketplace-provider-offerings
Module: `waldur_api_client.api.marketplace_provider_offerings`

- `marketplace_provider_offerings_list` GET `/api/marketplace-provider-offerings/` — List provider offerings (47 query params)
- `marketplace_provider_offerings_count` HEAD `/api/marketplace-provider-offerings/` — List provider offerings (46 query params)
- `marketplace_provider_offerings_create` POST `/api/marketplace-provider-offerings/` — Create a provider offering (request body)
- `marketplace_provider_offerings_aggregated_access_subnets_retrieve` GET `/api/marketplace-provider-offerings/aggregated_access_subnets/` — Aggregate access subnets across offerings (2 query params)
- `marketplace_provider_offerings_aggregated_access_subnets_count` HEAD `/api/marketplace-provider-offerings/aggregated_access_subnets/` — Aggregate access subnets across offerings (2 query params)
- `marketplace_provider_offerings_facets_list` GET `/api/marketplace-provider-offerings/facets/` — Count the values each filter can still take (49 query params)
- `marketplace_provider_offerings_groups_list` GET `/api/marketplace-provider-offerings/groups/` — List offerings grouped by provider (45 query params)
- `marketplace_provider_offerings_groups_count` HEAD `/api/marketplace-provider-offerings/groups/` — List offerings grouped by provider (45 query params)
- `marketplace_provider_offerings_import_offering` POST `/api/marketplace-provider-offerings/import_offering/` — Import offering data (request body)
- `marketplace_provider_offerings_retrieve` GET `/api/marketplace-provider-offerings/{uuid}/` — Retrieve a provider offering (path: uuid | 1 query param)
- `marketplace_provider_offerings_destroy` DELETE `/api/marketplace-provider-offerings/{uuid}/` — Delete a provider offering (path: uuid)
- `marketplace_provider_offerings_access_subnets_retrieve` GET `/api/marketplace-provider-offerings/{uuid}/access_subnets/` — List access subnets for an offering (path: uuid)
- `marketplace_provider_offerings_activate` POST `/api/marketplace-provider-offerings/{uuid}/activate/` — Activate an offering (path: uuid)
- `marketplace_provider_offerings_add_endpoint` POST `/api/marketplace-provider-offerings/{uuid}/add_endpoint/` — Add an access endpoint to an offering (path: uuid | request body)
- `marketplace_provider_offerings_add_partition` POST `/api/marketplace-provider-offerings/{uuid}/add_partition/` — Add a partition to an offering (path: uuid | request body)
- `marketplace_provider_offerings_add_qos` POST `/api/marketplace-provider-offerings/{uuid}/add_qos/` — Add a QoS profile to an offering (path: uuid | request body)
- `marketplace_provider_offerings_add_software_catalog` POST `/api/marketplace-provider-offerings/{uuid}/add_software_catalog/` — Add a software catalog to an offering (path: uuid | request body)
- `marketplace_provider_offerings_add_user` POST `/api/marketplace-provider-offerings/{uuid}/add_user/` — Grant a role to a user (path: uuid | request body)
- `marketplace_provider_offerings_archive` POST `/api/marketplace-provider-offerings/{uuid}/archive/` — Archive an offering (path: uuid)
- `marketplace_provider_offerings_check_configuration_list` GET `/api/marketplace-provider-offerings/{uuid}/check_configuration/` — Check a site agent offering against the consistency rules (path: uuid)
- `marketplace_provider_offerings_check_unique_backend_id` POST `/api/marketplace-provider-offerings/{uuid}/check_unique_backend_id/` — Check if backend_id is unique (path: uuid | request body)
- `marketplace_provider_offerings_component_stats_list` GET `/api/marketplace-provider-offerings/{uuid}/component_stats/` — Get statistics for offering components (path: uuid | 48 query params)
- `marketplace_provider_offerings_costs_list` GET `/api/marketplace-provider-offerings/{uuid}/costs/` — Get costs for an offering (path: uuid | 49 query params)
- `marketplace_provider_offerings_create_offering_component` POST `/api/marketplace-provider-offerings/{uuid}/create_offering_component/` — Create an offering component (path: uuid | request body)
- `marketplace_provider_offerings_customers_list` GET `/api/marketplace-provider-offerings/{uuid}/customers/` — Get customers for an offering (path: uuid | 47 query params)
- `marketplace_provider_offerings_delete_user_attribute_config_destroy` DELETE `/api/marketplace-provider-offerings/{uuid}/delete-user-attribute-config/` — Delete user attribute config (path: uuid)
- `marketplace_provider_offerings_delete_endpoint` POST `/api/marketplace-provider-offerings/{uuid}/delete_endpoint/` — Delete an access endpoint from an offering (path: uuid | request body)
- `marketplace_provider_offerings_delete_image` POST `/api/marketplace-provider-offerings/{uuid}/delete_image/` — Delete offering image (path: uuid)
- `marketplace_provider_offerings_delete_organization_groups` POST `/api/marketplace-provider-offerings/{uuid}/delete_organization_groups/` — Delete organization groups for offering (path: uuid)
- `marketplace_provider_offerings_delete_tags` POST `/api/marketplace-provider-offerings/{uuid}/delete_tags/` — Delete tags for offering (path: uuid)
- `marketplace_provider_offerings_delete_thumbnail` POST `/api/marketplace-provider-offerings/{uuid}/delete_thumbnail/` — Delete offering thumbnail (path: uuid)
- `marketplace_provider_offerings_delete_user` POST `/api/marketplace-provider-offerings/{uuid}/delete_user/` — Revoke a role from a user (path: uuid | request body)
- `marketplace_provider_offerings_dependents_list` GET `/api/marketplace-provider-offerings/{uuid}/dependents/` — What depends on an offering (path: uuid | 3 query params)
- `marketplace_provider_offerings_draft` POST `/api/marketplace-provider-offerings/{uuid}/draft/` — Move an offering to draft (path: uuid)
- `marketplace_provider_offerings_effective_posix_id_pool_retrieve` GET `/api/marketplace-provider-offerings/{uuid}/effective_posix_id_pool/` — Effective POSIX ID pool (path: uuid | 1 query param)
- `marketplace_provider_offerings_export_offering` POST `/api/marketplace-provider-offerings/{uuid}/export_offering/` — Export offering data (path: uuid | request body)
- `marketplace_provider_offerings_glauth_tree_retrieve` GET `/api/marketplace-provider-offerings/{uuid}/glauth_tree/` — Get structured GLauth tree for an offering (path: uuid)
- `marketplace_provider_offerings_glauth_users_config_retrieve` GET `/api/marketplace-provider-offerings/{uuid}/glauth_users_config/` — Get GLauth user configuration (path: uuid)
- `marketplace_provider_offerings_history_list` GET `/api/marketplace-provider-offerings/{uuid}/history/` — Get version history (path: uuid | 47 query params)
- `marketplace_provider_offerings_history_at_retrieve` GET `/api/marketplace-provider-offerings/{uuid}/history/at/` — Get object state at a specific timestamp (path: uuid | 1 query param)
- `marketplace_provider_offerings_import_agent_configuration` POST `/api/marketplace-provider-offerings/{uuid}/import_agent_configuration/` — Import a site agent configuration file into the agent configuration (path: uuid | request body)
- `marketplace_provider_offerings_import_maintenance_reservations` POST `/api/marketplace-provider-offerings/{uuid}/import_maintenance_reservations/` — Import the cluster's maintenance reservations as drafts (path: uuid | request body)
- `marketplace_provider_offerings_import_resource` POST `/api/marketplace-provider-offerings/{uuid}/import_resource/` — Import a resource (path: uuid | request body)
- `marketplace_provider_offerings_importable_resources_list` GET `/api/marketplace-provider-offerings/{uuid}/importable_resources/` — List importable resources (path: uuid)
- `marketplace_provider_offerings_lint_retrieve` GET `/api/marketplace-provider-offerings/{uuid}/lint/` — Check the offering's data for what breaks cost estimates (path: uuid)
- `marketplace_provider_offerings_list_course_accounts_list` GET `/api/marketplace-provider-offerings/{uuid}/list_course_accounts/` — List course accounts for an offering (path: uuid | 46 query params)
- `marketplace_provider_offerings_list_customer_projects_list` GET `/api/marketplace-provider-offerings/{uuid}/list_customer_projects/` — List customer projects for an offering (path: uuid | 1 query param)
- `marketplace_provider_offerings_list_customer_service_accounts_list` GET `/api/marketplace-provider-offerings/{uuid}/list_customer_service_accounts/` — List customer service accounts for an offering (path: uuid | 46 query params)
- `marketplace_provider_offerings_list_customer_users_list` GET `/api/marketplace-provider-offerings/{uuid}/list_customer_users/` — List customer users for an offering (path: uuid | 1 query param)
- `marketplace_provider_offerings_list_project_service_accounts_list` GET `/api/marketplace-provider-offerings/{uuid}/list_project_service_accounts/` — List project service accounts for an offering (path: uuid | 46 query params)
- `marketplace_provider_offerings_list_users_list` GET `/api/marketplace-provider-offerings/{uuid}/list_users/` — List users and their roles in a scope (path: uuid | 11 query params)
- `marketplace_provider_offerings_list_users_count` HEAD `/api/marketplace-provider-offerings/{uuid}/list_users/` — List users and their roles in a scope (path: uuid | 11 query params)
- `marketplace_provider_offerings_maintenance_reservations_retrieve` GET `/api/marketplace-provider-offerings/{uuid}/maintenance_reservations/` — Maintenance reservations the cluster should hold (path: uuid)
- `marketplace_provider_offerings_make_available` POST `/api/marketplace-provider-offerings/{uuid}/make_available/` — Mark an offering as available (path: uuid)
- `marketplace_provider_offerings_make_unavailable` POST `/api/marketplace-provider-offerings/{uuid}/make_unavailable/` — Mark an offering as unavailable (path: uuid)
- `marketplace_provider_offerings_move_offering` POST `/api/marketplace-provider-offerings/{uuid}/move_offering/` — Move an offering (path: uuid | request body)
- `marketplace_provider_offerings_offering_user_warnings_retrieve` GET `/api/marketplace-provider-offerings/{uuid}/offering_user_warnings/` — Warnings about an offering's accounts (path: uuid)
- `marketplace_provider_offerings_order_flow_description_retrieve` GET `/api/marketplace-provider-offerings/{uuid}/order_flow_description/` — Describe how orders for the offering move from placement to done (path: uuid | 4 query params)
- `marketplace_provider_offerings_orders_list` GET `/api/marketplace-provider-offerings/{uuid}/orders/` — List orders for an offering (path: uuid | 1 query param)
- `marketplace_provider_offerings_orders_retrieve` GET `/api/marketplace-provider-offerings/{uuid}/orders/{order_uuid}/` — Retrieve a specific order for an offering (path: order_uuid, uuid | 1 query param)
- `marketplace_provider_offerings_pause` POST `/api/marketplace-provider-offerings/{uuid}/pause/` — Pause an offering (path: uuid | request body)
- `marketplace_provider_offerings_refresh_offering_usernames` POST `/api/marketplace-provider-offerings/{uuid}/refresh_offering_usernames/` — Refresh offering user usernames (path: uuid)
- `marketplace_provider_offerings_remove_offering_component` POST `/api/marketplace-provider-offerings/{uuid}/remove_offering_component/` — Remove an offering component (path: uuid | request body)
- `marketplace_provider_offerings_remove_partition` POST `/api/marketplace-provider-offerings/{uuid}/remove_partition/` — Remove a partition from an offering (path: uuid | request body)
- `marketplace_provider_offerings_remove_qos` POST `/api/marketplace-provider-offerings/{uuid}/remove_qos/` — Remove a QoS profile from an offering (path: uuid | request body)
- `marketplace_provider_offerings_remove_software_catalog` POST `/api/marketplace-provider-offerings/{uuid}/remove_software_catalog/` — Remove a software catalog from an offering (path: uuid | request body)
- `marketplace_provider_offerings_save_as_template` POST `/api/marketplace-provider-offerings/{uuid}/save_as_template/` — Save the offering as an offering template (path: uuid | request body)
- `marketplace_provider_offerings_set_backend_metadata` POST `/api/marketplace-provider-offerings/{uuid}/set_backend_metadata/` — Set offering backend metadata (path: uuid | request body)
- `marketplace_provider_offerings_set_offering_group` POST `/api/marketplace-provider-offerings/{uuid}/set_offering_group/` — Assign or clear the offering group (path: uuid | request body)
- `marketplace_provider_offerings_set_partition_qos` POST `/api/marketplace-provider-offerings/{uuid}/set_partition_qos/` — Set the QoS allow-list of a partition (path: uuid | request body)
- `marketplace_provider_offerings_set_profile` POST `/api/marketplace-provider-offerings/{uuid}/set_profile/` — Bind / unbind offering to a service profile (path: uuid | request body)
- `marketplace_provider_offerings_set_software_availability` POST `/api/marketplace-provider-offerings/{uuid}/set_software_availability/` — Record which software versions are installed (path: uuid | request body)
- `marketplace_provider_offerings_site_agent_config_retrieve` GET `/api/marketplace-provider-offerings/{uuid}/site_agent_config/` — Site agent configuration of an offering (path: uuid)
- `marketplace_provider_offerings_state_counters_retrieve` GET `/api/marketplace-provider-offerings/{uuid}/state_counters/` — Get offering resource and user state counters (path: uuid)
- `marketplace_provider_offerings_stats_retrieve` GET `/api/marketplace-provider-offerings/{uuid}/stats/` — Get offering statistics (path: uuid)
- `marketplace_provider_offerings_switch_billing_mode` POST `/api/marketplace-provider-offerings/{uuid}/switch_billing_mode/` — Switch billing mode for builtin components (path: uuid | request body)
- `marketplace_provider_offerings_sync` POST `/api/marketplace-provider-offerings/{uuid}/sync/` — Synchronize offering service settings (path: uuid)
- `marketplace_provider_offerings_sync_resources` POST `/api/marketplace-provider-offerings/{uuid}/sync_resources/` — Synchronize offering resources (path: uuid)
- `marketplace_provider_offerings_template_diff_retrieve` GET `/api/marketplace-provider-offerings/{uuid}/template_diff/` — Compare the offering with its offering template (path: uuid)
- `marketplace_provider_offerings_tos_stats_retrieve` GET `/api/marketplace-provider-offerings/{uuid}/tos_stats/` — Get Terms of Service consent statistics (path: uuid)
- `marketplace_provider_offerings_unpause` POST `/api/marketplace-provider-offerings/{uuid}/unpause/` — Unpause an offering (path: uuid)
- `marketplace_provider_offerings_update_user_attribute_config` POST `/api/marketplace-provider-offerings/{uuid}/update-user-attribute-config/` — Update user attribute config (path: uuid | request body)
- `marketplace_provider_offerings_update_user_attribute_config_update` PUT `/api/marketplace-provider-offerings/{uuid}/update-user-attribute-config/` — Update user attribute config (path: uuid | request body)
- `marketplace_provider_offerings_update_user_attribute_config_partial_update` PATCH `/api/marketplace-provider-offerings/{uuid}/update-user-attribute-config/` — Update user attribute config (path: uuid | request body)
- `marketplace_provider_offerings_update_attributes` POST `/api/marketplace-provider-offerings/{uuid}/update_attributes/` — Update offering attributes (path: uuid | request body)
- `marketplace_provider_offerings_update_backend_id_rules` POST `/api/marketplace-provider-offerings/{uuid}/update_backend_id_rules/` — Update offering backend_id rules (path: uuid | request body)
- `marketplace_provider_offerings_update_compliance_checklist` POST `/api/marketplace-provider-offerings/{uuid}/update_compliance_checklist/` — Update offering compliance checklist (path: uuid | request body)
- `marketplace_provider_offerings_update_description` POST `/api/marketplace-provider-offerings/{uuid}/update_description/` — Update offering category (path: uuid | request body)
- `marketplace_provider_offerings_update_endpoint` POST `/api/marketplace-provider-offerings/{uuid}/update_endpoint/` — Update an access endpoint of an offering (path: uuid | request body)
- `marketplace_provider_offerings_update_image` POST `/api/marketplace-provider-offerings/{uuid}/update_image/` — Update offering image (path: uuid | request body)
- `marketplace_provider_offerings_update_integration` POST `/api/marketplace-provider-offerings/{uuid}/update_integration/` — Update offering integration settings (path: uuid | request body)
- `marketplace_provider_offerings_update_location` POST `/api/marketplace-provider-offerings/{uuid}/update_location/` — Update offering location (path: uuid | request body)
- `marketplace_provider_offerings_update_offering_component` POST `/api/marketplace-provider-offerings/{uuid}/update_offering_component/` — Update an offering component (path: uuid | request body)
- `marketplace_provider_offerings_update_options` POST `/api/marketplace-provider-offerings/{uuid}/update_options/` — Update offering options (path: uuid | request body)
- `marketplace_provider_offerings_update_organization_groups` POST `/api/marketplace-provider-offerings/{uuid}/update_organization_groups/` — Update organization groups for offering (path: uuid | request body)
- `marketplace_provider_offerings_update_overview` POST `/api/marketplace-provider-offerings/{uuid}/update_overview/` — Update offering overview (path: uuid | request body)
- `marketplace_provider_offerings_update_partition_partial_update` PATCH `/api/marketplace-provider-offerings/{uuid}/update_partition/` — Update a partition of an offering (path: uuid | request body)
- `marketplace_provider_offerings_update_qos_partial_update` PATCH `/api/marketplace-provider-offerings/{uuid}/update_qos/` — Update a QoS profile of an offering (path: uuid | request body)
- `marketplace_provider_offerings_update_resource_options` POST `/api/marketplace-provider-offerings/{uuid}/update_resource_options/` — Update offering resource options (path: uuid | request body)
- `marketplace_provider_offerings_update_software_catalog_partial_update` PATCH `/api/marketplace-provider-offerings/{uuid}/update_software_catalog/` — Update software catalog configuration (path: uuid | request body)
- `marketplace_provider_offerings_update_tags` POST `/api/marketplace-provider-offerings/{uuid}/update_tags/` — Update tags for offering (path: uuid | request body)
- `marketplace_provider_offerings_update_thumbnail` POST `/api/marketplace-provider-offerings/{uuid}/update_thumbnail/` — Update offering thumbnail (path: uuid | request body)
- `marketplace_provider_offerings_update_type` POST `/api/marketplace-provider-offerings/{uuid}/update_type/` — Swap offering type (path: uuid | request body)
- `marketplace_provider_offerings_update_user` POST `/api/marketplace-provider-offerings/{uuid}/update_user/` — Update a user's role expiration (path: uuid | request body)
- `marketplace_provider_offerings_upload_markdown_image` POST `/api/marketplace-provider-offerings/{uuid}/upload_markdown_image/` — Upload markdown image (path: uuid | request body)
- `marketplace_provider_offerings_user_attribute_config_retrieve` GET `/api/marketplace-provider-offerings/{uuid}/user-attribute-config/` — Get user attribute config (path: uuid)
- `marketplace_provider_offerings_user_has_resource_access_retrieve` GET `/api/marketplace-provider-offerings/{uuid}/user_has_resource_access/` — Check whether a user has an offering account (path: uuid | 1 query param)
- `marketplace_provider_offerings_user_resource_roles_list` GET `/api/marketplace-provider-offerings/{uuid}/user_resource_roles/` — List a user's roles on the offering's resources (path: uuid | 1 query param)

## marketplace-provider-resource-projects
Module: `waldur_api_client.api.marketplace_provider_resource_projects`

- `marketplace_provider_resource_projects_list` GET `/api/marketplace-provider-resource-projects/` (3 query params)
- `marketplace_provider_resource_projects_count` HEAD `/api/marketplace-provider-resource-projects/` — Get number of items in the collection matching the request parameters (3 query params)
- `marketplace_provider_resource_projects_retrieve` GET `/api/marketplace-provider-resource-projects/{uuid}/` (path: uuid)
- `marketplace_provider_resource_projects_update` PUT `/api/marketplace-provider-resource-projects/{uuid}/` (path: uuid | request body)
- `marketplace_provider_resource_projects_partial_update` PATCH `/api/marketplace-provider-resource-projects/{uuid}/` (path: uuid | request body)
- `marketplace_provider_resource_projects_add_user` POST `/api/marketplace-provider-resource-projects/{uuid}/add_user/` — Grant a role to a user (path: uuid | request body)
- `marketplace_provider_resource_projects_delete_user` POST `/api/marketplace-provider-resource-projects/{uuid}/delete_user/` — Revoke a role from a user (path: uuid | request body)
- `marketplace_provider_resource_projects_list_users_list` GET `/api/marketplace-provider-resource-projects/{uuid}/list_users/` — List users and their roles in a scope (path: uuid | 11 query params)
- `marketplace_provider_resource_projects_list_users_count` HEAD `/api/marketplace-provider-resource-projects/{uuid}/list_users/` — List users and their roles in a scope (path: uuid | 11 query params)
- `marketplace_provider_resource_projects_set_backend_id` POST `/api/marketplace-provider-resource-projects/{uuid}/set_backend_id/` (path: uuid | request body)
- `marketplace_provider_resource_projects_set_state_erred` POST `/api/marketplace-provider-resource-projects/{uuid}/set_state_erred/` (path: uuid | request body)
- `marketplace_provider_resource_projects_set_state_ok` POST `/api/marketplace-provider-resource-projects/{uuid}/set_state_ok/` (path: uuid)
- `marketplace_provider_resource_projects_update_user` POST `/api/marketplace-provider-resource-projects/{uuid}/update_user/` — Update a user's role expiration (path: uuid | request body)

## marketplace-provider-resources
Module: `waldur_api_client.api.marketplace_provider_resources`

- `marketplace_provider_resources_list` GET `/api/marketplace-provider-resources/` — List provider resources (51 query params)
- `marketplace_provider_resources_count` HEAD `/api/marketplace-provider-resources/` — List provider resources (50 query params)
- `marketplace_provider_resources_facets_list` GET `/api/marketplace-provider-resources/facets/` — Count the values each filter can still take (53 query params)
- `marketplace_provider_resources_retrieve` GET `/api/marketplace-provider-resources/{uuid}/` — Retrieve a provider resource (path: uuid | 1 query param)
- `marketplace_provider_resources_update` PUT `/api/marketplace-provider-resources/{uuid}/` — Update a provider resource (path: uuid | request body)
- `marketplace_provider_resources_partial_update` PATCH `/api/marketplace-provider-resources/{uuid}/` — Partially update a provider resource (path: uuid | request body)
- `marketplace_provider_resources_add_user` POST `/api/marketplace-provider-resources/{uuid}/add_user/` — Grant a role to a user (path: uuid | request body)
- `marketplace_provider_resources_adjust_dates` POST `/api/marketplace-provider-resources/{uuid}/adjust_dates/` — Adjust resource start and end dates (staff only) (path: uuid | request body)
- `marketplace_provider_resources_delete_user` POST `/api/marketplace-provider-resources/{uuid}/delete_user/` — Revoke a role from a user (path: uuid | request body)
- `marketplace_provider_resources_details_retrieve` GET `/api/marketplace-provider-resources/{uuid}/details/` — Get resource details (path: uuid)
- `marketplace_provider_resources_glauth_tree_retrieve` GET `/api/marketplace-provider-resources/{uuid}/glauth_tree/` — Get structured GLauth tree for a resource (path: uuid)
- `marketplace_provider_resources_glauth_users_config_retrieve` GET `/api/marketplace-provider-resources/{uuid}/glauth_users_config/` — Get GLauth user configuration for a resource (path: uuid)
- `marketplace_provider_resources_history_list` GET `/api/marketplace-provider-resources/{uuid}/history/` — Get version history (path: uuid | 51 query params)
- `marketplace_provider_resources_history_at_retrieve` GET `/api/marketplace-provider-resources/{uuid}/history/at/` — Get object state at a specific timestamp (path: uuid | 1 query param)
- `marketplace_provider_resources_list_users_list` GET `/api/marketplace-provider-resources/{uuid}/list_users/` — List users and their roles in a scope (path: uuid | 11 query params)
- `marketplace_provider_resources_list_users_count` HEAD `/api/marketplace-provider-resources/{uuid}/list_users/` — List users and their roles in a scope (path: uuid | 11 query params)
- `marketplace_provider_resources_move_resource` POST `/api/marketplace-provider-resources/{uuid}/move_resource/` — Move a resource to another project (path: uuid | request body)
- `marketplace_provider_resources_offering_retrieve` GET `/api/marketplace-provider-resources/{uuid}/offering/` — Get offering details (path: uuid | 1 query param)
- `marketplace_provider_resources_offering_for_subresources_list` GET `/api/marketplace-provider-resources/{uuid}/offering_for_subresources/` — List offerings for sub-resources (path: uuid)
- `marketplace_provider_resources_order_period_usage_list` GET `/api/marketplace-provider-resources/{uuid}/order_period_usage/` — Get usage for the whole order period (path: uuid)
- `marketplace_provider_resources_plan_periods_list` GET `/api/marketplace-provider-resources/{uuid}/plan_periods/` — List resource plan periods (path: uuid)
- `marketplace_provider_resources_pull` POST `/api/marketplace-provider-resources/{uuid}/pull/` — Pull resource data (path: uuid)
- `marketplace_provider_resources_refresh_last_sync` POST `/api/marketplace-provider-resources/{uuid}/refresh_last_sync/` — Refresh last sync time (path: uuid)
- `marketplace_provider_resources_restore` POST `/api/marketplace-provider-resources/{uuid}/restore/` (path: uuid | request body)
- `marketplace_provider_resources_reveal_option_secret` POST `/api/marketplace-provider-resources/{uuid}/reveal_option_secret/` — Reveal the value of a secret option (path: uuid | request body)
- `marketplace_provider_resources_robot_account_users_list` GET `/api/marketplace-provider-resources/{uuid}/robot_account_users/` — List users a robot account on this resource may link (path: uuid | 2 query params)
- `marketplace_provider_resources_set_as_erred` POST `/api/marketplace-provider-resources/{uuid}/set_as_erred/` — Set resource state to erred (path: uuid | request body)
- `marketplace_provider_resources_set_as_ok` POST `/api/marketplace-provider-resources/{uuid}/set_as_ok/` — Set resource state to OK (path: uuid)
- `marketplace_provider_resources_set_backend_id` POST `/api/marketplace-provider-resources/{uuid}/set_backend_id/` — Set resource backend ID (path: uuid | request body)
- `marketplace_provider_resources_set_backend_metadata` POST `/api/marketplace-provider-resources/{uuid}/set_backend_metadata/` — Set resource backend metadata (path: uuid | request body)
- `marketplace_provider_resources_set_downscaled` POST `/api/marketplace-provider-resources/{uuid}/set_downscaled/` — Set downscaled flag for resource (path: uuid | request body)
- `marketplace_provider_resources_set_effective_id` POST `/api/marketplace-provider-resources/{uuid}/set_effective_id/` — Set resource effective ID (path: uuid | request body)
- `marketplace_provider_resources_set_end_date` POST `/api/marketplace-provider-resources/{uuid}/set_end_date/` — Set end date of the resource (path: uuid | request body)
- `marketplace_provider_resources_set_end_date_by_provider` POST `/api/marketplace-provider-resources/{uuid}/set_end_date_by_provider/` — Set end date by provider (path: uuid | request body)
- `marketplace_provider_resources_set_end_date_by_staff` POST `/api/marketplace-provider-resources/{uuid}/set_end_date_by_staff/` — Set end date of the resource by staff (path: uuid | request body)
- `marketplace_provider_resources_set_endpoints` POST `/api/marketplace-provider-resources/{uuid}/set_endpoints/` — Set resource access endpoints (path: uuid | request body)
- `marketplace_provider_resources_set_limits` POST `/api/marketplace-provider-resources/{uuid}/set_limits/` — Set resource limits (path: uuid | request body)
- `marketplace_provider_resources_set_membership_sync_statuses` POST `/api/marketplace-provider-resources/{uuid}/set_membership_sync_statuses/` — Report per-member sync statuses for a resource (path: uuid | request body)
- `marketplace_provider_resources_set_option_secret` POST `/api/marketplace-provider-resources/{uuid}/set_option_secret/` — Set the value of a secret option (path: uuid | request body)
- `marketplace_provider_resources_set_paused` POST `/api/marketplace-provider-resources/{uuid}/set_paused/` — Set paused flag for resource (path: uuid | request body)
- `marketplace_provider_resources_set_restrict_member_access` POST `/api/marketplace-provider-resources/{uuid}/set_restrict_member_access/` — Set restrict member access flag (path: uuid | request body)
- `marketplace_provider_resources_set_slug` POST `/api/marketplace-provider-resources/{uuid}/set_slug/` — Set resource slug (path: uuid | request body)
- `marketplace_provider_resources_set_state_ok` POST `/api/marketplace-provider-resources/{uuid}/set_state_ok/` — Set resource state to OK (path: uuid)
- `marketplace_provider_resources_submit_report` POST `/api/marketplace-provider-resources/{uuid}/submit_report/` — Submit a report for a resource (path: uuid | request body)
- `marketplace_provider_resources_sync_user_roles` POST `/api/marketplace-provider-resources/{uuid}/sync_user_roles/` — Trigger user role sync for this resource (path: uuid)
- `marketplace_provider_resources_team_list` GET `/api/marketplace-provider-resources/{uuid}/team/` — Get resource team (path: uuid | 1 query param)
- `marketplace_provider_resources_terminate` POST `/api/marketplace-provider-resources/{uuid}/terminate/` — Terminate a resource (path: uuid | request body)
- `marketplace_provider_resources_unlink` POST `/api/marketplace-provider-resources/{uuid}/unlink/` — Unlink a resource (staff only) (path: uuid)
- `marketplace_provider_resources_update_options` POST `/api/marketplace-provider-resources/{uuid}/update_options/` — Update resource options (path: uuid | request body)
- `marketplace_provider_resources_update_options_direct` POST `/api/marketplace-provider-resources/{uuid}/update_options_direct/` — Update resource options directly (path: uuid | request body)
- `marketplace_provider_resources_update_user` POST `/api/marketplace-provider-resources/{uuid}/update_user/` — Update a user's role expiration (path: uuid | request body)

## marketplace-public-api
Module: `waldur_api_client.api.marketplace_public_api`

- `marketplace_public_api_check_signature` POST `/api/marketplace-public-api/check_signature/` — Check service provider signature (request body)
- `marketplace_public_api_set_usage` POST `/api/marketplace-public-api/set_usage/` — Set component usage with signature (request body)

## marketplace-public-offerings
Module: `waldur_api_client.api.marketplace_public_offerings`

- `marketplace_public_offerings_list` GET `/api/marketplace-public-offerings/` — List public offerings (46 query params)
- `marketplace_public_offerings_count` HEAD `/api/marketplace-public-offerings/` — List public offerings (45 query params)
- `marketplace_public_offerings_facets_list` GET `/api/marketplace-public-offerings/facets/` — Count the values each filter can still take (48 query params)
- `marketplace_public_offerings_retrieve` GET `/api/marketplace-public-offerings/{uuid}/` — Retrieve a public offering (path: uuid | 1 query param)
- `marketplace_public_offerings_k8s_sites_retrieve` GET `/api/marketplace-public-offerings/{uuid}/k8s_sites/` — List the sites and common flavors of a Kubernetes option (path: uuid | 2 query params)
- `marketplace_public_offerings_plans_list` GET `/api/marketplace-public-offerings/{uuid}/plans/` — List plans for an offering (path: uuid)
- `marketplace_public_offerings_plans_retrieve` GET `/api/marketplace-public-offerings/{uuid}/plans/{plan_uuid}/` — Retrieve a specific plan for an offering (path: plan_uuid, uuid)

## marketplace-related-customers
Module: `waldur_api_client.api.marketplace_related_customers`

- `marketplace_related_customers_list` GET `/api/marketplace-related-customers/{customer_uuid}/` (path: customer_uuid | 2 query params)

## marketplace-remote-synchronisations
Module: `waldur_api_client.api.marketplace_remote_synchronisations`

- `marketplace_remote_synchronisations_list` GET `/api/marketplace-remote-synchronisations/` (no params)
- `marketplace_remote_synchronisations_count` HEAD `/api/marketplace-remote-synchronisations/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_remote_synchronisations_create` POST `/api/marketplace-remote-synchronisations/` (request body)
- `marketplace_remote_synchronisations_retrieve` GET `/api/marketplace-remote-synchronisations/{uuid}/` (path: uuid)
- `marketplace_remote_synchronisations_update` PUT `/api/marketplace-remote-synchronisations/{uuid}/` (path: uuid | request body)
- `marketplace_remote_synchronisations_partial_update` PATCH `/api/marketplace-remote-synchronisations/{uuid}/` (path: uuid | request body)
- `marketplace_remote_synchronisations_destroy` DELETE `/api/marketplace-remote-synchronisations/{uuid}/` (path: uuid)
- `marketplace_remote_synchronisations_run_synchronisation` POST `/api/marketplace-remote-synchronisations/{uuid}/run_synchronisation/` (path: uuid)

## marketplace-resource-api-keys
Module: `waldur_api_client.api.marketplace_resource_api_keys`

- `marketplace_resource_api_keys_list` GET `/api/marketplace-resource-api-keys/` (12 query params)
- `marketplace_resource_api_keys_count` HEAD `/api/marketplace-resource-api-keys/` — Get number of items in the collection matching the request parameters (12 query params)
- `marketplace_resource_api_keys_create` POST `/api/marketplace-resource-api-keys/` — Request an API key (request body)
- `marketplace_resource_api_keys_insights_retrieve` GET `/api/marketplace-resource-api-keys/insights/` — What API keys spent over time, with charts (13 query params)
- `marketplace_resource_api_keys_insights_count` HEAD `/api/marketplace-resource-api-keys/insights/` — What API keys spent over time, with charts (13 query params)
- `marketplace_resource_api_keys_report_created` POST `/api/marketplace-resource-api-keys/report_created/` — Report a freshly-applied API key (request body)
- `marketplace_resource_api_keys_usage_totals_retrieve` GET `/api/marketplace-resource-api-keys/usage_totals/` — Total API key usage of a resource, offering or provider (12 query params)
- `marketplace_resource_api_keys_usage_totals_count` HEAD `/api/marketplace-resource-api-keys/usage_totals/` — Total API key usage of a resource, offering or provider (12 query params)
- `marketplace_resource_api_keys_retrieve` GET `/api/marketplace-resource-api-keys/{uuid}/` (path: uuid)
- `marketplace_resource_api_keys_partial_update` PATCH `/api/marketplace-resource-api-keys/{uuid}/` — Edit an API key (path: uuid | request body)
- `marketplace_resource_api_keys_destroy` DELETE `/api/marketplace-resource-api-keys/{uuid}/` — Delete an API key (path: uuid)
- `marketplace_resource_api_keys_pause` POST `/api/marketplace-resource-api-keys/{uuid}/pause/` — Pause an API key (path: uuid)
- `marketplace_resource_api_keys_report_usage` POST `/api/marketplace-resource-api-keys/{uuid}/report_usage/` — Report API key usage (path: uuid | request body)
- `marketplace_resource_api_keys_resume` POST `/api/marketplace-resource-api-keys/{uuid}/resume/` — Resume an API key (path: uuid)
- `marketplace_resource_api_keys_retry` POST `/api/marketplace-resource-api-keys/{uuid}/retry/` — Retry a failed API key command (path: uuid)
- `marketplace_resource_api_keys_reveal_retrieve` GET `/api/marketplace-resource-api-keys/{uuid}/reveal/` — Reveal an API key (deprecated: use POST) (path: uuid)
- `marketplace_resource_api_keys_reveal` POST `/api/marketplace-resource-api-keys/{uuid}/reveal/` — Reveal an API key (path: uuid)
- `marketplace_resource_api_keys_rotate` POST `/api/marketplace-resource-api-keys/{uuid}/rotate/` — Rotate an API key (path: uuid)
- `marketplace_resource_api_keys_s3_bucket_details_retrieve` GET `/api/marketplace-resource-api-keys/{uuid}/s3/bucket-details/` — S3 browser: bucket details (path: uuid | 1 query param)
- `marketplace_resource_api_keys_s3_buckets_list` GET `/api/marketplace-resource-api-keys/{uuid}/s3/buckets/` — S3 browser: list buckets (path: uuid)
- `marketplace_resource_api_keys_s3_create_bucket` POST `/api/marketplace-resource-api-keys/{uuid}/s3/create-bucket/` — S3 browser: create a bucket (path: uuid | request body)
- `marketplace_resource_api_keys_s3_delete_bucket` POST `/api/marketplace-resource-api-keys/{uuid}/s3/delete-bucket/` — S3 browser: delete an empty bucket (path: uuid | request body)
- `marketplace_resource_api_keys_s3_delete_objects` POST `/api/marketplace-resource-api-keys/{uuid}/s3/delete-objects/` — S3 browser: delete objects (path: uuid | request body)
- `marketplace_resource_api_keys_s3_download_url` POST `/api/marketplace-resource-api-keys/{uuid}/s3/download-url/` — S3 browser: download link (path: uuid | request body)
- `marketplace_resource_api_keys_s3_info_retrieve` GET `/api/marketplace-resource-api-keys/{uuid}/s3/info/` — S3 browser: connection details (path: uuid)
- `marketplace_resource_api_keys_s3_object_details_retrieve` GET `/api/marketplace-resource-api-keys/{uuid}/s3/object-details/` — S3 browser: object details (path: uuid | 2 query params)
- `marketplace_resource_api_keys_s3_objects_retrieve` GET `/api/marketplace-resource-api-keys/{uuid}/s3/objects/` — S3 browser: list objects (path: uuid | 3 query params)
- `marketplace_resource_api_keys_s3_upload` POST `/api/marketplace-resource-api-keys/{uuid}/s3/upload/` — S3 browser: upload a small file (path: uuid | request body)
- `marketplace_resource_api_keys_set_deleted` POST `/api/marketplace-resource-api-keys/{uuid}/set_deleted/` — Report an API key deleted (path: uuid)
- `marketplace_resource_api_keys_set_erred` POST `/api/marketplace-resource-api-keys/{uuid}/set_erred/` — Mark an API key as erred (path: uuid | request body)
- `marketplace_resource_api_keys_set_key` POST `/api/marketplace-resource-api-keys/{uuid}/set_key/` — Report a created or rotated API key value (path: uuid | request body)
- `marketplace_resource_api_keys_set_ok` POST `/api/marketplace-resource-api-keys/{uuid}/set_ok/` — Report an API key resumed or updated (path: uuid)
- `marketplace_resource_api_keys_set_paused` POST `/api/marketplace-resource-api-keys/{uuid}/set_paused/` — Report an API key paused (path: uuid)

## marketplace-resource-end-date-change-requests
Module: `waldur_api_client.api.marketplace_resource_end_date_change_requests`

- `marketplace_resource_end_date_change_requests_list` GET `/api/marketplace-resource-end-date-change-requests/` (6 query params)
- `marketplace_resource_end_date_change_requests_count` HEAD `/api/marketplace-resource-end-date-change-requests/` — Get number of items in the collection matching the request parameters (6 query params)
- `marketplace_resource_end_date_change_requests_create` POST `/api/marketplace-resource-end-date-change-requests/` (request body)
- `marketplace_resource_end_date_change_requests_retrieve` GET `/api/marketplace-resource-end-date-change-requests/{uuid}/` (path: uuid)
- `marketplace_resource_end_date_change_requests_approve` POST `/api/marketplace-resource-end-date-change-requests/{uuid}/approve/` — Approve resource end date change request and apply the date to the resource (path: uuid | request body)
- `marketplace_resource_end_date_change_requests_cancel` POST `/api/marketplace-resource-end-date-change-requests/{uuid}/cancel/` — Cancel resource end date change request (path: uuid)
- `marketplace_resource_end_date_change_requests_reject` POST `/api/marketplace-resource-end-date-change-requests/{uuid}/reject/` — Reject resource end date change request (path: uuid | request body)
- `marketplace_resource_end_date_change_requests_set_backend_id` POST `/api/marketplace-resource-end-date-change-requests/{uuid}/set_backend_id/` — Set end date change request backend ID (path: uuid | request body)

## marketplace-resource-limit-change-requests
Module: `waldur_api_client.api.marketplace_resource_limit_change_requests`

- `marketplace_resource_limit_change_requests_list` GET `/api/marketplace-resource-limit-change-requests/` (5 query params)
- `marketplace_resource_limit_change_requests_count` HEAD `/api/marketplace-resource-limit-change-requests/` — Get number of items in the collection matching the request parameters (5 query params)
- `marketplace_resource_limit_change_requests_create` POST `/api/marketplace-resource-limit-change-requests/` (request body)
- `marketplace_resource_limit_change_requests_retrieve` GET `/api/marketplace-resource-limit-change-requests/{uuid}/` (path: uuid)
- `marketplace_resource_limit_change_requests_approve` POST `/api/marketplace-resource-limit-change-requests/{uuid}/approve/` — Approve resource limit change request and apply limits via marketplace order (path: uuid | request body)
- `marketplace_resource_limit_change_requests_cancel` POST `/api/marketplace-resource-limit-change-requests/{uuid}/cancel/` — Cancel resource limit change request (path: uuid)
- `marketplace_resource_limit_change_requests_reject` POST `/api/marketplace-resource-limit-change-requests/{uuid}/reject/` — Reject resource limit change request (path: uuid | request body)

## marketplace-resource-metrics
Module: `waldur_api_client.api.marketplace_resource_metrics`

- `marketplace_resource_metrics_list` GET `/api/marketplace-resource-metrics/` — Get a resource's metric figures (1 query param)

## marketplace-resource-offerings
Module: `waldur_api_client.api.marketplace_resource_offerings`

- `marketplace_resource_offerings_list` GET `/api/marketplace-resource-offerings/{category_uuid}/` (path: category_uuid | 2 query params)

## marketplace-resource-projects
Module: `waldur_api_client.api.marketplace_resource_projects`

- `marketplace_resource_projects_list` GET `/api/marketplace-resource-projects/` (3 query params)
- `marketplace_resource_projects_count` HEAD `/api/marketplace-resource-projects/` — Get number of items in the collection matching the request parameters (3 query params)
- `marketplace_resource_projects_create` POST `/api/marketplace-resource-projects/` (request body)
- `marketplace_resource_projects_retrieve` GET `/api/marketplace-resource-projects/{uuid}/` (path: uuid)
- `marketplace_resource_projects_update` PUT `/api/marketplace-resource-projects/{uuid}/` (path: uuid | request body)
- `marketplace_resource_projects_partial_update` PATCH `/api/marketplace-resource-projects/{uuid}/` (path: uuid | request body)
- `marketplace_resource_projects_destroy` DELETE `/api/marketplace-resource-projects/{uuid}/` (path: uuid | 1 query param)
- `marketplace_resource_projects_add_user` POST `/api/marketplace-resource-projects/{uuid}/add_user/` — Grant a role to a user (path: uuid | request body)
- `marketplace_resource_projects_delete_user` POST `/api/marketplace-resource-projects/{uuid}/delete_user/` — Revoke a role from a user (path: uuid | request body)
- `marketplace_resource_projects_list_users_list` GET `/api/marketplace-resource-projects/{uuid}/list_users/` — List users and their roles in a scope (path: uuid | 11 query params)
- `marketplace_resource_projects_list_users_count` HEAD `/api/marketplace-resource-projects/{uuid}/list_users/` — List users and their roles in a scope (path: uuid | 11 query params)
- `marketplace_resource_projects_recover` POST `/api/marketplace-resource-projects/{uuid}/recover/` — Recover a soft-deleted resource project (path: uuid | request body)
- `marketplace_resource_projects_update_user` POST `/api/marketplace-resource-projects/{uuid}/update_user/` — Update a user's role expiration (path: uuid | request body)

## marketplace-resources
Module: `waldur_api_client.api.marketplace_resources`

- `marketplace_resources_list` GET `/api/marketplace-resources/` — List consumer resources (51 query params)
- `marketplace_resources_count` HEAD `/api/marketplace-resources/` — List consumer resources (50 query params)
- `marketplace_resources_facets_list` GET `/api/marketplace-resources/facets/` — Count the values each filter can still take (53 query params)
- `marketplace_resources_suggest_name` POST `/api/marketplace-resources/suggest_name/` — Suggest a resource name (request body)
- `marketplace_resources_retrieve` GET `/api/marketplace-resources/{uuid}/` — Retrieve a consumer resource (path: uuid | 1 query param)
- `marketplace_resources_update` PUT `/api/marketplace-resources/{uuid}/` — Update a consumer resource (path: uuid | request body)
- `marketplace_resources_partial_update` PATCH `/api/marketplace-resources/{uuid}/` — Partially update a consumer resource (path: uuid | request body)
- `marketplace_resources_add_user` POST `/api/marketplace-resources/{uuid}/add_user/` — Grant a role to a user (path: uuid | request body)
- `marketplace_resources_adjust_dates` POST `/api/marketplace-resources/{uuid}/adjust_dates/` — Adjust resource start and end dates (staff only) (path: uuid | request body)
- `marketplace_resources_delete_user` POST `/api/marketplace-resources/{uuid}/delete_user/` — Revoke a role from a user (path: uuid | request body)
- `marketplace_resources_details_retrieve` GET `/api/marketplace-resources/{uuid}/details/` — Get resource details (path: uuid)
- `marketplace_resources_estimate_limit_change` POST `/api/marketplace-resources/{uuid}/estimate_limit_change/` — Estimate the charge for a prepaid limit change (path: uuid | request body)
- `marketplace_resources_estimate_renewal` POST `/api/marketplace-resources/{uuid}/estimate_renewal/` — Estimate renewal cost breakdown (path: uuid | request body)
- `marketplace_resources_history_list` GET `/api/marketplace-resources/{uuid}/history/` — Get version history (path: uuid | 51 query params)
- `marketplace_resources_history_at_retrieve` GET `/api/marketplace-resources/{uuid}/history/at/` — Get object state at a specific timestamp (path: uuid | 1 query param)
- `marketplace_resources_list_users_list` GET `/api/marketplace-resources/{uuid}/list_users/` — List users and their roles in a scope (path: uuid | 11 query params)
- `marketplace_resources_list_users_count` HEAD `/api/marketplace-resources/{uuid}/list_users/` — List users and their roles in a scope (path: uuid | 11 query params)
- `marketplace_resources_move_resource` POST `/api/marketplace-resources/{uuid}/move_resource/` — Move a resource to another project (path: uuid | request body)
- `marketplace_resources_offering_retrieve` GET `/api/marketplace-resources/{uuid}/offering/` — Get offering details (path: uuid | 1 query param)
- `marketplace_resources_offering_for_subresources_list` GET `/api/marketplace-resources/{uuid}/offering_for_subresources/` — List offerings for sub-resources (path: uuid)
- `marketplace_resources_order_period_usage_list` GET `/api/marketplace-resources/{uuid}/order_period_usage/` — Get usage for the whole order period (path: uuid)
- `marketplace_resources_plan_periods_list` GET `/api/marketplace-resources/{uuid}/plan_periods/` — List resource plan periods (path: uuid)
- `marketplace_resources_pull` POST `/api/marketplace-resources/{uuid}/pull/` — Pull resource data (path: uuid)
- `marketplace_resources_reallocate_limits` POST `/api/marketplace-resources/{uuid}/reallocate_limits/` — Reallocate resource limits (path: uuid | request body)
- `marketplace_resources_release_targets_retrieve` GET `/api/marketplace-resources/{uuid}/release_targets/` — List the releases a resource may move to (path: uuid)
- `marketplace_resources_renew` POST `/api/marketplace-resources/{uuid}/renew/` — Renew a prepaid resource (path: uuid | request body)
- `marketplace_resources_restore` POST `/api/marketplace-resources/{uuid}/restore/` (path: uuid | request body)
- `marketplace_resources_reveal_option_secret` POST `/api/marketplace-resources/{uuid}/reveal_option_secret/` — Reveal the value of a secret option (path: uuid | request body)
- `marketplace_resources_set_downscaled` POST `/api/marketplace-resources/{uuid}/set_downscaled/` — Set downscaled flag for resource (path: uuid | request body)
- `marketplace_resources_set_end_date` POST `/api/marketplace-resources/{uuid}/set_end_date/` — Set end date of the resource (path: uuid | request body)
- `marketplace_resources_set_end_date_by_staff` POST `/api/marketplace-resources/{uuid}/set_end_date_by_staff/` — Set end date of the resource by staff (path: uuid | request body)
- `marketplace_resources_set_option_secret` POST `/api/marketplace-resources/{uuid}/set_option_secret/` — Set the value of a secret option (path: uuid | request body)
- `marketplace_resources_set_paused` POST `/api/marketplace-resources/{uuid}/set_paused/` — Set paused flag for resource (path: uuid | request body)
- `marketplace_resources_set_restrict_member_access` POST `/api/marketplace-resources/{uuid}/set_restrict_member_access/` — Set restrict member access flag (path: uuid | request body)
- `marketplace_resources_set_slug` POST `/api/marketplace-resources/{uuid}/set_slug/` — Set resource slug (path: uuid | request body)
- `marketplace_resources_set_spending_limits` POST `/api/marketplace-resources/{uuid}/set_spending_limits/` — Set resource spending limits (path: uuid | request body)
- `marketplace_resources_switch_plan` POST `/api/marketplace-resources/{uuid}/switch_plan/` — Switch resource plan (path: uuid | request body)
- `marketplace_resources_switch_release` POST `/api/marketplace-resources/{uuid}/switch_release/` — Move a resource to another release (path: uuid | request body)
- `marketplace_resources_team_list` GET `/api/marketplace-resources/{uuid}/team/` — Get resource team (path: uuid | 1 query param)
- `marketplace_resources_team_members_list` GET `/api/marketplace-resources/{uuid}/team_members/` — List team members of a resource (path: uuid | 51 query params)
- `marketplace_resources_terminate` POST `/api/marketplace-resources/{uuid}/terminate/` — Terminate a resource (path: uuid | request body)
- `marketplace_resources_unlink` POST `/api/marketplace-resources/{uuid}/unlink/` — Unlink a resource (staff only) (path: uuid)
- `marketplace_resources_update_limits` POST `/api/marketplace-resources/{uuid}/update_limits/` — Update resource limits (path: uuid | request body)
- `marketplace_resources_update_options` POST `/api/marketplace-resources/{uuid}/update_options/` — Update resource options (path: uuid | request body)
- `marketplace_resources_update_user` POST `/api/marketplace-resources/{uuid}/update_user/` — Update a user's role expiration (path: uuid | request body)

## marketplace-robot-accounts
Module: `waldur_api_client.api.marketplace_robot_accounts`

- `marketplace_robot_accounts_list` GET `/api/marketplace-robot-accounts/` — List robot accounts (15 query params)
- `marketplace_robot_accounts_count` HEAD `/api/marketplace-robot-accounts/` — List robot accounts (14 query params)
- `marketplace_robot_accounts_create` POST `/api/marketplace-robot-accounts/` — Create a robot account (request body)
- `marketplace_robot_accounts_retrieve` GET `/api/marketplace-robot-accounts/{uuid}/` — Retrieve a robot account (path: uuid | 1 query param)
- `marketplace_robot_accounts_update` PUT `/api/marketplace-robot-accounts/{uuid}/` — Update a robot account (path: uuid | request body)
- `marketplace_robot_accounts_partial_update` PATCH `/api/marketplace-robot-accounts/{uuid}/` — Partially update a robot account (path: uuid | request body)
- `marketplace_robot_accounts_destroy` DELETE `/api/marketplace-robot-accounts/{uuid}/` — Delete a robot account (path: uuid)
- `marketplace_robot_accounts_set_state_creating` POST `/api/marketplace-robot-accounts/{uuid}/set_state_creating/` — Set robot account state to creating (path: uuid)
- `marketplace_robot_accounts_set_state_deleted` POST `/api/marketplace-robot-accounts/{uuid}/set_state_deleted/` — Set robot account state to deleted (path: uuid)
- `marketplace_robot_accounts_set_state_erred` POST `/api/marketplace-robot-accounts/{uuid}/set_state_erred/` — Set robot account state to erred (path: uuid | request body)
- `marketplace_robot_accounts_set_state_ok` POST `/api/marketplace-robot-accounts/{uuid}/set_state_ok/` — Set robot account state to OK (path: uuid)
- `marketplace_robot_accounts_set_state_request_deletion` POST `/api/marketplace-robot-accounts/{uuid}/set_state_request_deletion/` — Request deletion of a robot account (path: uuid)

## marketplace-runtime-states
Module: `waldur_api_client.api.marketplace_runtime_states`

- `marketplace_runtime_states_list` GET `/api/marketplace-runtime-states/` — List available runtime states for resources (4 query params)

## marketplace-screenshots
Module: `waldur_api_client.api.marketplace_screenshots`

- `marketplace_screenshots_list` GET `/api/marketplace-screenshots/` (5 query params)
- `marketplace_screenshots_count` HEAD `/api/marketplace-screenshots/` — Get number of items in the collection matching the request parameters (5 query params)
- `marketplace_screenshots_create` POST `/api/marketplace-screenshots/` (request body)
- `marketplace_screenshots_retrieve` GET `/api/marketplace-screenshots/{uuid}/` (path: uuid)
- `marketplace_screenshots_update` PUT `/api/marketplace-screenshots/{uuid}/` (path: uuid | request body)
- `marketplace_screenshots_partial_update` PATCH `/api/marketplace-screenshots/{uuid}/` (path: uuid | request body)
- `marketplace_screenshots_destroy` DELETE `/api/marketplace-screenshots/{uuid}/` (path: uuid)

## marketplace-script-async-dry-run
Module: `waldur_api_client.api.marketplace_script_async_dry_run`

- `marketplace_script_async_dry_run_list` GET `/api/marketplace-script-async-dry-run/` (no params)
- `marketplace_script_async_dry_run_count` HEAD `/api/marketplace-script-async-dry-run/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_script_async_dry_run_retrieve` GET `/api/marketplace-script-async-dry-run/{uuid}/` (path: uuid)

## marketplace-script-dry-run
Module: `waldur_api_client.api.marketplace_script_dry_run`

- `marketplace_script_dry_run_async_run` POST `/api/marketplace-script-dry-run/{uuid}/async_run/` (path: uuid | request body)
- `marketplace_script_dry_run_run` POST `/api/marketplace-script-dry-run/{uuid}/run/` (path: uuid | request body)

## marketplace-script-sync-resource
Module: `waldur_api_client.api.marketplace_script_sync_resource`

- `marketplace_script_sync_resource` POST `/api/marketplace-script-sync-resource/` — This view allows a user to trigger a pull operation for a marketplace script resource.
        The user must be a service consumer and have access to the resource.
        The pull operation is performed asynchronously using Celery. (request body)

## marketplace-sections
Module: `waldur_api_client.api.marketplace_sections`

- `marketplace_sections_list` GET `/api/marketplace-sections/` — List sections (2 query params)
- `marketplace_sections_count` HEAD `/api/marketplace-sections/` — List sections (2 query params)
- `marketplace_sections_create` POST `/api/marketplace-sections/` — Create a section (request body)
- `marketplace_sections_retrieve` GET `/api/marketplace-sections/{key}/` — Retrieve a section (path: key)
- `marketplace_sections_update` PUT `/api/marketplace-sections/{key}/` — Update a section (path: key | request body)
- `marketplace_sections_partial_update` PATCH `/api/marketplace-sections/{key}/` — Partially update a section (path: key | request body)
- `marketplace_sections_destroy` DELETE `/api/marketplace-sections/{key}/` — Delete a section (path: key)

## marketplace-service-provider-accounts
Module: `waldur_api_client.api.marketplace_service_provider_accounts`

- `marketplace_service_provider_accounts_list` GET `/api/marketplace-service-provider-accounts/` — List service provider accounts (15 query params)
- `marketplace_service_provider_accounts_count` HEAD `/api/marketplace-service-provider-accounts/` — List service provider accounts (14 query params)
- `marketplace_service_provider_accounts_retrieve` GET `/api/marketplace-service-provider-accounts/{uuid}/` — Retrieve a service provider account (path: uuid | 1 query param)
- `marketplace_service_provider_accounts_update` PUT `/api/marketplace-service-provider-accounts/{uuid}/` — Update a service provider account (path: uuid | request body)
- `marketplace_service_provider_accounts_partial_update` PATCH `/api/marketplace-service-provider-accounts/{uuid}/` — Update a service provider account (path: uuid | request body)
- `marketplace_service_provider_accounts_destroy` DELETE `/api/marketplace-service-provider-accounts/{uuid}/` — Delete a service provider account (path: uuid)

## marketplace-service-provider-project-groups
Module: `waldur_api_client.api.marketplace_service_provider_project_groups`

- `marketplace_service_provider_project_groups_list` GET `/api/marketplace-service-provider-project-groups/` (14 query params)
- `marketplace_service_provider_project_groups_count` HEAD `/api/marketplace-service-provider-project-groups/` — Get number of items in the collection matching the request parameters (14 query params)
- `marketplace_service_provider_project_groups_create` POST `/api/marketplace-service-provider-project-groups/` — Adopt a POSIX project group with a given GID (request body)
- `marketplace_service_provider_project_groups_adoptable_projects_list` GET `/api/marketplace-service-provider-project-groups/adoptable_projects/` — Projects a group can be adopted for (2 query params)
- `marketplace_service_provider_project_groups_adoptable_projects_count` HEAD `/api/marketplace-service-provider-project-groups/adoptable_projects/` — Projects a group can be adopted for (2 query params)
- `marketplace_service_provider_project_groups_import_groups` POST `/api/marketplace-service-provider-project-groups/import_groups/` — Adopt several POSIX project groups at once (14 query params | request body)
- `marketplace_service_provider_project_groups_retrieve` GET `/api/marketplace-service-provider-project-groups/{uuid}/` (path: uuid)
- `marketplace_service_provider_project_groups_set_gid` POST `/api/marketplace-service-provider-project-groups/{uuid}/set_gid/` — Set the GID of a POSIX project group (path: uuid | request body)

## marketplace-service-providers
Module: `waldur_api_client.api.marketplace_service_providers`

- `marketplace_service_providers_list` GET `/api/marketplace-service-providers/` — List service providers (9 query params)
- `marketplace_service_providers_count` HEAD `/api/marketplace-service-providers/` — List service providers (8 query params)
- `marketplace_service_providers_create` POST `/api/marketplace-service-providers/` — Create a service provider (request body)
- `service_provider_checklists_summary` GET `/api/marketplace-service-providers/{service_provider_uuid}/compliance/checklists_summary/` — Get summary of compliance checklists (path: service_provider_uuid)
- `marketplace_service_providers_compliance_checklists_summary_count` HEAD `/api/marketplace-service-providers/{service_provider_uuid}/compliance/checklists_summary/` — Get number of items in the collection matching the request parameters (path: service_provider_uuid)
- `service_provider_compliance_overview` GET `/api/marketplace-service-providers/{service_provider_uuid}/compliance/compliance_overview/` — Get compliance overview for a service provider (path: service_provider_uuid | 1 query param)
- `marketplace_service_providers_compliance_compliance_overview_count` HEAD `/api/marketplace-service-providers/{service_provider_uuid}/compliance/compliance_overview/` — Get number of items in the collection matching the request parameters (path: service_provider_uuid)
- `service_provider_offering_users_compliance` GET `/api/marketplace-service-providers/{service_provider_uuid}/compliance/offering_users/` — List offering users' compliance status (path: service_provider_uuid | 2 query params)
- `marketplace_service_providers_compliance_offering_users_count` HEAD `/api/marketplace-service-providers/{service_provider_uuid}/compliance/offering_users/` — Get number of items in the collection matching the request parameters (path: service_provider_uuid)
- `marketplace_service_providers_course_accounts_list` GET `/api/marketplace-service-providers/{service_provider_uuid}/course_accounts/` — List course project accounts for a service provider (path: service_provider_uuid | 9 query params)
- `marketplace_service_providers_course_accounts_count` HEAD `/api/marketplace-service-providers/{service_provider_uuid}/course_accounts/` — List course project accounts for a service provider (path: service_provider_uuid | 9 query params)
- `marketplace_service_providers_customer_projects_list` GET `/api/marketplace-service-providers/{service_provider_uuid}/customer_projects/` — List customer projects of a service provider (path: service_provider_uuid | 38 query params)
- `marketplace_service_providers_customer_projects_count` HEAD `/api/marketplace-service-providers/{service_provider_uuid}/customer_projects/` — List customer projects of a service provider (path: service_provider_uuid | 37 query params)
- `marketplace_service_providers_customers_list` GET `/api/marketplace-service-providers/{service_provider_uuid}/customers/` — List customers of a service provider (path: service_provider_uuid | 21 query params)
- `marketplace_service_providers_customers_count` HEAD `/api/marketplace-service-providers/{service_provider_uuid}/customers/` — List customers of a service provider (path: service_provider_uuid | 20 query params)
- `marketplace_service_providers_keys_list` GET `/api/marketplace-service-providers/{service_provider_uuid}/keys/` — List SSH keys of a service provider (path: service_provider_uuid | 13 query params)
- `marketplace_service_providers_keys_count` HEAD `/api/marketplace-service-providers/{service_provider_uuid}/keys/` — List SSH keys of a service provider (path: service_provider_uuid | 12 query params)
- `marketplace_service_providers_offerings_list` GET `/api/marketplace-service-providers/{service_provider_uuid}/offerings/` — List offerings of a service provider (path: service_provider_uuid | 46 query params)
- `marketplace_service_providers_offerings_count` HEAD `/api/marketplace-service-providers/{service_provider_uuid}/offerings/` — List offerings of a service provider (path: service_provider_uuid | 45 query params)
- `marketplace_service_providers_offerings_facets_list` GET `/api/marketplace-service-providers/{service_provider_uuid}/offerings/facets/` — Count the values each filter can still take (path: service_provider_uuid | 48 query params)
- `marketplace_service_providers_offerings_types_list` GET `/api/marketplace-service-providers/{service_provider_uuid}/offerings/types/` — List distinct offering types for a service provider (path: service_provider_uuid | 45 query params)
- `marketplace_service_providers_offerings_types_count` HEAD `/api/marketplace-service-providers/{service_provider_uuid}/offerings/types/` — List distinct offering types for a service provider (path: service_provider_uuid | 45 query params)
- `marketplace_service_providers_project_permissions_list` GET `/api/marketplace-service-providers/{service_provider_uuid}/project_permissions/` — List project permissions of a service provider (path: service_provider_uuid | 20 query params)
- `marketplace_service_providers_project_permissions_count` HEAD `/api/marketplace-service-providers/{service_provider_uuid}/project_permissions/` — List project permissions of a service provider (path: service_provider_uuid | 19 query params)
- `marketplace_service_providers_project_service_accounts_list` GET `/api/marketplace-service-providers/{service_provider_uuid}/project_service_accounts/` — List project service accounts for a service provider (path: service_provider_uuid | 5 query params)
- `marketplace_service_providers_project_service_accounts_count` HEAD `/api/marketplace-service-providers/{service_provider_uuid}/project_service_accounts/` — List project service accounts for a service provider (path: service_provider_uuid | 5 query params)
- `marketplace_service_providers_projects_list` GET `/api/marketplace-service-providers/{service_provider_uuid}/projects/` — List projects of a service provider (path: service_provider_uuid | 37 query params)
- `marketplace_service_providers_projects_count` HEAD `/api/marketplace-service-providers/{service_provider_uuid}/projects/` — List projects of a service provider (path: service_provider_uuid | 36 query params)
- `marketplace_service_providers_user_customers_list` GET `/api/marketplace-service-providers/{service_provider_uuid}/user_customers/` — List customers of a specific user within a service provider's scope (path: service_provider_uuid | 22 query params)
- `marketplace_service_providers_user_customers_count` HEAD `/api/marketplace-service-providers/{service_provider_uuid}/user_customers/` — List customers of a specific user within a service provider's scope (path: service_provider_uuid | 21 query params)
- `marketplace_service_providers_users_list` GET `/api/marketplace-service-providers/{service_provider_uuid}/users/` — List users of a service provider (path: service_provider_uuid | 27 query params)
- `marketplace_service_providers_users_count` HEAD `/api/marketplace-service-providers/{service_provider_uuid}/users/` — List users of a service provider (path: service_provider_uuid | 26 query params)
- `marketplace_service_providers_retrieve` GET `/api/marketplace-service-providers/{uuid}/` — Retrieve a service provider (path: uuid | 1 query param)
- `marketplace_service_providers_update` PUT `/api/marketplace-service-providers/{uuid}/` — Update a service provider (path: uuid | request body)
- `marketplace_service_providers_partial_update` PATCH `/api/marketplace-service-providers/{uuid}/` — Partially update a service provider (path: uuid | request body)
- `marketplace_service_providers_destroy` DELETE `/api/marketplace-service-providers/{uuid}/` — Delete a service provider (path: uuid)
- `marketplace_service_providers_account_options_preview` POST `/api/marketplace-service-providers/{uuid}/account_options_preview/` — Preview a change of the provider's account options (path: uuid | request body)
- `marketplace_service_providers_add_user` POST `/api/marketplace-service-providers/{uuid}/add_user/` — Grant a role to a user (path: uuid | request body)
- `marketplace_service_providers_adopt_provider_accounts` POST `/api/marketplace-service-providers/{uuid}/adopt_provider_accounts/` — Adopt provider-level accounts (path: uuid | request body)
- `service_provider_api_secret_code_retrieve` GET `/api/marketplace-service-providers/{uuid}/api_secret_code/` — Get service provider API secret code (path: uuid)
- `service_provider_api_secret_code_generate` POST `/api/marketplace-service-providers/{uuid}/api_secret_code/` — Generate new service provider API secret code (path: uuid)
- `marketplace_service_providers_delete_user` POST `/api/marketplace-service-providers/{uuid}/delete_user/` — Revoke a role from a user (path: uuid | request body)
- `marketplace_service_providers_generate_site_agent_config` POST `/api/marketplace-service-providers/{uuid}/generate_site_agent_config/` — Generate site agent configuration (path: uuid | request body)
- `marketplace_service_providers_glauth_tree_retrieve` GET `/api/marketplace-service-providers/{uuid}/glauth_tree/` — Get the structured GLAuth tree of the provider's shared accounts (path: uuid)
- `marketplace_service_providers_glauth_users_config_retrieve` GET `/api/marketplace-service-providers/{uuid}/glauth_users_config/` — Get the GLAuth configuration of the provider's shared accounts (path: uuid)
- `marketplace_service_providers_list_users_list` GET `/api/marketplace-service-providers/{uuid}/list_users/` — List users and their roles in a scope (path: uuid | 11 query params)
- `marketplace_service_providers_list_users_count` HEAD `/api/marketplace-service-providers/{uuid}/list_users/` — List users and their roles in a scope (path: uuid | 11 query params)
- `marketplace_service_providers_revenue_list` GET `/api/marketplace-service-providers/{uuid}/revenue/` — Get service provider revenue (path: uuid)
- `marketplace_service_providers_robot_account_customers_list` GET `/api/marketplace-service-providers/{uuid}/robot_account_customers/` — List customers with robot accounts (path: uuid | 1 query param)
- `marketplace_service_providers_robot_account_projects_list` GET `/api/marketplace-service-providers/{uuid}/robot_account_projects/` — List projects with robot accounts (path: uuid | 1 query param)
- `marketplace_service_providers_set_offerings_username` POST `/api/marketplace-service-providers/{uuid}/set_offerings_username/` — Set offering username for a user (path: uuid | request body)
- `marketplace_service_providers_site_agent_config_list` GET `/api/marketplace-service-providers/{uuid}/site_agent_config/` — Site agent configuration of the service provider's offerings (path: uuid | 3 query params)
- `marketplace_service_providers_site_agent_config_secrets` POST `/api/marketplace-service-providers/{uuid}/site_agent_config_secrets/` — List the secrets of a generated site agent configuration (path: uuid | 8 query params | request body)
- `marketplace_service_providers_stat_retrieve` GET `/api/marketplace-service-providers/{uuid}/stat/` — Get service provider statistics (path: uuid)
- `marketplace_service_providers_update_user` POST `/api/marketplace-service-providers/{uuid}/update_user/` — Update a user's role expiration (path: uuid | request body)
- `marketplace_service_providers_username_conflicts_list` GET `/api/marketplace-service-providers/{uuid}/username_conflicts/` — Report username conflicts before adopting provider accounts (path: uuid | 8 query params)

## marketplace-site-agent-connection-stats
Module: `waldur_api_client.api.marketplace_site_agent_connection_stats`

- `marketplace_site_agent_connection_stats_retrieve` GET `/api/marketplace-site-agent-connection-stats/` — Get agent connection statistics (no params)

## marketplace-site-agent-delivery-health
Module: `waldur_api_client.api.marketplace_site_agent_delivery_health`

- `marketplace_site_agent_delivery_health_list` GET `/api/marketplace-site-agent-delivery-health/` — Site agent delivery health per offering (1 query param)
- `marketplace_site_agent_delivery_health_resources_list` GET `/api/marketplace-site-agent-delivery-health/resources/` — Resources a site agent did not carry out a request for (2 query params)

## marketplace-site-agent-identities
Module: `waldur_api_client.api.marketplace_site_agent_identities`

- `marketplace_site_agent_identities_list` GET `/api/marketplace-site-agent-identities/` (5 query params)
- `marketplace_site_agent_identities_count` HEAD `/api/marketplace-site-agent-identities/` — Get number of items in the collection matching the request parameters (5 query params)
- `marketplace_site_agent_identities_create` POST `/api/marketplace-site-agent-identities/` (request body)
- `marketplace_site_agent_identities_cleanup_orphaned` POST `/api/marketplace-site-agent-identities/cleanup_orphaned/` — Remove agent identities that have no active services (request body)
- `marketplace_site_agent_identities_retrieve` GET `/api/marketplace-site-agent-identities/{uuid}/` (path: uuid)
- `marketplace_site_agent_identities_update` PUT `/api/marketplace-site-agent-identities/{uuid}/` (path: uuid | request body)
- `marketplace_site_agent_identities_destroy` DELETE `/api/marketplace-site-agent-identities/{uuid}/` (path: uuid)
- `marketplace_site_agent_identities_configuration_status_list` GET `/api/marketplace-site-agent-identities/{uuid}/configuration_status/` — Configuration versions the agent's processes run (path: uuid)
- `marketplace_site_agent_identities_register_event_subscription` POST `/api/marketplace-site-agent-identities/{uuid}/register_event_subscription/` — DEPRECATED: use register_queue instead, which creates a single unified consumer queue (path: uuid | request body)
- `marketplace_site_agent_identities_register_queue` POST `/api/marketplace-site-agent-identities/{uuid}/register_queue/` — Register a unified event-consumer queue for this agent identity (path: uuid | request body)
- `marketplace_site_agent_identities_register_service` POST `/api/marketplace-site-agent-identities/{uuid}/register_service/` — Register a new processor or get the existing one for the agent service (path: uuid | request body)
- `marketplace_site_agent_identities_report_configuration` POST `/api/marketplace-site-agent-identities/{uuid}/report_configuration/` — Report the configuration version an agent process loaded (path: uuid | request body)

## marketplace-site-agent-logs
Module: `waldur_api_client.api.marketplace_site_agent_logs`

- `marketplace_site_agent_logs_list` GET `/api/marketplace-site-agent-logs/` (5 query params)
- `marketplace_site_agent_logs_count` HEAD `/api/marketplace-site-agent-logs/` — Get number of items in the collection matching the request parameters (5 query params)
- `marketplace_site_agent_logs_create` POST `/api/marketplace-site-agent-logs/` — Push site agent logs (5 query params | request body)

## marketplace-site-agent-plugins
Module: `waldur_api_client.api.marketplace_site_agent_plugins`

- `marketplace_site_agent_plugins_list` GET `/api/marketplace-site-agent-plugins/` — List site agent plugins (1 query param)

## marketplace-site-agent-processors
Module: `waldur_api_client.api.marketplace_site_agent_processors`

- `marketplace_site_agent_processors_list` GET `/api/marketplace-site-agent-processors/` (6 query params)
- `marketplace_site_agent_processors_count` HEAD `/api/marketplace-site-agent-processors/` — Get number of items in the collection matching the request parameters (6 query params)
- `marketplace_site_agent_processors_retrieve` GET `/api/marketplace-site-agent-processors/{uuid}/` (path: uuid)
- `marketplace_site_agent_processors_destroy` DELETE `/api/marketplace-site-agent-processors/{uuid}/` (path: uuid)

## marketplace-site-agent-services
Module: `waldur_api_client.api.marketplace_site_agent_services`

- `marketplace_site_agent_services_list` GET `/api/marketplace-site-agent-services/` (6 query params)
- `marketplace_site_agent_services_count` HEAD `/api/marketplace-site-agent-services/` — Get number of items in the collection matching the request parameters (6 query params)
- `marketplace_site_agent_services_cleanup_stale` POST `/api/marketplace-site-agent-services/cleanup_stale/` — Remove agent services that have been inactive for a specified time (request body)
- `marketplace_site_agent_services_retrieve` GET `/api/marketplace-site-agent-services/{uuid}/` (path: uuid)
- `marketplace_site_agent_services_destroy` DELETE `/api/marketplace-site-agent-services/{uuid}/` (path: uuid)
- `marketplace_site_agent_services_register_processor` POST `/api/marketplace-site-agent-services/{uuid}/register_processor/` — Register a new processor for the agent service (path: uuid | request body)
- `marketplace_site_agent_services_set_statistics` POST `/api/marketplace-site-agent-services/{uuid}/set_statistics/` — Update statistics for the agent service (path: uuid | request body)

## marketplace-site-agent-stats
Module: `waldur_api_client.api.marketplace_site_agent_stats`

- `marketplace_site_agent_stats_retrieve` GET `/api/marketplace-site-agent-stats/` — Get aggregated statistics about agent identities, services, and processors (no params)

## marketplace-site-agent-task-stats
Module: `waldur_api_client.api.marketplace_site_agent_task_stats`

- `marketplace_site_agent_task_stats_retrieve` GET `/api/marketplace-site-agent-task-stats/` — Get Celery task status for agent-related tasks (no params)

## marketplace-slurm-periodic-usage-policies
Module: `waldur_api_client.api.marketplace_slurm_periodic_usage_policies`

- `marketplace_slurm_periodic_usage_policies_list` GET `/api/marketplace-slurm-periodic-usage-policies/` (2 query params)
- `marketplace_slurm_periodic_usage_policies_count` HEAD `/api/marketplace-slurm-periodic-usage-policies/` — Get number of items in the collection matching the request parameters (2 query params)
- `marketplace_slurm_periodic_usage_policies_create` POST `/api/marketplace-slurm-periodic-usage-policies/` (request body)
- `marketplace_slurm_periodic_usage_policies_actions_retrieve` GET `/api/marketplace-slurm-periodic-usage-policies/actions/` (no params)
- `marketplace_slurm_periodic_usage_policies_actions_count` HEAD `/api/marketplace-slurm-periodic-usage-policies/actions/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_slurm_periodic_usage_policies_preview_impact` POST `/api/marketplace-slurm-periodic-usage-policies/preview_impact/` — Preview policy impact without saving (request body)
- `marketplace_slurm_periodic_usage_policies_retrieve` GET `/api/marketplace-slurm-periodic-usage-policies/{uuid}/` (path: uuid)
- `marketplace_slurm_periodic_usage_policies_update` PUT `/api/marketplace-slurm-periodic-usage-policies/{uuid}/` (path: uuid | request body)
- `marketplace_slurm_periodic_usage_policies_partial_update` PATCH `/api/marketplace-slurm-periodic-usage-policies/{uuid}/` (path: uuid | request body)
- `marketplace_slurm_periodic_usage_policies_destroy` DELETE `/api/marketplace-slurm-periodic-usage-policies/{uuid}/` (path: uuid)
- `marketplace_slurm_periodic_usage_policies_command_history_list` GET `/api/marketplace-slurm-periodic-usage-policies/{uuid}/command-history/` — List command history for this policy (path: uuid | 2 query params)
- `marketplace_slurm_periodic_usage_policies_dry_run` POST `/api/marketplace-slurm-periodic-usage-policies/{uuid}/dry-run/` — Staff-only (path: uuid | request body)
- `marketplace_slurm_periodic_usage_policies_evaluate` POST `/api/marketplace-slurm-periodic-usage-policies/{uuid}/evaluate/` — Staff-only (path: uuid | request body)
- `marketplace_slurm_periodic_usage_policies_evaluation_logs_list` GET `/api/marketplace-slurm-periodic-usage-policies/{uuid}/evaluation-logs/` — List evaluation logs for this policy (path: uuid | 2 query params)
- `marketplace_slurm_periodic_usage_policies_force_period_reset` POST `/api/marketplace-slurm-periodic-usage-policies/{uuid}/force-period-reset/` — Staff-only (path: uuid | request body)
- `marketplace_slurm_periodic_usage_policies_report_command_result` POST `/api/marketplace-slurm-periodic-usage-policies/{uuid}/report-command-result/` — Report command execution result from site agent (path: uuid | request body)

## marketplace-software-catalogs
Module: `waldur_api_client.api.marketplace_software_catalogs`

- `marketplace_software_catalogs_list` GET `/api/marketplace-software-catalogs/` — List software catalogs (9 query params)
- `marketplace_software_catalogs_count` HEAD `/api/marketplace-software-catalogs/` — List software catalogs (9 query params)
- `marketplace_software_catalogs_create` POST `/api/marketplace-software-catalogs/` — Create a software catalog (request body)
- `marketplace_software_catalogs_discover_list` GET `/api/marketplace-software-catalogs/discover/` — Discover available software catalog versions (9 query params)
- `marketplace_software_catalogs_discover_count` HEAD `/api/marketplace-software-catalogs/discover/` — Discover available software catalog versions (9 query params)
- `marketplace_software_catalogs_import_catalog` POST `/api/marketplace-software-catalogs/import_catalog/` — Import a new software catalog (request body)
- `marketplace_software_catalogs_push_catalog` POST `/api/marketplace-software-catalogs/push_catalog/` — Push a software catalog (request body)
- `marketplace_software_catalogs_retrieve` GET `/api/marketplace-software-catalogs/{uuid}/` — Retrieve a software catalog (path: uuid)
- `marketplace_software_catalogs_update` PUT `/api/marketplace-software-catalogs/{uuid}/` — Update a software catalog (path: uuid | request body)
- `marketplace_software_catalogs_partial_update` PATCH `/api/marketplace-software-catalogs/{uuid}/` — Partially update a software catalog (path: uuid | request body)
- `marketplace_software_catalogs_destroy` DELETE `/api/marketplace-software-catalogs/{uuid}/` — Delete a software catalog (path: uuid)
- `marketplace_software_catalogs_cpu_targets_list` GET `/api/marketplace-software-catalogs/{uuid}/cpu_targets/` — List CPU targets for a software catalog (path: uuid)
- `marketplace_software_catalogs_update_catalog` POST `/api/marketplace-software-catalogs/{uuid}/update_catalog/` — Trigger async update for an existing catalog (path: uuid)

## marketplace-software-packages
Module: `waldur_api_client.api.marketplace_software_packages`

- `marketplace_software_packages_list` GET `/api/marketplace-software-packages/` — List software packages (26 query params)
- `marketplace_software_packages_count` HEAD `/api/marketplace-software-packages/` — List software packages (26 query params)
- `marketplace_software_packages_create` POST `/api/marketplace-software-packages/` — Create a software package (request body)
- `marketplace_software_packages_facets_list` GET `/api/marketplace-software-packages/facets/` — Count the values each filter can still take (29 query params)
- `marketplace_software_packages_retrieve` GET `/api/marketplace-software-packages/{uuid}/` — Retrieve a software package (path: uuid)
- `marketplace_software_packages_update` PUT `/api/marketplace-software-packages/{uuid}/` — Update a software package (path: uuid | request body)
- `marketplace_software_packages_partial_update` PATCH `/api/marketplace-software-packages/{uuid}/` — Partially update a software package (path: uuid | request body)
- `marketplace_software_packages_destroy` DELETE `/api/marketplace-software-packages/{uuid}/` — Delete a software package (path: uuid)

## marketplace-software-targets
Module: `waldur_api_client.api.marketplace_software_targets`

- `marketplace_software_targets_list` GET `/api/marketplace-software-targets/` — List software targets (13 query params)
- `marketplace_software_targets_count` HEAD `/api/marketplace-software-targets/` — List software targets (13 query params)
- `marketplace_software_targets_create` POST `/api/marketplace-software-targets/` — Create a software target (no params)
- `marketplace_software_targets_retrieve` GET `/api/marketplace-software-targets/{uuid}/` — Retrieve a software target (path: uuid)
- `marketplace_software_targets_update` PUT `/api/marketplace-software-targets/{uuid}/` — Update a software target (path: uuid)
- `marketplace_software_targets_partial_update` PATCH `/api/marketplace-software-targets/{uuid}/` — Partially update a software target (path: uuid)
- `marketplace_software_targets_destroy` DELETE `/api/marketplace-software-targets/{uuid}/` — Delete a software target (path: uuid)

## marketplace-software-versions
Module: `waldur_api_client.api.marketplace_software_versions`

- `marketplace_software_versions_list` GET `/api/marketplace-software-versions/` — List software versions (18 query params)
- `marketplace_software_versions_count` HEAD `/api/marketplace-software-versions/` — List software versions (18 query params)
- `marketplace_software_versions_create` POST `/api/marketplace-software-versions/` — Create a software version (no params)
- `marketplace_software_versions_resolve` POST `/api/marketplace-software-versions/resolve/` — Resolve software module names against an offering's catalogs (request body)
- `marketplace_software_versions_retrieve` GET `/api/marketplace-software-versions/{uuid}/` — Retrieve a software version (path: uuid)
- `marketplace_software_versions_update` PUT `/api/marketplace-software-versions/{uuid}/` — Update a software version (path: uuid)
- `marketplace_software_versions_partial_update` PATCH `/api/marketplace-software-versions/{uuid}/` — Partially update a software version (path: uuid)
- `marketplace_software_versions_destroy` DELETE `/api/marketplace-software-versions/{uuid}/` — Delete a software version (path: uuid)

## marketplace-stats
Module: `waldur_api_client.api.marketplace_stats`

- `marketplace_stats_aggregated_usage_trends_list` GET `/api/marketplace-stats/aggregated_usage_trends/` — Return aggregated usage trends per month (no params)
- `marketplace_stats_aggregated_usage_trends_count` HEAD `/api/marketplace-stats/aggregated_usage_trends/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_component_usages_list` GET `/api/marketplace-stats/component_usages/` — Return component usages for current month (no params)
- `marketplace_stats_component_usages_count` HEAD `/api/marketplace-stats/component_usages/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_component_usages_per_month_list` GET `/api/marketplace-stats/component_usages_per_month/` — Return component usages per month (no params)
- `marketplace_stats_component_usages_per_month_count` HEAD `/api/marketplace-stats/component_usages_per_month/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_component_usages_per_project_list` GET `/api/marketplace-stats/component_usages_per_project/` — Return component usages per project (no params)
- `marketplace_stats_component_usages_per_project_count` HEAD `/api/marketplace-stats/component_usages_per_project/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_count_active_resources_grouped_by_offering_list` GET `/api/marketplace-stats/count_active_resources_grouped_by_offering/` — Count active resources grouped by offering (no params)
- `marketplace_stats_count_active_resources_grouped_by_offering_count` HEAD `/api/marketplace-stats/count_active_resources_grouped_by_offering/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_count_active_resources_grouped_by_offering_country_list` GET `/api/marketplace-stats/count_active_resources_grouped_by_offering_country/` — Count active resources grouped by offering country (no params)
- `marketplace_stats_count_active_resources_grouped_by_offering_country_count` HEAD `/api/marketplace-stats/count_active_resources_grouped_by_offering_country/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_count_active_resources_grouped_by_organization_group_list` GET `/api/marketplace-stats/count_active_resources_grouped_by_organization_group/` — Count active resources grouped by organization group (no params)
- `marketplace_stats_count_active_resources_grouped_by_organization_group_count` HEAD `/api/marketplace-stats/count_active_resources_grouped_by_organization_group/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_count_projects_grouped_by_provider_and_industry_flag_list` GET `/api/marketplace-stats/count_projects_grouped_by_provider_and_industry_flag/` — Count projects grouped by provider and industry flag (no params)
- `marketplace_stats_count_projects_grouped_by_provider_and_industry_flag_count` HEAD `/api/marketplace-stats/count_projects_grouped_by_provider_and_industry_flag/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_count_projects_grouped_by_provider_and_oecd_list` GET `/api/marketplace-stats/count_projects_grouped_by_provider_and_oecd/` — Count projects grouped by provider and OECD code (no params)
- `marketplace_stats_count_projects_grouped_by_provider_and_oecd_count` HEAD `/api/marketplace-stats/count_projects_grouped_by_provider_and_oecd/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_count_projects_of_service_providers_list` GET `/api/marketplace-stats/count_projects_of_service_providers/` — Count projects of service providers (no params)
- `marketplace_stats_count_projects_of_service_providers_count` HEAD `/api/marketplace-stats/count_projects_of_service_providers/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_count_projects_of_service_providers_grouped_by_oecd_list` GET `/api/marketplace-stats/count_projects_of_service_providers_grouped_by_oecd/` — Count projects of service providers grouped by OECD (no params)
- `marketplace_stats_count_projects_of_service_providers_grouped_by_oecd_count` HEAD `/api/marketplace-stats/count_projects_of_service_providers_grouped_by_oecd/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_count_unique_users_connected_with_active_resources_of_service_provider_list` GET `/api/marketplace-stats/count_unique_users_connected_with_active_resources_of_service_provider/` — Count unique users connected with active resources of service provider (no params)
- `marketplace_stats_count_unique_users_connected_with_active_resources_of_service_provider_count` HEAD `/api/marketplace-stats/count_unique_users_connected_with_active_resources_of_service_provider/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_count_users_of_service_providers_list` GET `/api/marketplace-stats/count_users_of_service_providers/` — Count users of service providers (no params)
- `marketplace_stats_count_users_of_service_providers_count` HEAD `/api/marketplace-stats/count_users_of_service_providers/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_customer_member_count_list` GET `/api/marketplace-stats/customer_member_count/` — Return count of customer members (no params)
- `marketplace_stats_customer_member_count_count` HEAD `/api/marketplace-stats/customer_member_count/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_customer_member_summary_retrieve` GET `/api/marketplace-stats/customer_member_summary/` — Return summary statistics for customer members (no params)
- `marketplace_stats_customer_member_summary_count` HEAD `/api/marketplace-stats/customer_member_summary/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_offering_costs_summary_retrieve` GET `/api/marketplace-stats/offering_costs_summary/` — Return summary statistics for offering costs (no params)
- `marketplace_stats_offering_costs_summary_count` HEAD `/api/marketplace-stats/offering_costs_summary/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_offerings_counter_stats_list` GET `/api/marketplace-stats/offerings_counter_stats/` — Retrieve statistics about the number of offerings, grouped by category and service provider (no params)
- `marketplace_stats_offerings_counter_stats_count` HEAD `/api/marketplace-stats/offerings_counter_stats/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_openstack_instances_list` GET `/api/marketplace-stats/openstack_instances/` — List all OpenStack instances with infrastructure details. (18 query params)
- `marketplace_stats_openstack_instances_count` HEAD `/api/marketplace-stats/openstack_instances/` — List all OpenStack instances with infrastructure details. (18 query params)
- `marketplace_stats_openstack_instances_aggregate_list` GET `/api/marketplace-stats/openstack_instances_aggregate/` — Aggregate OpenStack instances by a dimension. (11 query params)
- `marketplace_stats_openstack_instances_aggregate_count` HEAD `/api/marketplace-stats/openstack_instances_aggregate/` — Aggregate OpenStack instances by a dimension. (11 query params)
- `marketplace_stats_order_stats_retrieve` GET `/api/marketplace-stats/order_stats/` — Return comprehensive order statistics including daily breakdown, state/type aggregations, and summary stats (4 query params)
- `marketplace_stats_order_stats_count` HEAD `/api/marketplace-stats/order_stats/` — Get number of items in the collection matching the request parameters (4 query params)
- `marketplace_stats_organization_project_count_list` GET `/api/marketplace-stats/organization_project_count/` — Return project count per organization (no params)
- `marketplace_stats_organization_project_count_count` HEAD `/api/marketplace-stats/organization_project_count/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_organization_resource_count_list` GET `/api/marketplace-stats/organization_resource_count/` — Return resource count per organization (no params)
- `marketplace_stats_organization_resource_count_count` HEAD `/api/marketplace-stats/organization_resource_count/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_project_classification_summary_retrieve` GET `/api/marketplace-stats/project_classification_summary/` — Return summary statistics for project classification (no params)
- `marketplace_stats_project_classification_summary_count` HEAD `/api/marketplace-stats/project_classification_summary/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_project_creation_trend_list` GET `/api/marketplace-stats/project_creation_trend/` — Return project creation counts grouped by month (no params)
- `marketplace_stats_project_creation_trend_count` HEAD `/api/marketplace-stats/project_creation_trend/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_projects_limits_grouped_by_industry_flag_retrieve` GET `/api/marketplace-stats/projects_limits_grouped_by_industry_flag/` — Group project limits by industry flag (no params)
- `marketplace_stats_projects_limits_grouped_by_industry_flag_count` HEAD `/api/marketplace-stats/projects_limits_grouped_by_industry_flag/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_projects_limits_grouped_by_oecd_retrieve` GET `/api/marketplace-stats/projects_limits_grouped_by_oecd/` — Group project limits by OECD code (no params)
- `marketplace_stats_projects_limits_grouped_by_oecd_count` HEAD `/api/marketplace-stats/projects_limits_grouped_by_oecd/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_projects_usages_grouped_by_industry_flag_retrieve` GET `/api/marketplace-stats/projects_usages_grouped_by_industry_flag/` — Group project usages by industry flag (no params)
- `marketplace_stats_projects_usages_grouped_by_industry_flag_count` HEAD `/api/marketplace-stats/projects_usages_grouped_by_industry_flag/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_projects_usages_grouped_by_oecd_retrieve` GET `/api/marketplace-stats/projects_usages_grouped_by_oecd/` — Group project usages by OECD code (no params)
- `marketplace_stats_projects_usages_grouped_by_oecd_count` HEAD `/api/marketplace-stats/projects_usages_grouped_by_oecd/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_provider_customers_retrieve` GET `/api/marketplace-stats/provider_customers/` — Return customer statistics for a service provider (1 query param)
- `marketplace_stats_provider_customers_count` HEAD `/api/marketplace-stats/provider_customers/` — Get number of items in the collection matching the request parameters (1 query param)
- `marketplace_stats_provider_offerings_retrieve` GET `/api/marketplace-stats/provider_offerings/` — Return offering performance statistics for a service provider (1 query param)
- `marketplace_stats_provider_offerings_count` HEAD `/api/marketplace-stats/provider_offerings/` — Get number of items in the collection matching the request parameters (1 query param)
- `marketplace_stats_provider_resources_retrieve` GET `/api/marketplace-stats/provider_resources/` — Return resource statistics for a service provider (1 query param)
- `marketplace_stats_provider_resources_count` HEAD `/api/marketplace-stats/provider_resources/` — Get number of items in the collection matching the request parameters (1 query param)
- `marketplace_stats_resource_creation_trend_list` GET `/api/marketplace-stats/resource_creation_trend/` — Return resource creation counts grouped by month (no params)
- `marketplace_stats_resource_creation_trend_count` HEAD `/api/marketplace-stats/resource_creation_trend/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_resource_provisioning_stats_list` GET `/api/marketplace-stats/resource_provisioning_stats/` — Get resource provisioning statistics (1 query param)
- `marketplace_stats_resource_provisioning_stats_count` HEAD `/api/marketplace-stats/resource_provisioning_stats/` — Get number of items in the collection matching the request parameters (1 query param)
- `marketplace_stats_resource_usage_by_creator_affiliation_list` GET `/api/marketplace-stats/resource_usage_by_creator_affiliation/` — Return resource usage grouped by creator's affiliation (no params)
- `marketplace_stats_resource_usage_by_creator_affiliation_count` HEAD `/api/marketplace-stats/resource_usage_by_creator_affiliation/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_resource_usage_by_customer_list` GET `/api/marketplace-stats/resource_usage_by_customer/` — Return resource usage statistics grouped by customer (no params)
- `marketplace_stats_resource_usage_by_customer_count` HEAD `/api/marketplace-stats/resource_usage_by_customer/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_resource_usage_by_organization_type_list` GET `/api/marketplace-stats/resource_usage_by_organization_type/` — Return component usages grouped by project members' organization type (no params)
- `marketplace_stats_resource_usage_by_organization_type_count` HEAD `/api/marketplace-stats/resource_usage_by_organization_type/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_resources_geography_summary_retrieve` GET `/api/marketplace-stats/resources_geography_summary/` — Return summary statistics for resource geographic distribution (no params)
- `marketplace_stats_resources_geography_summary_count` HEAD `/api/marketplace-stats/resources_geography_summary/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_resources_limits_list` GET `/api/marketplace-stats/resources_limits/` — Return resources limits per offering (no params)
- `marketplace_stats_resources_limits_count` HEAD `/api/marketplace-stats/resources_limits/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_resources_missing_usage_list` GET `/api/marketplace-stats/resources_missing_usage/` — Return usage-based resources with no usage reported in the specified billing period (2 query params)
- `marketplace_stats_resources_missing_usage_count` HEAD `/api/marketplace-stats/resources_missing_usage/` — Get number of items in the collection matching the request parameters (2 query params)
- `marketplace_stats_top_service_providers_by_resources_list` GET `/api/marketplace-stats/top_service_providers_by_resources/` — Return top service providers by number of active resources (1 query param)
- `marketplace_stats_top_service_providers_by_resources_count` HEAD `/api/marketplace-stats/top_service_providers_by_resources/` — Get number of items in the collection matching the request parameters (1 query param)
- `marketplace_stats_total_cost_of_active_resources_per_offering_list` GET `/api/marketplace-stats/total_cost_of_active_resources_per_offering/` — Total cost of active resources per offering (no params)
- `marketplace_stats_total_cost_of_active_resources_per_offering_count` HEAD `/api/marketplace-stats/total_cost_of_active_resources_per_offering/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_user_affiliation_count_list` GET `/api/marketplace-stats/user_affiliation_count/` — Return user count grouped by affiliation (no params)
- `marketplace_stats_user_affiliation_count_count` HEAD `/api/marketplace-stats/user_affiliation_count/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_user_affiliation_details_list` GET `/api/marketplace-stats/user_affiliation_details/` — Paginated affiliation rows with parsed organization, country, category and identifier fields (5 query params)
- `marketplace_stats_user_affiliation_details_count` HEAD `/api/marketplace-stats/user_affiliation_details/` — Get number of items in the collection matching the request parameters (5 query params)
- `marketplace_stats_user_auth_method_count_list` GET `/api/marketplace-stats/user_auth_method_count/` — Return user count grouped by authentication method (no params)
- `marketplace_stats_user_auth_method_count_count` HEAD `/api/marketplace-stats/user_auth_method_count/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_user_identity_source_count_list` GET `/api/marketplace-stats/user_identity_source_count/` — Return user count grouped by identity source (no params)
- `marketplace_stats_user_identity_source_count_count` HEAD `/api/marketplace-stats/user_identity_source_count/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_user_job_title_count_list` GET `/api/marketplace-stats/user_job_title_count/` — Return user count grouped by job title (no params)
- `marketplace_stats_user_job_title_count_count` HEAD `/api/marketplace-stats/user_job_title_count/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_user_nationality_list` GET `/api/marketplace-stats/user_nationality/` — Return user count per nationality (no params)
- `marketplace_stats_user_nationality_count` HEAD `/api/marketplace-stats/user_nationality/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_user_organization_count_list` GET `/api/marketplace-stats/user_organization_count/` — Return user count grouped by organization (no params)
- `marketplace_stats_user_organization_count_count` HEAD `/api/marketplace-stats/user_organization_count/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_user_organization_type_count_list` GET `/api/marketplace-stats/user_organization_type_count/` — Return user count grouped by organization type (SCHAC URN) (no params)
- `marketplace_stats_user_organization_type_count_count` HEAD `/api/marketplace-stats/user_organization_type_count/` — Get number of items in the collection matching the request parameters (no params)
- `marketplace_stats_user_residence_country_list` GET `/api/marketplace-stats/user_residence_country/` — Return user count per residence country (no params)
- `marketplace_stats_user_residence_country_count` HEAD `/api/marketplace-stats/user_residence_country/` — Get number of items in the collection matching the request parameters (no params)

## marketplace-tags
Module: `waldur_api_client.api.marketplace_tags`

- `marketplace_tags_list` GET `/api/marketplace-tags/` (2 query params)
- `marketplace_tags_count` HEAD `/api/marketplace-tags/` — Get number of items in the collection matching the request parameters (2 query params)
- `marketplace_tags_create` POST `/api/marketplace-tags/` (request body)
- `marketplace_tags_retrieve` GET `/api/marketplace-tags/{uuid}/` (path: uuid)
- `marketplace_tags_update` PUT `/api/marketplace-tags/{uuid}/` (path: uuid | request body)
- `marketplace_tags_partial_update` PATCH `/api/marketplace-tags/{uuid}/` (path: uuid | request body)
- `marketplace_tags_destroy` DELETE `/api/marketplace-tags/{uuid}/` (path: uuid)

## marketplace-user-offering-consents
Module: `waldur_api_client.api.marketplace_user_offering_consents`

- `marketplace_user_offering_consents_list` GET `/api/marketplace-user-offering-consents/` — List user offering consents (8 query params)
- `marketplace_user_offering_consents_count` HEAD `/api/marketplace-user-offering-consents/` — List user offering consents (8 query params)
- `marketplace_user_offering_consents_create` POST `/api/marketplace-user-offering-consents/` — Grant consent to an offering's Terms of Service (request body)
- `marketplace_user_offering_consents_retrieve` GET `/api/marketplace-user-offering-consents/{uuid}/` — Retrieve a user offering consent (path: uuid)
- `marketplace_user_offering_consents_revoke` POST `/api/marketplace-user-offering-consents/{uuid}/revoke/` — Revoke consent to Terms of Service (path: uuid)

## matrix
Module: `waldur_api_client.api.matrix`

- `matrix_credentials_retrieve` GET `/api/matrix/credentials/` — Get Matrix login credentials (no params)
- `matrix_credentials_password` POST `/api/matrix/credentials/password/` — Generate a Matrix password (no params)
- `matrix_credentials_recovery_key` POST `/api/matrix/credentials/recovery-key/` — Show the recovery key of chat encryption (no params)
- `matrix_crypto_escrow` POST `/api/matrix/crypto/escrow/` — Escrow the recovery key of chat encryption (request body)
- `matrix_crypto_lease` POST `/api/matrix/crypto/lease/` — Take the lease to set up or reset chat encryption (request body)
- `matrix_crypto_lease_release` POST `/api/matrix/crypto/lease/release/` — Release the lease to set up or reset chat encryption (request body)
- `matrix_email_settings_retrieve` GET `/api/matrix/email-settings/` — Get own chat email settings (no params)
- `matrix_email_settings_partial_update` PATCH `/api/matrix/email-settings/` — Update own chat email settings (request body)
- `matrix_email_unsubscribe` POST `/api/matrix/email-unsubscribe/` — Unsubscribe from chat mail (1 query param | request body)
- `matrix_exports_list` GET `/api/matrix/exports/` (3 query params)
- `matrix_exports_count` HEAD `/api/matrix/exports/` — Get number of items in the collection matching the request parameters (3 query params)
- `matrix_exports_retrieve` GET `/api/matrix/exports/{uuid}/` (path: uuid)
- `matrix_exports_download_retrieve` GET `/api/matrix/exports/{uuid}/download/{kind}/` — Download a Matrix history export file (path: kind, uuid)
- `matrix_rooms_list` GET `/api/matrix/rooms/` (4 query params)
- `matrix_rooms_count` HEAD `/api/matrix/rooms/` — Get number of items in the collection matching the request parameters (4 query params)
- `matrix_rooms_create` POST `/api/matrix/rooms/` — Create a Matrix room for a project (request body)
- `matrix_rooms_eligible_customers_list` GET `/api/matrix/rooms/eligible_customers/` — List organizations with projects the caller can create a Matrix room for (2 query params)
- `matrix_rooms_eligible_customers_count` HEAD `/api/matrix/rooms/eligible_customers/` — List organizations with projects the caller can create a Matrix room for (2 query params)
- `matrix_rooms_eligible_projects_list` GET `/api/matrix/rooms/eligible_projects/` — List projects the caller can create a Matrix room for (3 query params)
- `matrix_rooms_eligible_projects_count` HEAD `/api/matrix/rooms/eligible_projects/` — List projects the caller can create a Matrix room for (3 query params)
- `matrix_rooms_retrieve` GET `/api/matrix/rooms/{uuid}/` (path: uuid)
- `matrix_rooms_destroy` DELETE `/api/matrix/rooms/{uuid}/` (path: uuid)
- `matrix_rooms_commands_list` GET `/api/matrix/rooms/{uuid}/commands/` — List the bot commands the caller can use in the room (path: uuid | 4 query params)
- `matrix_rooms_disable` POST `/api/matrix/rooms/{uuid}/disable/` — Disable an active chat room (path: uuid | request body)
- `matrix_rooms_export_history` POST `/api/matrix/rooms/{uuid}/export_history/` — Trigger manual history export (path: uuid)
- `matrix_rooms_join` POST `/api/matrix/rooms/{uuid}/join/` — Join a chat room as staff (path: uuid)
- `matrix_rooms_leave` POST `/api/matrix/rooms/{uuid}/leave/` — Leave a chat room as staff (path: uuid)
- `matrix_rooms_members_list` GET `/api/matrix/rooms/{uuid}/members/` — List room members (path: uuid | 4 query params)
- `matrix_rooms_open` POST `/api/matrix/rooms/{uuid}/open/` — Open a chat room's conversation (path: uuid)
- `matrix_rooms_reactivate` POST `/api/matrix/rooms/{uuid}/reactivate/` — Re-enable an archived chat room (path: uuid)
- `matrix_rooms_retry` POST `/api/matrix/rooms/{uuid}/retry/` — Retry a stuck or failed room operation (path: uuid)
- `matrix_rooms_sync_members` POST `/api/matrix/rooms/{uuid}/sync_members/` — Force sync room membership with project members (path: uuid)
- `matrix_session` POST `/api/matrix/session/` — Start a Matrix web chat session (no params)
- `matrix_ticket_drafts_retrieve` GET `/api/matrix/ticket-drafts/{uuid}/` (path: uuid)
- `matrix_ticket_drafts_cancel` POST `/api/matrix/ticket-drafts/{uuid}/cancel/` — Cancel the draft (path: uuid)
- `matrix_ticket_drafts_create_issue` POST `/api/matrix/ticket-drafts/{uuid}/create_issue/` — Create the draft's support ticket (path: uuid | request body)

## media
Module: `waldur_api_client.api.media`

- `media_retrieve` GET `/api/media/{uuid}/` — Get media file (path: uuid)

## metadata
Module: `waldur_api_client.api.metadata`

- `metadata_events_retrieve` GET `/api/metadata/events/` — Get event metadata (no params)
- `metadata_features_retrieve` GET `/api/metadata/features/` — Get feature flag metadata (no params)
- `metadata_permissions_retrieve` GET `/api/metadata/permissions/` — Get permission metadata (no params)
- `metadata_settings_retrieve` GET `/api/metadata/settings/` — Get overridable settings metadata (no params)

## micro-app-settings
Module: `waldur_api_client.api.micro_app_settings`

- `micro_app_settings_list` GET `/api/micro-app-settings/` — Who each deployed micro-app is offered to (no params)
- `micro_app_settings_count` HEAD `/api/micro-app-settings/` — Get number of items in the collection matching the request parameters (no params)
- `micro_app_settings_create` POST `/api/micro-app-settings/` — Who each deployed micro-app is offered to (request body)
- `micro_app_settings_retrieve` GET `/api/micro-app-settings/{uuid}/` — Who each deployed micro-app is offered to (path: uuid)
- `micro_app_settings_update` PUT `/api/micro-app-settings/{uuid}/` — Who each deployed micro-app is offered to (path: uuid | request body)
- `micro_app_settings_partial_update` PATCH `/api/micro-app-settings/{uuid}/` — Who each deployed micro-app is offered to (path: uuid | request body)
- `micro_app_settings_destroy` DELETE `/api/micro-app-settings/{uuid}/` — Who each deployed micro-app is offered to (path: uuid)

## my-assignment-batches
Module: `waldur_api_client.api.my_assignment_batches`

- `my_assignment_batches_list` GET `/api/my-assignment-batches/` — List the authenticated reviewer's assignment batches (1 query param)
- `my_assignment_batches_count` HEAD `/api/my-assignment-batches/` — Get number of items in the collection matching the request parameters (1 query param)
- `my_assignment_batches_retrieve` GET `/api/my-assignment-batches/{uuid}/` — Get details of a specific assignment batch with items (path: uuid)

## my-notifications
Module: `waldur_api_client.api.my_notifications`

- `my_notifications_list` GET `/api/my-notifications/` (6 query params)
- `my_notifications_count` HEAD `/api/my-notifications/` — Get number of items in the collection matching the request parameters (6 query params)
- `my_notifications_mark_all_seen` POST `/api/my-notifications/mark_all_seen/` — Mark every notification as seen (no params)
- `my_notifications_summary_retrieve` GET `/api/my-notifications/summary/` — Count unseen and new notifications (no params)
- `my_notifications_visit` POST `/api/my-notifications/visit/` — Record a visit to the notification list (no params)
- `my_notifications_retrieve` GET `/api/my-notifications/{uuid}/` (path: uuid)
- `my_notifications_mark_seen` POST `/api/my-notifications/{uuid}/mark_seen/` — Mark a notification as seen (path: uuid)

## notification-deliveries
Module: `waldur_api_client.api.notification_deliveries`

- `notification_deliveries_list` GET `/api/notification-deliveries/` (8 query params)
- `notification_deliveries_count` HEAD `/api/notification-deliveries/` — Get number of items in the collection matching the request parameters (8 query params)
- `notification_deliveries_retrieve` GET `/api/notification-deliveries/{uuid}/` (path: uuid)

## notification-messages
Module: `waldur_api_client.api.notification_messages`

- `notification_messages_list` GET `/api/notification-messages/` (4 query params)
- `notification_messages_count` HEAD `/api/notification-messages/` — Get number of items in the collection matching the request parameters (4 query params)
- `notification_messages_create` POST `/api/notification-messages/` (request body)
- `notification_messages_retrieve` GET `/api/notification-messages/{uuid}/` (path: uuid)
- `notification_messages_update` PUT `/api/notification-messages/{uuid}/` (path: uuid | request body)
- `notification_messages_partial_update` PATCH `/api/notification-messages/{uuid}/` (path: uuid | request body)
- `notification_messages_destroy` DELETE `/api/notification-messages/{uuid}/` (path: uuid)
- `notification_messages_disable` POST `/api/notification-messages/{uuid}/disable/` — Disable a notification (path: uuid)
- `notification_messages_enable` POST `/api/notification-messages/{uuid}/enable/` — Enable a notification (path: uuid)

## notification-messages-templates
Module: `waldur_api_client.api.notification_messages_templates`

- `notification_messages_templates_list` GET `/api/notification-messages-templates/` (5 query params)
- `notification_messages_templates_count` HEAD `/api/notification-messages-templates/` — Get number of items in the collection matching the request parameters (5 query params)
- `notification_messages_templates_create` POST `/api/notification-messages-templates/` (request body)
- `notification_messages_templates_retrieve` GET `/api/notification-messages-templates/{uuid}/` (path: uuid)
- `notification_messages_templates_update` PUT `/api/notification-messages-templates/{uuid}/` (path: uuid | request body)
- `notification_messages_templates_partial_update` PATCH `/api/notification-messages-templates/{uuid}/` (path: uuid | request body)
- `notification_messages_templates_destroy` DELETE `/api/notification-messages-templates/{uuid}/` (path: uuid)
- `notification_messages_templates_override` POST `/api/notification-messages-templates/{uuid}/override/` — Override notification template content (path: uuid | request body)

## oauth
Module: `waldur_api_client.api.oauth`

- `oauth_consent_retrieve` GET `/api/oauth/consent/` — Describe the client asking for access, for the consent page (8 query params)
- `oauth_consent` POST `/api/oauth/consent/` — Record the user's decision and return where to send the browser (request body)

## oauth-connected-apps
Module: `waldur_api_client.api.oauth_connected_apps`

- `oauth_connected_apps_list` GET `/api/oauth-connected-apps/` (no params)
- `oauth_connected_apps_count` HEAD `/api/oauth-connected-apps/` — Get number of items in the collection matching the request parameters (no params)
- `oauth_connected_apps_retrieve` GET `/api/oauth-connected-apps/{uuid}/` (path: uuid)
- `oauth_connected_apps_destroy` DELETE `/api/oauth-connected-apps/{uuid}/` — Revoke a connected app (path: uuid)

## onboarding
Module: `waldur_api_client.api.onboarding`

- `onboarding_person_identifier_fields_retrieve` GET `/api/onboarding/person-identifier-fields/` — Return person identifier field specification for a specific validation method (1 query param)
- `onboarding_supported_countries_retrieve` GET `/api/onboarding/supported-countries/` — Return list of supported countries for validation (no params)

## onboarding-justifications
Module: `waldur_api_client.api.onboarding_justifications`

- `onboarding_justifications_list` GET `/api/onboarding-justifications/` (5 query params)
- `onboarding_justifications_count` HEAD `/api/onboarding-justifications/` — Get number of items in the collection matching the request parameters (5 query params)
- `onboarding_justifications_create_justification` POST `/api/onboarding-justifications/create_justification/` — Create justification for failed verification (request body)
- `onboarding_justifications_retrieve` GET `/api/onboarding-justifications/{uuid}/` (path: uuid)
- `onboarding_justifications_update` PUT `/api/onboarding-justifications/{uuid}/` (path: uuid | request body)
- `onboarding_justifications_partial_update` PATCH `/api/onboarding-justifications/{uuid}/` (path: uuid | request body)
- `onboarding_justifications_destroy` DELETE `/api/onboarding-justifications/{uuid}/` (path: uuid)
- `onboarding_justifications_approve` POST `/api/onboarding-justifications/{uuid}/approve/` — Approve justification and mark verification as VERIFIED (path: uuid | request body)
- `onboarding_justifications_attach_document` POST `/api/onboarding-justifications/{uuid}/attach_document/` — Attach supporting document to justification (path: uuid | request body)
- `onboarding_justifications_reject` POST `/api/onboarding-justifications/{uuid}/reject/` — Reject justification and mark verification as FAILED (path: uuid | request body)

## onboarding-question-metadata
Module: `waldur_api_client.api.onboarding_question_metadata`

- `onboarding_question_metadata_list` GET `/api/onboarding-question-metadata/` (5 query params)
- `onboarding_question_metadata_count` HEAD `/api/onboarding-question-metadata/` — Get number of items in the collection matching the request parameters (5 query params)
- `onboarding_question_metadata_create` POST `/api/onboarding-question-metadata/` (request body)
- `onboarding_question_metadata_retrieve` GET `/api/onboarding-question-metadata/{uuid}/` (path: uuid)
- `onboarding_question_metadata_update` PUT `/api/onboarding-question-metadata/{uuid}/` (path: uuid | request body)
- `onboarding_question_metadata_partial_update` PATCH `/api/onboarding-question-metadata/{uuid}/` (path: uuid | request body)
- `onboarding_question_metadata_destroy` DELETE `/api/onboarding-question-metadata/{uuid}/` (path: uuid)

## onboarding-verifications
Module: `waldur_api_client.api.onboarding_verifications`

- `onboarding_verifications_list` GET `/api/onboarding-verifications/` (8 query params)
- `onboarding_verifications_count` HEAD `/api/onboarding-verifications/` — Get number of items in the collection matching the request parameters (8 query params)
- `onboarding_verifications_available_checklists_retrieve` GET `/api/onboarding-verifications/available_checklists/` — Get available onboarding checklists (customer and intent) for preview (1 query param)
- `onboarding_verifications_available_checklists_count` HEAD `/api/onboarding-verifications/available_checklists/` — Get number of items in the collection matching the request parameters (1 query param)
- `onboarding_verifications_start_verification` POST `/api/onboarding-verifications/start_verification/` — Start company validation process by creating a verification record (request body)
- `onboarding_verifications_retrieve` GET `/api/onboarding-verifications/{uuid}/` (path: uuid)
- `onboarding_verifications_update` PUT `/api/onboarding-verifications/{uuid}/` (path: uuid | request body)
- `onboarding_verifications_partial_update` PATCH `/api/onboarding-verifications/{uuid}/` (path: uuid | request body)
- `onboarding_verifications_destroy` DELETE `/api/onboarding-verifications/{uuid}/` (path: uuid)
- `onboarding_verifications_checklist_retrieve` GET `/api/onboarding-verifications/{uuid}/checklist/` — Get checklist with questions and existing answers (path: uuid | 2 query params)
- `onboarding_verifications_completion_status_retrieve` GET `/api/onboarding-verifications/{uuid}/completion_status/` — Get checklist completion status (path: uuid | 1 query param)
- `onboarding_verifications_create_customer` POST `/api/onboarding-verifications/{uuid}/create_customer/` — Create customer from successful verification (path: uuid)
- `onboarding_verifications_run_validation` POST `/api/onboarding-verifications/{uuid}/run_validation/` — Run automatic validation using the required fields provided during verification creation (path: uuid | request body)
- `onboarding_verifications_submit_answers` POST `/api/onboarding-verifications/{uuid}/submit_answers/` — Submit answers to checklist questions (path: uuid | request body)
- `onboarding_verifications_upload_answer_file` POST `/api/onboarding-verifications/{uuid}/upload_answer_file/` — Upload one file for a FILE or MULTIPLE_FILES question, apart from the answers (path: uuid | request body)

## openportal
Module: `waldur_api_client.api.openportal`

- `openportal_access_for_email_list` GET `/api/openportal/access_for_email/` (1 query param)
- `openportal_offering_mapping_retrieve` GET `/api/openportal/offering_mapping/` — Map OpenPortal destination strings to Waldur Offering objects (1 query param)
- `openportal_project_email_policy_retrieve` GET `/api/openportal/project_email_policy/{project_uuid}/` — Return the allowed_domains list for a project derived from its AwardDetails (path: project_uuid)
- `openportal_project_mapping_retrieve` GET `/api/openportal/project_mapping/` — Map OpenPortal ProjectIdentifier strings to Waldur Project objects (1 query param)
- `openportal_user_mapping_retrieve` GET `/api/openportal/user_mapping/` — Map OpenPortal UserIdentifier strings (or email addresses) to Waldur User objects (1 query param)

## openportal-accounting-summary
Module: `waldur_api_client.api.openportal_accounting_summary`

- `openportal_accounting_summary_list` GET `/api/openportal-accounting-summary/` (3 query params)
- `openportal_accounting_summary_count` HEAD `/api/openportal-accounting-summary/` — Get number of items in the collection matching the request parameters (3 query params)
- `openportal_accounting_summary_retrieve` GET `/api/openportal-accounting-summary/{uuid}/` (path: uuid)

## openportal-allocation-user-usage
Module: `waldur_api_client.api.openportal_allocation_user_usage`

- `openportal_allocation_user_usage_list` GET `/api/openportal-allocation-user-usage/` (6 query params)
- `openportal_allocation_user_usage_count` HEAD `/api/openportal-allocation-user-usage/` — Get number of items in the collection matching the request parameters (6 query params)
- `openportal_allocation_user_usage_retrieve` GET `/api/openportal-allocation-user-usage/{id}/` (path: id)

## openportal-allocations
Module: `waldur_api_client.api.openportal_allocations`

- `openportal_allocations_list` GET `/api/openportal-allocations/` (19 query params)
- `openportal_allocations_count` HEAD `/api/openportal-allocations/` — Get number of items in the collection matching the request parameters (18 query params)
- `openportal_allocations_create` POST `/api/openportal-allocations/` (request body)
- `openportal_allocations_retrieve` GET `/api/openportal-allocations/{uuid}/` (path: uuid | 1 query param)
- `openportal_allocations_update` PUT `/api/openportal-allocations/{uuid}/` (path: uuid | request body)
- `openportal_allocations_partial_update` PATCH `/api/openportal-allocations/{uuid}/` (path: uuid | request body)
- `openportal_allocations_destroy` DELETE `/api/openportal-allocations/{uuid}/` (path: uuid)
- `openportal_allocations_pull` POST `/api/openportal-allocations/{uuid}/pull/` — Synchronize resource state (path: uuid)
- `openportal_allocations_set_erred` POST `/api/openportal-allocations/{uuid}/set_erred/` — Mark resource as ERRED (path: uuid | request body)
- `openportal_allocations_set_limits` POST `/api/openportal-allocations/{uuid}/set_limits/` — Set limits for allocation (path: uuid | request body)
- `openportal_allocations_set_ok` POST `/api/openportal-allocations/{uuid}/set_ok/` — Mark resource as OK (path: uuid)
- `openportal_allocations_unlink` POST `/api/openportal-allocations/{uuid}/unlink/` — Unlink resource (path: uuid)

## openportal-associations
Module: `waldur_api_client.api.openportal_associations`

- `openportal_associations_list` GET `/api/openportal-associations/` (2 query params)
- `openportal_associations_count` HEAD `/api/openportal-associations/` — Get number of items in the collection matching the request parameters (2 query params)
- `openportal_associations_retrieve` GET `/api/openportal-associations/{uuid}/` (path: uuid)

## openportal-managed-project-audit
Module: `waldur_api_client.api.openportal_managed_project_audit`

- `openportal_managed_project_audit_list` GET `/api/openportal-managed-project-audit/` (7 query params)
- `openportal_managed_project_audit_count` HEAD `/api/openportal-managed-project-audit/` — Get number of items in the collection matching the request parameters (7 query params)
- `openportal_managed_project_audit_retrieve` GET `/api/openportal-managed-project-audit/{id}/` (path: id)

## openportal-managed-projects
Module: `waldur_api_client.api.openportal_managed_projects`

- `openportal_managed_projects_list` GET `/api/openportal-managed-projects/` — List all managed projects (10 query params)
- `openportal_managed_projects_count` HEAD `/api/openportal-managed-projects/` — Get number of items in the collection matching the request parameters (10 query params)
- `openportal_managed_projects_retrieve_get` GET `/api/openportal-managed-projects/{identifier}/{destination}/` — Retrieve a managed project (path: destination, identifier)
- `openportal_managed_projects_retrieve_head` HEAD `/api/openportal-managed-projects/{identifier}/{destination}/` — Get number of items in the collection matching the request parameters (path: destination, identifier)
- `openportal_managed_projects_add_note` POST `/api/openportal-managed-projects/{identifier}/{destination}/add-note/` — Append a note to the managed project (path: destination, identifier | request body)
- `openportal_managed_projects_approve` POST `/api/openportal-managed-projects/{identifier}/{destination}/approve/` — Approve managed project request (path: destination, identifier | request body)
- `openportal_managed_projects_attach` POST `/api/openportal-managed-projects/{identifier}/{destination}/attach/` — Attach a project to this managed project (path: destination, identifier | request body)
- `openportal_managed_projects_delete_destroy` DELETE `/api/openportal-managed-projects/{identifier}/{destination}/delete/` — Delete ManagedProject object (path: destination, identifier)
- `openportal_managed_projects_detach` POST `/api/openportal-managed-projects/{identifier}/{destination}/detach/` — Detach the project from this managed project (path: destination, identifier)
- `openportal_managed_projects_reject` POST `/api/openportal-managed-projects/{identifier}/{destination}/reject/` — Reject managed project request (path: destination, identifier | request body)

## openportal-project-storage-reports
Module: `waldur_api_client.api.openportal_project_storage_reports`

- `openportal_project_storage_reports_list` GET `/api/openportal-project-storage-reports/` (5 query params)
- `openportal_project_storage_reports_count` HEAD `/api/openportal-project-storage-reports/` — Get number of items in the collection matching the request parameters (5 query params)
- `openportal_project_storage_reports_retrieve` GET `/api/openportal-project-storage-reports/{id}/` (path: id)

## openportal-project-template
Module: `waldur_api_client.api.openportal_project_template`

- `openportal_project_template_list` GET `/api/openportal-project-template/` (3 query params)
- `openportal_project_template_count` HEAD `/api/openportal-project-template/` — Get number of items in the collection matching the request parameters (3 query params)
- `openportal_project_template_create` POST `/api/openportal-project-template/` — Create ProjectTemplate object (request body)
- `openportal_project_template_retrieve` GET `/api/openportal-project-template/{uuid}/` (path: uuid)
- `openportal_project_template_update` PUT `/api/openportal-project-template/{uuid}/` — Update ProjectTemplate object (full update) (path: uuid | request body)
- `openportal_project_template_partial_update` PATCH `/api/openportal-project-template/{uuid}/` — Partially update ProjectTemplate object (path: uuid | request body)
- `openportal_project_template_destroy` DELETE `/api/openportal-project-template/{uuid}/` (path: uuid)
- `openportal_project_template_delete_destroy` DELETE `/api/openportal-project-template/{uuid}/delete/` — Delete ProjectTemplate object (path: uuid)

## openportal-project-usage-reports
Module: `waldur_api_client.api.openportal_project_usage_reports`

- `openportal_project_usage_reports_list` GET `/api/openportal-project-usage-reports/` (6 query params)
- `openportal_project_usage_reports_count` HEAD `/api/openportal-project-usage-reports/` — Get number of items in the collection matching the request parameters (6 query params)
- `openportal_project_usage_reports_retrieve` GET `/api/openportal-project-usage-reports/{id}/` (path: id)

## openportal-projectinfo
Module: `waldur_api_client.api.openportal_projectinfo`

- `openportal_projectinfo_list` GET `/api/openportal-projectinfo/` (2 query params)
- `openportal_projectinfo_count` HEAD `/api/openportal-projectinfo/` — Get number of items in the collection matching the request parameters (2 query params)
- `openportal_projectinfo_create` POST `/api/openportal-projectinfo/` (request body)
- `openportal_projectinfo_retrieve` GET `/api/openportal-projectinfo/{project}/` (path: project)
- `openportal_projectinfo_update` PUT `/api/openportal-projectinfo/{project}/` (path: project | request body)
- `openportal_projectinfo_partial_update` PATCH `/api/openportal-projectinfo/{project}/` (path: project | request body)
- `openportal_projectinfo_destroy` DELETE `/api/openportal-projectinfo/{project}/` (path: project)
- `openportal_projectinfo_set_allowed_destinations_update` PUT `/api/openportal-projectinfo/{project}/set_allowed_destinations/` — Set allowed destinations for project (path: project | request body)
- `openportal_projectinfo_set_shortname_update` PUT `/api/openportal-projectinfo/{project}/set_shortname/` — Set shortname for project (path: project | request body)

## openportal-remote-allocations
Module: `waldur_api_client.api.openportal_remote_allocations`

- `openportal_remote_allocations_list` GET `/api/openportal-remote-allocations/` (19 query params)
- `openportal_remote_allocations_count` HEAD `/api/openportal-remote-allocations/` — Get number of items in the collection matching the request parameters (18 query params)
- `openportal_remote_allocations_create` POST `/api/openportal-remote-allocations/` (request body)
- `openportal_remote_allocations_retrieve` GET `/api/openportal-remote-allocations/{uuid}/` (path: uuid | 1 query param)
- `openportal_remote_allocations_update` PUT `/api/openportal-remote-allocations/{uuid}/` (path: uuid | request body)
- `openportal_remote_allocations_partial_update` PATCH `/api/openportal-remote-allocations/{uuid}/` (path: uuid | request body)
- `openportal_remote_allocations_destroy` DELETE `/api/openportal-remote-allocations/{uuid}/` (path: uuid)
- `openportal_remote_allocations_pull` POST `/api/openportal-remote-allocations/{uuid}/pull/` — Synchronize resource state (path: uuid)
- `openportal_remote_allocations_set_erred` POST `/api/openportal-remote-allocations/{uuid}/set_erred/` — Mark resource as ERRED (path: uuid | request body)
- `openportal_remote_allocations_set_limits` POST `/api/openportal-remote-allocations/{uuid}/set_limits/` — Set limits for allocation (path: uuid | request body)
- `openportal_remote_allocations_set_ok` POST `/api/openportal-remote-allocations/{uuid}/set_ok/` — Mark resource as OK (path: uuid)
- `openportal_remote_allocations_unlink` POST `/api/openportal-remote-allocations/{uuid}/unlink/` — Unlink resource (path: uuid)

## openportal-remote-associations
Module: `waldur_api_client.api.openportal_remote_associations`

- `openportal_remote_associations_list` GET `/api/openportal-remote-associations/` (2 query params)
- `openportal_remote_associations_count` HEAD `/api/openportal-remote-associations/` — Get number of items in the collection matching the request parameters (2 query params)
- `openportal_remote_associations_retrieve` GET `/api/openportal-remote-associations/{uuid}/` (path: uuid)

## openportal-remote-project-allocations
Module: `waldur_api_client.api.openportal_remote_project_allocations`

- `openportal_remote_project_allocations_list` GET `/api/openportal-remote-project-allocations/` (3 query params)
- `openportal_remote_project_allocations_count` HEAD `/api/openportal-remote-project-allocations/` — Get number of items in the collection matching the request parameters (3 query params)
- `openportal_remote_project_allocations_retrieve` GET `/api/openportal-remote-project-allocations/{id}/` (path: id)

## openportal-remote-project-audit
Module: `waldur_api_client.api.openportal_remote_project_audit`

- `openportal_remote_project_audit_list` GET `/api/openportal-remote-project-audit/` (7 query params)
- `openportal_remote_project_audit_count` HEAD `/api/openportal-remote-project-audit/` — Get number of items in the collection matching the request parameters (7 query params)
- `openportal_remote_project_audit_retrieve` GET `/api/openportal-remote-project-audit/{id}/` (path: id)

## openportal-remote-projects
Module: `waldur_api_client.api.openportal_remote_projects`

- `openportal_remote_projects_list` GET `/api/openportal-remote-projects/` (9 query params)
- `openportal_remote_projects_count` HEAD `/api/openportal-remote-projects/` — Get number of items in the collection matching the request parameters (9 query params)
- `openportal_remote_projects_retrieve` GET `/api/openportal-remote-projects/{uuid}/` (path: uuid)
- `openportal_remote_projects_add_note` POST `/api/openportal-remote-projects/{uuid}/add-note/` — Add note to remote project (path: uuid | request body)
- `openportal_remote_projects_approve_now` POST `/api/openportal-remote-projects/{uuid}/approve-now/` — Approve remote project now (path: uuid)
- `openportal_remote_projects_hold_indefinitely` POST `/api/openportal-remote-projects/{uuid}/hold-indefinitely/` — Hold remote project indefinitely (path: uuid)
- `openportal_remote_projects_resend_request` POST `/api/openportal-remote-projects/{uuid}/resend-request/` — Resend remote project request (path: uuid)
- `openportal_remote_projects_reset_to_pending` POST `/api/openportal-remote-projects/{uuid}/reset-to-pending/` — Reset remote project to pending (path: uuid)
- `openportal_remote_projects_set_allowed_domains` POST `/api/openportal-remote-projects/{uuid}/set-allowed-domains/` — Set allowed domains for remote project (path: uuid | request body)
- `openportal_remote_projects_set_earliest_approve` POST `/api/openportal-remote-projects/{uuid}/set-earliest-approve/` — Set earliest approve date for remote project (path: uuid | request body)
- `openportal_remote_projects_set_links` POST `/api/openportal-remote-projects/{uuid}/set-links/` — Set links for remote project (path: uuid | request body)
- `openportal_remote_projects_set_membership_control` POST `/api/openportal-remote-projects/{uuid}/set-membership-control/` — Set membership control for remote project (path: uuid | request body)
- `openportal_remote_projects_storage_report_retrieve` GET `/api/openportal-remote-projects/{uuid}/storage-report/` — Storage snapshots of the award over a date range, across every project it has been attached to (path: uuid | 2 query params)
- `openportal_remote_projects_total_usage_retrieve` GET `/api/openportal-remote-projects/{uuid}/total-usage/` — Get total usage for remote project (path: uuid)
- `openportal_remote_projects_usage_report_retrieve` GET `/api/openportal-remote-projects/{uuid}/usage-report/` — Usage of the award over a date range, across every project it has been attached to (path: uuid | 2 query params)

## openportal-unmanaged-projects
Module: `waldur_api_client.api.openportal_unmanaged_projects`

- `openportal_unmanaged_projects_list` GET `/api/openportal-unmanaged-projects/` — List projects (40 query params)
- `openportal_unmanaged_projects_count` HEAD `/api/openportal-unmanaged-projects/` — List projects (39 query params)
- `openportal_unmanaged_projects_create` POST `/api/openportal-unmanaged-projects/` — Create a new project (request body)
- `openportal_unmanaged_projects_checklist_template_retrieve` GET `/api/openportal-unmanaged-projects/checklist-template/` — Get checklist template for creating new objects (1 query param)
- `openportal_unmanaged_projects_checklist_template_count` HEAD `/api/openportal-unmanaged-projects/checklist-template/` — Get number of items in the collection matching the request parameters (1 query param)
- `openportal_unmanaged_projects_retrieve` GET `/api/openportal-unmanaged-projects/{uuid}/` — Retrieve project details (path: uuid | 1 query param)
- `openportal_unmanaged_projects_update` PUT `/api/openportal-unmanaged-projects/{uuid}/` — Update project details (path: uuid | request body)
- `openportal_unmanaged_projects_partial_update` PATCH `/api/openportal-unmanaged-projects/{uuid}/` — Partially update project details (path: uuid | request body)
- `openportal_unmanaged_projects_destroy` DELETE `/api/openportal-unmanaged-projects/{uuid}/` — Delete a project (path: uuid)
- `openportal_unmanaged_projects_add_user` POST `/api/openportal-unmanaged-projects/{uuid}/add_user/` — Grant a role to a user (path: uuid | request body)
- `openportal_unmanaged_projects_checklist_retrieve` GET `/api/openportal-unmanaged-projects/{uuid}/checklist/` — Get checklist with questions and existing answers (path: uuid | 1 query param)
- `openportal_unmanaged_projects_completion_status_retrieve` GET `/api/openportal-unmanaged-projects/{uuid}/completion_status/` — Get checklist completion status (path: uuid)
- `openportal_unmanaged_projects_delete_user` POST `/api/openportal-unmanaged-projects/{uuid}/delete_user/` — Revoke a role from a user (path: uuid | request body)
- `openportal_unmanaged_projects_history_list` GET `/api/openportal-unmanaged-projects/{uuid}/history/` — Get version history (path: uuid | 39 query params)
- `openportal_unmanaged_projects_history_at_retrieve` GET `/api/openportal-unmanaged-projects/{uuid}/history/at/` — Get object state at a specific timestamp (path: uuid | 1 query param)
- `openportal_unmanaged_projects_list_users_list` GET `/api/openportal-unmanaged-projects/{uuid}/list_users/` — List users and their roles in a scope (path: uuid | 11 query params)
- `openportal_unmanaged_projects_list_users_count` HEAD `/api/openportal-unmanaged-projects/{uuid}/list_users/` — List users and their roles in a scope (path: uuid | 11 query params)
- `openportal_unmanaged_projects_move_project` POST `/api/openportal-unmanaged-projects/{uuid}/move_project/` — Move project to another customer (path: uuid | request body)
- `openportal_unmanaged_projects_recover` POST `/api/openportal-unmanaged-projects/{uuid}/recover/` — Recover a soft-deleted project (path: uuid | request body)
- `openportal_unmanaged_projects_set_slug` POST `/api/openportal-unmanaged-projects/{uuid}/set_slug/` — Set project slug (path: uuid | request body)
- `openportal_unmanaged_projects_stats_retrieve` GET `/api/openportal-unmanaged-projects/{uuid}/stats/` — Get project resource usage statistics (path: uuid | 2 query params)
- `openportal_unmanaged_projects_submit_answers` POST `/api/openportal-unmanaged-projects/{uuid}/submit_answers/` — Submit checklist answers (path: uuid | request body)
- `openportal_unmanaged_projects_update_affiliation` POST `/api/openportal-unmanaged-projects/{uuid}/update_affiliation/` — Update affiliation for a project (path: uuid | request body)
- `openportal_unmanaged_projects_update_user` POST `/api/openportal-unmanaged-projects/{uuid}/update_user/` — Update a user's role expiration (path: uuid | request body)
- `openportal_unmanaged_projects_upload_answer_file` POST `/api/openportal-unmanaged-projects/{uuid}/upload_answer_file/` — Upload one file for a FILE or MULTIPLE_FILES question, apart from the answers (path: uuid | request body)

## openportal-userinfo
Module: `waldur_api_client.api.openportal_userinfo`

- `openportal_userinfo_list` GET `/api/openportal-userinfo/` (2 query params)
- `openportal_userinfo_count` HEAD `/api/openportal-userinfo/` — Get number of items in the collection matching the request parameters (2 query params)
- `openportal_userinfo_create` POST `/api/openportal-userinfo/` (request body)
- `openportal_userinfo_me_retrieve` GET `/api/openportal-userinfo/me/` — Retrieve UserInfo for current user (no params)
- `openportal_userinfo_me_count` HEAD `/api/openportal-userinfo/me/` — Get number of items in the collection matching the request parameters (no params)
- `openportal_userinfo_retrieve` GET `/api/openportal-userinfo/{user}/` (path: user)
- `openportal_userinfo_update` PUT `/api/openportal-userinfo/{user}/` (path: user | request body)
- `openportal_userinfo_partial_update` PATCH `/api/openportal-userinfo/{user}/` (path: user | request body)
- `openportal_userinfo_destroy` DELETE `/api/openportal-userinfo/{user}/` (path: user)
- `openportal_userinfo_set_shortname_update` PUT `/api/openportal-userinfo/{user}/set_shortname/` — Set shortname for user (path: user | request body)

## openstack
Module: `waldur_api_client.api.openstack`

- `openstack_discovery_discover_external_networks` POST `/api/openstack/discovery/discover_external_networks/` — Discover available external networks (request body)
- `openstack_discovery_discover_flavors` POST `/api/openstack/discovery/discover_flavors/` — Discover available flavors (request body)
- `openstack_discovery_discover_instance_availability_zones` POST `/api/openstack/discovery/discover_instance_availability_zones/` — Discover available Nova instance availability zones (request body)
- `openstack_discovery_discover_volume_availability_zones` POST `/api/openstack/discovery/discover_volume_availability_zones/` — Discover available Cinder volume availability zones (request body)
- `openstack_discovery_discover_volume_types` POST `/api/openstack/discovery/discover_volume_types/` — Discover available volume types (request body)
- `openstack_discovery_preview_service_attributes` POST `/api/openstack/discovery/preview_service_attributes/` — Build service_attributes and plugin_options from selected values (request body)
- `openstack_discovery_validate_credentials` POST `/api/openstack/discovery/validate_credentials/` — Validate OpenStack credentials without saving them (request body)

## openstack-backups
Module: `waldur_api_client.api.openstack_backups`

- `openstack_backups_list` GET `/api/openstack-backups/` — List backups (22 query params)
- `openstack_backups_count` HEAD `/api/openstack-backups/` — List backups (21 query params)
- `openstack_backups_retrieve` GET `/api/openstack-backups/{uuid}/` — Get backup details (path: uuid | 1 query param)
- `openstack_backups_update` PUT `/api/openstack-backups/{uuid}/` — Update backup (path: uuid | request body)
- `openstack_backups_partial_update` PATCH `/api/openstack-backups/{uuid}/` — Partially update backup (path: uuid | request body)
- `openstack_backups_destroy` DELETE `/api/openstack-backups/{uuid}/` — Delete backup (path: uuid)
- `openstack_backups_pull` POST `/api/openstack-backups/{uuid}/pull/` — Synchronize resource state (path: uuid)
- `openstack_backups_restore` POST `/api/openstack-backups/{uuid}/restore/` — Restore instance from backup (path: uuid | request body)
- `openstack_backups_set_erred` POST `/api/openstack-backups/{uuid}/set_erred/` — Mark resource as ERRED (path: uuid | request body)
- `openstack_backups_set_ok` POST `/api/openstack-backups/{uuid}/set_ok/` — Mark resource as OK (path: uuid)
- `openstack_backups_unlink` POST `/api/openstack-backups/{uuid}/unlink/` — Unlink resource (path: uuid)

## openstack-external-networks
Module: `waldur_api_client.api.openstack_external_networks`

- `openstack_external_networks_list` GET `/api/openstack-external-networks/` — List external networks (5 query params)
- `openstack_external_networks_count` HEAD `/api/openstack-external-networks/` — List external networks (4 query params)
- `openstack_external_networks_retrieve` GET `/api/openstack-external-networks/{uuid}/` — Get external network details (path: uuid | 1 query param)

## openstack-flavors
Module: `waldur_api_client.api.openstack_flavors`

- `openstack_flavors_list` GET `/api/openstack-flavors/` — List flavors (19 query params)
- `openstack_flavors_count` HEAD `/api/openstack-flavors/` — List flavors (18 query params)
- `openstack_flavors_usage_stats_retrieve` GET `/api/openstack-flavors/usage_stats/` — Get flavor usage statistics (no params)
- `openstack_flavors_usage_stats_count` HEAD `/api/openstack-flavors/usage_stats/` — Get flavor usage statistics (no params)
- `openstack_flavors_retrieve` GET `/api/openstack-flavors/{uuid}/` — Get flavor details (path: uuid | 1 query param)

## openstack-floating-ips
Module: `waldur_api_client.api.openstack_floating_ips`

- `openstack_floating_ips_list` GET `/api/openstack-floating-ips/` — List floating IPs (24 query params)
- `openstack_floating_ips_count` HEAD `/api/openstack-floating-ips/` — List floating IPs (23 query params)
- `openstack_floating_ips_retrieve` GET `/api/openstack-floating-ips/{uuid}/` — Get floating IP details (path: uuid | 1 query param)
- `openstack_floating_ips_destroy` DELETE `/api/openstack-floating-ips/{uuid}/` — Delete floating IP (path: uuid)
- `openstack_floating_ips_attach_to_port` POST `/api/openstack-floating-ips/{uuid}/attach_to_port/` — Attach floating IP to a port (path: uuid | request body)
- `openstack_floating_ips_detach_from_port` POST `/api/openstack-floating-ips/{uuid}/detach_from_port/` — Detach floating IP from port (path: uuid)
- `openstack_floating_ips_pull` POST `/api/openstack-floating-ips/{uuid}/pull/` — Synchronize resource state (path: uuid)
- `openstack_floating_ips_set_erred` POST `/api/openstack-floating-ips/{uuid}/set_erred/` — Mark resource as ERRED (path: uuid | request body)
- `openstack_floating_ips_set_ok` POST `/api/openstack-floating-ips/{uuid}/set_ok/` — Mark resource as OK (path: uuid)
- `openstack_floating_ips_unlink` POST `/api/openstack-floating-ips/{uuid}/unlink/` — Unlink resource (path: uuid)
- `openstack_floating_ips_update_description` POST `/api/openstack-floating-ips/{uuid}/update_description/` — Update floating IP description (path: uuid | request body)

## openstack-health-monitors
Module: `waldur_api_client.api.openstack_health_monitors`

- `openstack_health_monitors_list` GET `/api/openstack-health-monitors/` — List health monitors (8 query params)
- `openstack_health_monitors_count` HEAD `/api/openstack-health-monitors/` — List health monitors (7 query params)
- `openstack_health_monitors_create` POST `/api/openstack-health-monitors/` — Create health monitor (request body)
- `openstack_health_monitors_retrieve` GET `/api/openstack-health-monitors/{uuid}/` — Get health monitor details (path: uuid | 1 query param)
- `openstack_health_monitors_update` PUT `/api/openstack-health-monitors/{uuid}/` — Update health monitor (path: uuid | request body)
- `openstack_health_monitors_partial_update` PATCH `/api/openstack-health-monitors/{uuid}/` — Partially update health monitor (path: uuid | request body)
- `openstack_health_monitors_destroy` DELETE `/api/openstack-health-monitors/{uuid}/` — Delete health monitor (path: uuid)
- `openstack_health_monitors_pull` POST `/api/openstack-health-monitors/{uuid}/pull/` — Pull health monitor (path: uuid)

## openstack-hypervisor-inventories
Module: `waldur_api_client.api.openstack_hypervisor_inventories`

- `openstack_hypervisor_inventories_list` GET `/api/openstack-hypervisor-inventories/` (3 query params)
- `openstack_hypervisor_inventories_count` HEAD `/api/openstack-hypervisor-inventories/` — Get number of items in the collection matching the request parameters (3 query params)
- `openstack_hypervisor_inventories_retrieve` GET `/api/openstack-hypervisor-inventories/{uuid}/` (path: uuid)

## openstack-hypervisors
Module: `waldur_api_client.api.openstack_hypervisors`

- `openstack_hypervisors_list` GET `/api/openstack-hypervisors/` (8 query params)
- `openstack_hypervisors_count` HEAD `/api/openstack-hypervisors/` — Get number of items in the collection matching the request parameters (8 query params)
- `openstack_hypervisors_allocation_candidates_retrieve` GET `/api/openstack-hypervisors/allocation_candidates/` — Pre-flight allocation candidates (4 query params)
- `openstack_hypervisors_allocation_candidates_count` HEAD `/api/openstack-hypervisors/allocation_candidates/` — Pre-flight allocation candidates (4 query params)
- `openstack_hypervisors_summary_retrieve` GET `/api/openstack-hypervisors/summary/` — Get hypervisor summary statistics (1 query param)
- `openstack_hypervisors_summary_count` HEAD `/api/openstack-hypervisors/summary/` — Get hypervisor summary statistics (1 query param)
- `openstack_hypervisors_retrieve` GET `/api/openstack-hypervisors/{uuid}/` (path: uuid)

## openstack-images
Module: `waldur_api_client.api.openstack_images`

- `openstack_images_list` GET `/api/openstack-images/` — List images (9 query params)
- `openstack_images_count` HEAD `/api/openstack-images/` — List images (9 query params)
- `openstack_images_usage_stats_retrieve` GET `/api/openstack-images/usage_stats/` — Get image usage statistics (no params)
- `openstack_images_usage_stats_count` HEAD `/api/openstack-images/usage_stats/` — Get image usage statistics (no params)
- `openstack_images_retrieve` GET `/api/openstack-images/{uuid}/` — Get image details (path: uuid)

## openstack-instance-availability-zones
Module: `waldur_api_client.api.openstack_instance_availability_zones`

- `openstack_instance_availability_zones_list` GET `/api/openstack-instance-availability-zones/` — List instance availability zones (6 query params)
- `openstack_instance_availability_zones_count` HEAD `/api/openstack-instance-availability-zones/` — List instance availability zones (6 query params)
- `openstack_instance_availability_zones_retrieve` GET `/api/openstack-instance-availability-zones/{uuid}/` — Get instance availability zone details (path: uuid)

## openstack-instances
Module: `waldur_api_client.api.openstack_instances`

- `openstack_instances_list` GET `/api/openstack-instances/` — List instances (27 query params)
- `openstack_instances_count` HEAD `/api/openstack-instances/` — List instances (26 query params)
- `openstack_instances_retrieve` GET `/api/openstack-instances/{uuid}/` — Get instance details (path: uuid | 1 query param)
- `openstack_instances_update` PUT `/api/openstack-instances/{uuid}/` — Update instance (path: uuid | request body)
- `openstack_instances_partial_update` PATCH `/api/openstack-instances/{uuid}/` — Partially update instance (path: uuid | request body)
- `openstack_instances_backup` POST `/api/openstack-instances/{uuid}/backup/` — Create instance backup (path: uuid | request body)
- `openstack_instances_change_flavor` POST `/api/openstack-instances/{uuid}/change_flavor/` — Change instance flavor (path: uuid | request body)
- `openstack_instances_console_retrieve` GET `/api/openstack-instances/{uuid}/console/` — Get console URL (path: uuid)
- `openstack_instances_console_log_retrieve` GET `/api/openstack-instances/{uuid}/console_log/` — Get console log (path: uuid | 1 query param)
- `openstack_instances_console_log` POST `/api/openstack-instances/{uuid}/console_log/` — Get console log (path: uuid | request body)
- `openstack_instances_diagnose_connectivity` POST `/api/openstack-instances/{uuid}/diagnose_connectivity/` — Diagnose connectivity (path: uuid | request body)
- `openstack_instances_floating_ips_list` GET `/api/openstack-instances/{uuid}/floating_ips/` — List instance floating IPs (path: uuid)
- `openstack_instances_hard_reboot` POST `/api/openstack-instances/{uuid}/hard_reboot/` — Hard reboot instance (path: uuid)
- `openstack_instances_placement_allocations_list` GET `/api/openstack-instances/{uuid}/placement_allocations/` — Get Placement allocations for the instance (path: uuid)
- `openstack_instances_ports_list` GET `/api/openstack-instances/{uuid}/ports/` — List instance ports (path: uuid)
- `openstack_instances_pull` POST `/api/openstack-instances/{uuid}/pull/` — Synchronize resource state (path: uuid)
- `openstack_instances_rescue` POST `/api/openstack-instances/{uuid}/rescue/` — Rescue instance (path: uuid | request body)
- `openstack_instances_restart` POST `/api/openstack-instances/{uuid}/restart/` — Restart instance (path: uuid)
- `openstack_instances_set_erred` POST `/api/openstack-instances/{uuid}/set_erred/` — Mark resource as ERRED (path: uuid | request body)
- `openstack_instances_set_metadata` POST `/api/openstack-instances/{uuid}/set_metadata/` — Set instance metadata (path: uuid | request body)
- `openstack_instances_set_ok` POST `/api/openstack-instances/{uuid}/set_ok/` — Mark resource as OK (path: uuid)
- `openstack_instances_start` POST `/api/openstack-instances/{uuid}/start/` — Start instance (path: uuid)
- `openstack_instances_stop` POST `/api/openstack-instances/{uuid}/stop/` — Stop instance (path: uuid)
- `openstack_instances_unlink` POST `/api/openstack-instances/{uuid}/unlink/` — Unlink resource (path: uuid)
- `openstack_instances_unrescue` POST `/api/openstack-instances/{uuid}/unrescue/` — Unrescue instance (path: uuid)
- `openstack_instances_update_allowed_address_pairs` POST `/api/openstack-instances/{uuid}/update_allowed_address_pairs/` — Update instance allowed address pairs (path: uuid | request body)
- `openstack_instances_update_floating_ips` POST `/api/openstack-instances/{uuid}/update_floating_ips/` — Update instance floating IPs (path: uuid | request body)
- `openstack_instances_update_ports` POST `/api/openstack-instances/{uuid}/update_ports/` — Update instance ports (path: uuid | request body)
- `openstack_instances_update_security_groups` POST `/api/openstack-instances/{uuid}/update_security_groups/` — Update instance security groups (path: uuid | request body)

## openstack-listeners
Module: `waldur_api_client.api.openstack_listeners`

- `openstack_listeners_list` GET `/api/openstack-listeners/` — List listeners (7 query params)
- `openstack_listeners_count` HEAD `/api/openstack-listeners/` — List listeners (6 query params)
- `openstack_listeners_create` POST `/api/openstack-listeners/` — Create listener (request body)
- `openstack_listeners_retrieve` GET `/api/openstack-listeners/{uuid}/` — Get listener details (path: uuid | 1 query param)
- `openstack_listeners_update` PUT `/api/openstack-listeners/{uuid}/` — Update listener (path: uuid | request body)
- `openstack_listeners_partial_update` PATCH `/api/openstack-listeners/{uuid}/` — Partially update listener (path: uuid | request body)
- `openstack_listeners_destroy` DELETE `/api/openstack-listeners/{uuid}/` — Delete listener (path: uuid)
- `openstack_listeners_pull` POST `/api/openstack-listeners/{uuid}/pull/` — Pull listener (path: uuid)

## openstack-loadbalancers
Module: `waldur_api_client.api.openstack_loadbalancers`

- `openstack_loadbalancers_list` GET `/api/openstack-loadbalancers/` — List load balancers (6 query params)
- `openstack_loadbalancers_count` HEAD `/api/openstack-loadbalancers/` — List load balancers (5 query params)
- `openstack_loadbalancers_create` POST `/api/openstack-loadbalancers/` — Create load balancer (request body)
- `openstack_loadbalancers_retrieve` GET `/api/openstack-loadbalancers/{uuid}/` — Get load balancer details (path: uuid | 1 query param)
- `openstack_loadbalancers_update` PUT `/api/openstack-loadbalancers/{uuid}/` — Update load balancer (path: uuid | request body)
- `openstack_loadbalancers_partial_update` PATCH `/api/openstack-loadbalancers/{uuid}/` — Partially update load balancer (path: uuid | request body)
- `openstack_loadbalancers_destroy` DELETE `/api/openstack-loadbalancers/{uuid}/` — Delete load balancer (path: uuid)
- `openstack_loadbalancers_attach_floating_ip` POST `/api/openstack-loadbalancers/{uuid}/attach_floating_ip/` — Attach floating IP to VIP (path: uuid | request body)
- `openstack_loadbalancers_detach_floating_ip` POST `/api/openstack-loadbalancers/{uuid}/detach_floating_ip/` — Detach floating IP from VIP (path: uuid)
- `openstack_loadbalancers_pull` POST `/api/openstack-loadbalancers/{uuid}/pull/` — Pull load balancer (path: uuid)
- `openstack_loadbalancers_set_security_groups` POST `/api/openstack-loadbalancers/{uuid}/set_security_groups/` — Set security groups on VIP port (path: uuid | request body)
- `openstack_loadbalancers_unlink` POST `/api/openstack-loadbalancers/{uuid}/unlink/` — Unlink load balancer (path: uuid)

## openstack-marketplace-tenants
Module: `waldur_api_client.api.openstack_marketplace_tenants`

- `openstack_marketplace_tenants_list` GET `/api/openstack-marketplace-tenants/` (17 query params)
- `openstack_marketplace_tenants_count` HEAD `/api/openstack-marketplace-tenants/` — Get number of items in the collection matching the request parameters (17 query params)
- `openstack_marketplace_tenants_retrieve` GET `/api/openstack-marketplace-tenants/{uuid}/` (path: uuid)
- `openstack_marketplace_tenants_create_image` POST `/api/openstack-marketplace-tenants/{uuid}/create_image/` (path: uuid | request body)
- `openstack_marketplace_tenants_upload_image_data` POST `/api/openstack-marketplace-tenants/{uuid}/upload_image_data/{image_id}/` (path: image_id, uuid | request body)

## openstack-migrations
Module: `waldur_api_client.api.openstack_migrations`

- `openstack_migrations_list` GET `/api/openstack-migrations/` (2 query params)
- `openstack_migrations_count` HEAD `/api/openstack-migrations/` — Get number of items in the collection matching the request parameters (2 query params)
- `openstack_migrations_create` POST `/api/openstack-migrations/` (request body)
- `openstack_migrations_retrieve` GET `/api/openstack-migrations/{uuid}/` (path: uuid)
- `openstack_migrations_destroy` DELETE `/api/openstack-migrations/{uuid}/` (path: uuid)

## openstack-network-rbac-policies
Module: `waldur_api_client.api.openstack_network_rbac_policies`

- `openstack_network_rbac_policies_list` GET `/api/openstack-network-rbac-policies/` — List network RBAC policies (8 query params)
- `openstack_network_rbac_policies_count` HEAD `/api/openstack-network-rbac-policies/` — List network RBAC policies (8 query params)
- `openstack_network_rbac_policies_create` POST `/api/openstack-network-rbac-policies/` — Create RBAC policy (request body)
- `openstack_network_rbac_policies_retrieve` GET `/api/openstack-network-rbac-policies/{uuid}/` — Get network RBAC policy details (path: uuid)
- `openstack_network_rbac_policies_destroy` DELETE `/api/openstack-network-rbac-policies/{uuid}/` — Delete RBAC policy (path: uuid)

## openstack-networks
Module: `waldur_api_client.api.openstack_networks`

- `openstack_networks_list` GET `/api/openstack-networks/` — List networks (24 query params)
- `openstack_networks_count` HEAD `/api/openstack-networks/` — List networks (23 query params)
- `openstack_networks_retrieve` GET `/api/openstack-networks/{uuid}/` — Get network details (path: uuid | 1 query param)
- `openstack_networks_update` PUT `/api/openstack-networks/{uuid}/` — Update network (path: uuid | request body)
- `openstack_networks_partial_update` PATCH `/api/openstack-networks/{uuid}/` — Partially update network (path: uuid | request body)
- `openstack_networks_destroy` DELETE `/api/openstack-networks/{uuid}/` — Delete network (path: uuid)
- `openstack_networks_create_subnet` POST `/api/openstack-networks/{uuid}/create_subnet/` — Create subnet (path: uuid | request body)
- `openstack_networks_pull` POST `/api/openstack-networks/{uuid}/pull/` — Synchronize resource state (path: uuid)
- `openstack_networks_rbac_policy_create` POST `/api/openstack-networks/{uuid}/rbac_policy_create/` — Create RBAC policy (path: uuid | request body)
- `openstack_networks_rbac_policy_delete_destroy` DELETE `/api/openstack-networks/{uuid}/rbac_policy_delete/{rbac_policy_uuid}/` — Delete RBAC policy (path: rbac_policy_uuid, uuid)
- `openstack_networks_set_erred` POST `/api/openstack-networks/{uuid}/set_erred/` — Mark resource as ERRED (path: uuid | request body)
- `openstack_networks_set_mtu` POST `/api/openstack-networks/{uuid}/set_mtu/` — Set network MTU (path: uuid | request body)
- `openstack_networks_set_ok` POST `/api/openstack-networks/{uuid}/set_ok/` — Mark resource as OK (path: uuid)
- `openstack_networks_unlink` POST `/api/openstack-networks/{uuid}/unlink/` — Unlink resource (path: uuid)

## openstack-pool-members
Module: `waldur_api_client.api.openstack_pool_members`

- `openstack_pool_members_list` GET `/api/openstack-pool-members/` — List pool members (8 query params)
- `openstack_pool_members_count` HEAD `/api/openstack-pool-members/` — List pool members (7 query params)
- `openstack_pool_members_create` POST `/api/openstack-pool-members/` — Create pool member (request body)
- `openstack_pool_members_retrieve` GET `/api/openstack-pool-members/{uuid}/` — Get pool member details (path: uuid | 1 query param)
- `openstack_pool_members_update` PUT `/api/openstack-pool-members/{uuid}/` — Update pool member (path: uuid | request body)
- `openstack_pool_members_partial_update` PATCH `/api/openstack-pool-members/{uuid}/` — Partially update pool member (path: uuid | request body)
- `openstack_pool_members_destroy` DELETE `/api/openstack-pool-members/{uuid}/` — Delete pool member (path: uuid)
- `openstack_pool_members_pull` POST `/api/openstack-pool-members/{uuid}/pull/` — Pull pool member (path: uuid)

## openstack-pools
Module: `waldur_api_client.api.openstack_pools`

- `openstack_pools_list` GET `/api/openstack-pools/` — List pools (7 query params)
- `openstack_pools_count` HEAD `/api/openstack-pools/` — List pools (6 query params)
- `openstack_pools_create` POST `/api/openstack-pools/` — Create pool (request body)
- `openstack_pools_retrieve` GET `/api/openstack-pools/{uuid}/` — Get pool details (path: uuid | 1 query param)
- `openstack_pools_update` PUT `/api/openstack-pools/{uuid}/` — Update pool (path: uuid | request body)
- `openstack_pools_partial_update` PATCH `/api/openstack-pools/{uuid}/` — Partially update pool (path: uuid | request body)
- `openstack_pools_destroy` DELETE `/api/openstack-pools/{uuid}/` — Delete pool (path: uuid)
- `openstack_pools_pull` POST `/api/openstack-pools/{uuid}/pull/` — Pull pool (path: uuid)

## openstack-ports
Module: `waldur_api_client.api.openstack_ports`

- `openstack_ports_list` GET `/api/openstack-ports/` — List ports (18 query params)
- `openstack_ports_count` HEAD `/api/openstack-ports/` — List ports (17 query params)
- `openstack_ports_create` POST `/api/openstack-ports/` — Create port (request body)
- `openstack_ports_retrieve` GET `/api/openstack-ports/{uuid}/` — Get port details (path: uuid | 1 query param)
- `openstack_ports_update` PUT `/api/openstack-ports/{uuid}/` — Update port (path: uuid | request body)
- `openstack_ports_partial_update` PATCH `/api/openstack-ports/{uuid}/` — Partially update port (path: uuid | request body)
- `openstack_ports_destroy` DELETE `/api/openstack-ports/{uuid}/` — Delete port (path: uuid)
- `openstack_ports_disable_port` POST `/api/openstack-ports/{uuid}/disable_port/` — Disable port (path: uuid)
- `openstack_ports_disable_port_security` POST `/api/openstack-ports/{uuid}/disable_port_security/` — Disable port security (path: uuid)
- `openstack_ports_enable_port` POST `/api/openstack-ports/{uuid}/enable_port/` — Enable port (path: uuid)
- `openstack_ports_enable_port_security` POST `/api/openstack-ports/{uuid}/enable_port_security/` — Enable port security (path: uuid)
- `openstack_ports_pull` POST `/api/openstack-ports/{uuid}/pull/` — Synchronize resource state (path: uuid)
- `openstack_ports_set_allowed_address_pairs` POST `/api/openstack-ports/{uuid}/set_allowed_address_pairs/` — Set allowed address pairs (path: uuid | request body)
- `openstack_ports_set_erred` POST `/api/openstack-ports/{uuid}/set_erred/` — Mark resource as ERRED (path: uuid | request body)
- `openstack_ports_set_ok` POST `/api/openstack-ports/{uuid}/set_ok/` — Mark resource as OK (path: uuid)
- `openstack_ports_unlink` POST `/api/openstack-ports/{uuid}/unlink/` — Unlink resource (path: uuid)
- `openstack_ports_update_port_ip` POST `/api/openstack-ports/{uuid}/update_port_ip/` — Update port IP address (path: uuid | request body)
- `openstack_ports_update_security_groups` POST `/api/openstack-ports/{uuid}/update_security_groups/` — Update port security groups (path: uuid | request body)

## openstack-routers
Module: `waldur_api_client.api.openstack_routers`

- `openstack_routers_list` GET `/api/openstack-routers/` — List routers (6 query params)
- `openstack_routers_count` HEAD `/api/openstack-routers/` — List routers (5 query params)
- `openstack_routers_create` POST `/api/openstack-routers/` — Create router (request body)
- `openstack_routers_retrieve` GET `/api/openstack-routers/{uuid}/` — Get router details (path: uuid | 1 query param)
- `openstack_routers_destroy` DELETE `/api/openstack-routers/{uuid}/` — Delete router (path: uuid)
- `openstack_routers_add_router_interface` POST `/api/openstack-routers/{uuid}/add_router_interface/` — Add router interface (path: uuid | request body)
- `openstack_routers_available_external_networks_list` GET `/api/openstack-routers/{uuid}/available_external_networks/` — List available external networks (path: uuid | 5 query params)
- `openstack_routers_effective_routes_retrieve` GET `/api/openstack-routers/{uuid}/effective_routes/` — Effective routes for this router (path: uuid)
- `openstack_routers_remove_external_gateway` POST `/api/openstack-routers/{uuid}/remove_external_gateway/` — Remove external gateway (path: uuid)
- `openstack_routers_remove_router_interface` POST `/api/openstack-routers/{uuid}/remove_router_interface/` — Remove router interface (path: uuid | request body)
- `openstack_routers_set_erred` POST `/api/openstack-routers/{uuid}/set_erred/` — Mark router as ERRED (path: uuid | request body)
- `openstack_routers_set_external_gateway` POST `/api/openstack-routers/{uuid}/set_external_gateway/` — Set external gateway (path: uuid | request body)
- `openstack_routers_set_ok` POST `/api/openstack-routers/{uuid}/set_ok/` — Mark router as OK (path: uuid)
- `openstack_routers_set_routes` POST `/api/openstack-routers/{uuid}/set_routes/` — Set static routes (path: uuid | request body)

## openstack-security-groups
Module: `waldur_api_client.api.openstack_security_groups`

- `openstack_security_groups_list` GET `/api/openstack-security-groups/` — List security groups (21 query params)
- `openstack_security_groups_count` HEAD `/api/openstack-security-groups/` — List security groups (20 query params)
- `openstack_security_groups_retrieve` GET `/api/openstack-security-groups/{uuid}/` — Get security group details (path: uuid | 1 query param)
- `openstack_security_groups_update` PUT `/api/openstack-security-groups/{uuid}/` (path: uuid | request body)
- `openstack_security_groups_partial_update` PATCH `/api/openstack-security-groups/{uuid}/` — Partially update security group (path: uuid | request body)
- `openstack_security_groups_destroy` DELETE `/api/openstack-security-groups/{uuid}/` — Delete security group (path: uuid)
- `openstack_security_groups_pull` POST `/api/openstack-security-groups/{uuid}/pull/` — Synchronize resource state (path: uuid)
- `openstack_security_groups_set_erred` POST `/api/openstack-security-groups/{uuid}/set_erred/` — Mark resource as ERRED (path: uuid | request body)
- `openstack_security_groups_set_ok` POST `/api/openstack-security-groups/{uuid}/set_ok/` — Mark resource as OK (path: uuid)
- `openstack_security_groups_set_rules` POST `/api/openstack-security-groups/{uuid}/set_rules/` — Set security group rules (path: uuid | request body)
- `openstack_security_groups_unlink` POST `/api/openstack-security-groups/{uuid}/unlink/` — Unlink resource (path: uuid)

## openstack-server-groups
Module: `waldur_api_client.api.openstack_server_groups`

- `openstack_server_groups_list` GET `/api/openstack-server-groups/` — List server groups (20 query params)
- `openstack_server_groups_count` HEAD `/api/openstack-server-groups/` — List server groups (19 query params)
- `openstack_server_groups_retrieve` GET `/api/openstack-server-groups/{uuid}/` — Get server group details (path: uuid | 1 query param)
- `openstack_server_groups_destroy` DELETE `/api/openstack-server-groups/{uuid}/` — Delete server group (path: uuid)
- `openstack_server_groups_pull` POST `/api/openstack-server-groups/{uuid}/pull/` — Synchronize resource state (path: uuid)
- `openstack_server_groups_set_erred` POST `/api/openstack-server-groups/{uuid}/set_erred/` — Mark resource as ERRED (path: uuid | request body)
- `openstack_server_groups_set_ok` POST `/api/openstack-server-groups/{uuid}/set_ok/` — Mark resource as OK (path: uuid)
- `openstack_server_groups_unlink` POST `/api/openstack-server-groups/{uuid}/unlink/` — Unlink resource (path: uuid)

## openstack-snapshots
Module: `waldur_api_client.api.openstack_snapshots`

- `openstack_snapshots_list` GET `/api/openstack-snapshots/` — List snapshots (25 query params)
- `openstack_snapshots_count` HEAD `/api/openstack-snapshots/` — List snapshots (24 query params)
- `openstack_snapshots_retrieve` GET `/api/openstack-snapshots/{uuid}/` — Get snapshot details (path: uuid | 1 query param)
- `openstack_snapshots_update` PUT `/api/openstack-snapshots/{uuid}/` — Update snapshot (path: uuid | request body)
- `openstack_snapshots_partial_update` PATCH `/api/openstack-snapshots/{uuid}/` — Partially update snapshot (path: uuid | request body)
- `openstack_snapshots_destroy` DELETE `/api/openstack-snapshots/{uuid}/` — Delete snapshot (path: uuid)
- `openstack_snapshots_pull` POST `/api/openstack-snapshots/{uuid}/pull/` — Synchronize resource state (path: uuid)
- `openstack_snapshots_restorations_list` GET `/api/openstack-snapshots/{uuid}/restorations/` — List snapshot restorations (path: uuid)
- `openstack_snapshots_restore` POST `/api/openstack-snapshots/{uuid}/restore/` — Restore volume from snapshot (path: uuid | request body)
- `openstack_snapshots_set_erred` POST `/api/openstack-snapshots/{uuid}/set_erred/` — Mark resource as ERRED (path: uuid | request body)
- `openstack_snapshots_set_ok` POST `/api/openstack-snapshots/{uuid}/set_ok/` — Mark resource as OK (path: uuid)
- `openstack_snapshots_unlink` POST `/api/openstack-snapshots/{uuid}/unlink/` — Unlink resource (path: uuid)

## openstack-subnets
Module: `waldur_api_client.api.openstack_subnets`

- `openstack_subnets_list` GET `/api/openstack-subnets/` — List subnets (26 query params)
- `openstack_subnets_count` HEAD `/api/openstack-subnets/` — List subnets (25 query params)
- `openstack_subnets_retrieve` GET `/api/openstack-subnets/{uuid}/` — Get subnet details (path: uuid | 1 query param)
- `openstack_subnets_update` PUT `/api/openstack-subnets/{uuid}/` — Update subnet (path: uuid | request body)
- `openstack_subnets_partial_update` PATCH `/api/openstack-subnets/{uuid}/` — Partially update subnet (path: uuid | request body)
- `openstack_subnets_destroy` DELETE `/api/openstack-subnets/{uuid}/` — Delete subnet (path: uuid)
- `openstack_subnets_connect` POST `/api/openstack-subnets/{uuid}/connect/` — Connect subnet to router (path: uuid)
- `openstack_subnets_disconnect` POST `/api/openstack-subnets/{uuid}/disconnect/` — Disconnect subnet from router (path: uuid)
- `openstack_subnets_pull` POST `/api/openstack-subnets/{uuid}/pull/` — Synchronize resource state (path: uuid)
- `openstack_subnets_set_erred` POST `/api/openstack-subnets/{uuid}/set_erred/` — Mark resource as ERRED (path: uuid | request body)
- `openstack_subnets_set_ok` POST `/api/openstack-subnets/{uuid}/set_ok/` — Mark resource as OK (path: uuid)
- `openstack_subnets_unlink` POST `/api/openstack-subnets/{uuid}/unlink/` — Unlink resource (path: uuid)

## openstack-tenants
Module: `waldur_api_client.api.openstack_tenants`

- `openstack_tenants_list` GET `/api/openstack-tenants/` — List tenants (18 query params)
- `openstack_tenants_count` HEAD `/api/openstack-tenants/` — List tenants (17 query params)
- `openstack_tenants_retrieve` GET `/api/openstack-tenants/{uuid}/` — Get tenant details (path: uuid | 1 query param)
- `openstack_tenants_update` PUT `/api/openstack-tenants/{uuid}/` — Update tenant (path: uuid | request body)
- `openstack_tenants_partial_update` PATCH `/api/openstack-tenants/{uuid}/` — Partially update tenant (path: uuid | request body)
- `openstack_tenants_backend_instances_list` GET `/api/openstack-tenants/{uuid}/backend_instances/` — List backend instances (path: uuid | 17 query params)
- `openstack_tenants_backend_volumes_list` GET `/api/openstack-tenants/{uuid}/backend_volumes/` — List backend volumes (path: uuid | 17 query params)
- `openstack_tenants_change_password` POST `/api/openstack-tenants/{uuid}/change_password/` — Change tenant user password (path: uuid | request body)
- `openstack_tenants_create_floating_ip` POST `/api/openstack-tenants/{uuid}/create_floating_ip/` — Create floating IP for tenant (path: uuid | request body)
- `openstack_tenants_create_network` POST `/api/openstack-tenants/{uuid}/create_network/` — Create network for tenant (path: uuid | request body)
- `openstack_tenants_create_security_group` POST `/api/openstack-tenants/{uuid}/create_security_group/` — Create security group (path: uuid | request body)
- `openstack_tenants_create_server_group` POST `/api/openstack-tenants/{uuid}/create_server_group/` — Create server group (path: uuid | request body)
- `openstack_tenants_pull` POST `/api/openstack-tenants/{uuid}/pull/` — Synchronize resource state (path: uuid)
- `openstack_tenants_pull_floating_ips` POST `/api/openstack-tenants/{uuid}/pull_floating_ips/` — Pull floating IPs (path: uuid)
- `openstack_tenants_pull_quotas` POST `/api/openstack-tenants/{uuid}/pull_quotas/` — Pull tenant quotas (path: uuid)
- `openstack_tenants_pull_security_groups` POST `/api/openstack-tenants/{uuid}/pull_security_groups/` — Pull security groups (path: uuid)
- `openstack_tenants_pull_server_groups` POST `/api/openstack-tenants/{uuid}/pull_server_groups/` — Pull server groups (path: uuid)
- `openstack_tenants_push_security_groups` POST `/api/openstack-tenants/{uuid}/push_security_groups/` — Batch update security groups for a tenant. (path: uuid | request body)
- `openstack_tenants_set_erred` POST `/api/openstack-tenants/{uuid}/set_erred/` — Mark resource as ERRED (path: uuid | request body)
- `openstack_tenants_set_ok` POST `/api/openstack-tenants/{uuid}/set_ok/` — Mark resource as OK (path: uuid)
- `openstack_tenants_set_quotas` POST `/api/openstack-tenants/{uuid}/set_quotas/` — Set tenant quotas (path: uuid | request body)
- `openstack_tenants_topology_retrieve` GET `/api/openstack-tenants/{uuid}/topology/` — Tenant network topology (path: uuid)
- `openstack_tenants_unlink` POST `/api/openstack-tenants/{uuid}/unlink/` — Unlink resource (path: uuid)

## openstack-volume-availability-zones
Module: `waldur_api_client.api.openstack_volume_availability_zones`

- `openstack_volume_availability_zones_list` GET `/api/openstack-volume-availability-zones/` — List volume availability zones (6 query params)
- `openstack_volume_availability_zones_count` HEAD `/api/openstack-volume-availability-zones/` — List volume availability zones (6 query params)
- `openstack_volume_availability_zones_retrieve` GET `/api/openstack-volume-availability-zones/{uuid}/` — Get volume availability zone details (path: uuid)

## openstack-volume-types
Module: `waldur_api_client.api.openstack_volume_types`

- `openstack_volume_types_list` GET `/api/openstack-volume-types/` — List volume types (7 query params)
- `openstack_volume_types_count` HEAD `/api/openstack-volume-types/` — List volume types (7 query params)
- `openstack_volume_types_names_retrieve` GET `/api/openstack-volume-types/names/` — List unique volume type names (no params)
- `openstack_volume_types_names_count` HEAD `/api/openstack-volume-types/names/` — List unique volume type names (no params)
- `openstack_volume_types_retrieve` GET `/api/openstack-volume-types/{uuid}/` — Get volume type details (path: uuid)

## openstack-volumes
Module: `waldur_api_client.api.openstack_volumes`

- `openstack_volumes_list` GET `/api/openstack-volumes/` — List volumes (27 query params)
- `openstack_volumes_count` HEAD `/api/openstack-volumes/` — List volumes (26 query params)
- `openstack_volumes_retrieve` GET `/api/openstack-volumes/{uuid}/` — Get volume details (path: uuid | 1 query param)
- `openstack_volumes_update` PUT `/api/openstack-volumes/{uuid}/` — Update volume (path: uuid | request body)
- `openstack_volumes_partial_update` PATCH `/api/openstack-volumes/{uuid}/` — Partially update volume (path: uuid | request body)
- `openstack_volumes_attach` POST `/api/openstack-volumes/{uuid}/attach/` — Attach volume to instance (path: uuid | request body)
- `openstack_volumes_detach` POST `/api/openstack-volumes/{uuid}/detach/` — Detach volume from instance (path: uuid)
- `openstack_volumes_extend` POST `/api/openstack-volumes/{uuid}/extend/` — Extend volume size (path: uuid | request body)
- `openstack_volumes_pull` POST `/api/openstack-volumes/{uuid}/pull/` — Synchronize resource state (path: uuid)
- `openstack_volumes_retype` POST `/api/openstack-volumes/{uuid}/retype/` — Change volume type (path: uuid | request body)
- `openstack_volumes_set_erred` POST `/api/openstack-volumes/{uuid}/set_erred/` — Mark resource as ERRED (path: uuid | request body)
- `openstack_volumes_set_ok` POST `/api/openstack-volumes/{uuid}/set_ok/` — Mark resource as OK (path: uuid)
- `openstack_volumes_snapshot` POST `/api/openstack-volumes/{uuid}/snapshot/` — Create volume snapshot (path: uuid | request body)
- `openstack_volumes_unlink` POST `/api/openstack-volumes/{uuid}/unlink/` — Unlink resource (path: uuid)

## organization-groups
Module: `waldur_api_client.api.organization_groups`

- `organization_groups_list` GET `/api/organization-groups/` (5 query params)
- `organization_groups_count` HEAD `/api/organization-groups/` — Get number of items in the collection matching the request parameters (5 query params)
- `organization_groups_create` POST `/api/organization-groups/` (request body)
- `organization_groups_retrieve` GET `/api/organization-groups/{uuid}/` (path: uuid)
- `organization_groups_update` PUT `/api/organization-groups/{uuid}/` (path: uuid | request body)
- `organization_groups_partial_update` PATCH `/api/organization-groups/{uuid}/` (path: uuid | request body)
- `organization_groups_destroy` DELETE `/api/organization-groups/{uuid}/` (path: uuid)

## os-notifications
Module: `waldur_api_client.api.os_notifications`

- `os_notifications_config_retrieve` GET `/api/os-notifications/config/` — Get OS notification configuration (no params)
- `os_notifications_subscriptions_create` POST `/api/os-notifications/subscriptions/` — Subscribe this browser to OS notifications (request body)
- `os_notifications_subscriptions_unsubscribe` POST `/api/os-notifications/subscriptions/unsubscribe/` — Unsubscribe this browser from OS notifications (request body)

## otlp
Module: `waldur_api_client.api.otlp`

- `otlp_v1_metrics` POST `/api/otlp/v1/metrics/` — Receive OTLP/HTTP metrics (request body)

## override-settings
Module: `waldur_api_client.api.override_settings`

- `override_settings_retrieve` GET `/api/override-settings/` — Get all overridable settings (no params)
- `override_settings` POST `/api/override-settings/` — Update overridable settings (request body)
- `override_settings_sources_list` GET `/api/override-settings/sources/` — Get where overridden settings come from (no params)

## passkeys
Module: `waldur_api_client.api.passkeys`

- `passkeys_list` GET `/api/passkeys/` (no params)
- `passkeys_count` HEAD `/api/passkeys/` — Get number of items in the collection matching the request parameters (no params)
- `passkeys_mfa_begin` POST `/api/passkeys/mfa/begin/` — Begin the passkey second factor (request body)
- `passkeys_mfa_finish` POST `/api/passkeys/mfa/finish/` — Finish the passkey second factor (request body)
- `passkeys_registration_begin` POST `/api/passkeys/registration/begin/` — Begin passkey registration (no params)
- `passkeys_registration_finish` POST `/api/passkeys/registration/finish/` — Finish passkey registration (request body)
- `passkeys_signin_begin` POST `/api/passkeys/signin/begin/` — Begin passwordless passkey sign-in (no params)
- `passkeys_signin_finish` POST `/api/passkeys/signin/finish/` — Finish passwordless passkey sign-in (request body)
- `passkeys_retrieve` GET `/api/passkeys/{uuid}/` (path: uuid)
- `passkeys_update` PUT `/api/passkeys/{uuid}/` (path: uuid | request body)
- `passkeys_partial_update` PATCH `/api/passkeys/{uuid}/` (path: uuid | request body)
- `passkeys_revoke` POST `/api/passkeys/{uuid}/revoke/` — Revoke a passkey (path: uuid | request body)

## payment-profiles
Module: `waldur_api_client.api.payment_profiles`

- `payment_profiles_list` GET `/api/payment-profiles/` (5 query params)
- `payment_profiles_count` HEAD `/api/payment-profiles/` — Get number of items in the collection matching the request parameters (5 query params)
- `payment_profiles_create` POST `/api/payment-profiles/` (request body)
- `payment_profiles_retrieve` GET `/api/payment-profiles/{uuid}/` (path: uuid)
- `payment_profiles_update` PUT `/api/payment-profiles/{uuid}/` (path: uuid | request body)
- `payment_profiles_partial_update` PATCH `/api/payment-profiles/{uuid}/` (path: uuid | request body)
- `payment_profiles_destroy` DELETE `/api/payment-profiles/{uuid}/` (path: uuid)
- `payment_profiles_enable` POST `/api/payment-profiles/{uuid}/enable/` (path: uuid)

## payments
Module: `waldur_api_client.api.payments`

- `payments_list` GET `/api/payments/` (3 query params)
- `payments_count` HEAD `/api/payments/` — Get number of items in the collection matching the request parameters (3 query params)
- `payments_create` POST `/api/payments/` (request body)
- `payments_retrieve` GET `/api/payments/{uuid}/` (path: uuid)
- `payments_update` PUT `/api/payments/{uuid}/` (path: uuid | request body)
- `payments_partial_update` PATCH `/api/payments/{uuid}/` (path: uuid | request body)
- `payments_destroy` DELETE `/api/payments/{uuid}/` (path: uuid)
- `payments_link_to_invoice` POST `/api/payments/{uuid}/link_to_invoice/` — Link a payment to an invoice (path: uuid | request body)
- `payments_unlink_from_invoice` POST `/api/payments/{uuid}/unlink_from_invoice/` — Unlink a payment from an invoice (path: uuid)

## personal-access-tokens
Module: `waldur_api_client.api.personal_access_tokens`

- `personal_access_tokens_list` GET `/api/personal-access-tokens/` (no params)
- `personal_access_tokens_count` HEAD `/api/personal-access-tokens/` — Get number of items in the collection matching the request parameters (no params)
- `personal_access_tokens_create` POST `/api/personal-access-tokens/` — Create a personal access token (request body)
- `personal_access_tokens_agent_user` POST `/api/personal-access-tokens/agent_user/` — Create a dedicated user and its token for a template target (request body)
- `personal_access_tokens_available_binding_entities_list` GET `/api/personal-access-tokens/available_binding_entities/` — List entities the caller can restrict a token to (2 query params)
- `personal_access_tokens_available_binding_entities_count` HEAD `/api/personal-access-tokens/available_binding_entities/` — List entities the caller can restrict a token to (2 query params)
- `personal_access_tokens_available_binding_targets_list` GET `/api/personal-access-tokens/available_binding_targets/` — List entity types the caller can bind each permission to (no params)
- `personal_access_tokens_available_binding_targets_count` HEAD `/api/personal-access-tokens/available_binding_targets/` — List entity types the caller can bind each permission to (no params)
- `personal_access_tokens_available_scopes_list` GET `/api/personal-access-tokens/available_scopes/` — List available scopes for PAT creation (no params)
- `personal_access_tokens_available_scopes_count` HEAD `/api/personal-access-tokens/available_scopes/` — List available scopes for PAT creation (no params)
- `personal_access_tokens_template_targets_list` GET `/api/personal-access-tokens/template_targets/` — List the entities a template's token can be bound to (3 query params)
- `personal_access_tokens_template_targets_count` HEAD `/api/personal-access-tokens/template_targets/` — List the entities a template's token can be bound to (3 query params)
- `personal_access_tokens_templates_list` GET `/api/personal-access-tokens/templates/` — List token templates the caller can use (no params)
- `personal_access_tokens_templates_count` HEAD `/api/personal-access-tokens/templates/` — List token templates the caller can use (no params)
- `personal_access_tokens_retrieve` GET `/api/personal-access-tokens/{uuid}/` (path: uuid)
- `personal_access_tokens_destroy` DELETE `/api/personal-access-tokens/{uuid}/` — Revoke a personal access token (path: uuid)
- `personal_access_tokens_rotate` POST `/api/personal-access-tokens/{uuid}/rotate/` — Rotate a personal access token (path: uuid)
- `personal_access_tokens_set_network_acl` POST `/api/personal-access-tokens/{uuid}/set_network_acl/` — Replace the network ACL of a personal access token (path: uuid | request body)

## project-credits
Module: `waldur_api_client.api.project_credits`

- `project_credits_list` GET `/api/project-credits/` (7 query params)
- `project_credits_count` HEAD `/api/project-credits/` — Get number of items in the collection matching the request parameters (7 query params)
- `project_credits_create` POST `/api/project-credits/` (request body)
- `project_credits_retrieve` GET `/api/project-credits/{uuid}/` (path: uuid)
- `project_credits_update` PUT `/api/project-credits/{uuid}/` (path: uuid | request body)
- `project_credits_partial_update` PATCH `/api/project-credits/{uuid}/` (path: uuid | request body)
- `project_credits_destroy` DELETE `/api/project-credits/{uuid}/` (path: uuid)
- `project_credits_earlier_invoices_retrieve` GET `/api/project-credits/{uuid}/earlier_invoices/` — Earlier invoices of the project and what credit paid of them (path: uuid | 2 query params)
- `project_credits_pay_earlier_invoices` POST `/api/project-credits/{uuid}/pay_earlier_invoices/` — Pay earlier invoices from the project credit (path: uuid | request body)

## project-end-date-change-requests
Module: `waldur_api_client.api.project_end_date_change_requests`

- `project_end_date_change_requests_list` GET `/api/project-end-date-change-requests/` (4 query params)
- `project_end_date_change_requests_count` HEAD `/api/project-end-date-change-requests/` — Get number of items in the collection matching the request parameters (4 query params)
- `project_end_date_change_requests_create` POST `/api/project-end-date-change-requests/` (request body)
- `project_end_date_change_requests_retrieve` GET `/api/project-end-date-change-requests/{uuid}/` (path: uuid)
- `project_end_date_change_requests_approve` POST `/api/project-end-date-change-requests/{uuid}/approve/` — Approve project end date change request (path: uuid | request body)
- `project_end_date_change_requests_cancel` POST `/api/project-end-date-change-requests/{uuid}/cancel/` — Cancel project end date change request (path: uuid)
- `project_end_date_change_requests_reject` POST `/api/project-end-date-change-requests/{uuid}/reject/` — Reject project end date change request (path: uuid | request body)

## project-permissions-reviews
Module: `waldur_api_client.api.project_permissions_reviews`

- `project_permissions_reviews_list` GET `/api/project-permissions-reviews/` (6 query params)
- `project_permissions_reviews_count` HEAD `/api/project-permissions-reviews/` — Get number of items in the collection matching the request parameters (6 query params)
- `project_permissions_reviews_retrieve` GET `/api/project-permissions-reviews/{uuid}/` (path: uuid)
- `project_permissions_reviews_close` POST `/api/project-permissions-reviews/{uuid}/close/` — Close project permission review (path: uuid)

## project-quotas
Module: `waldur_api_client.api.project_quotas`

- `project_quotas_list` GET `/api/project-quotas/` — List project quotas (2 query params)
- `project_quotas_count` HEAD `/api/project-quotas/` — Get number of items in the collection matching the request parameters (2 query params)

## project-types
Module: `waldur_api_client.api.project_types`

- `project_types_list` GET `/api/project-types/` — List project types (2 query params)
- `project_types_count` HEAD `/api/project-types/` — List project types (2 query params)
- `project_types_retrieve` GET `/api/project-types/{uuid}/` — Retrieve project type details (path: uuid)

## projects
Module: `waldur_api_client.api.projects`

- `projects_list` GET `/api/projects/` — List projects (40 query params)
- `projects_count` HEAD `/api/projects/` — List projects (39 query params)
- `projects_create` POST `/api/projects/` — Create a new project (request body)
- `projects_checklist_template_retrieve` GET `/api/projects/checklist-template/` — Get checklist template for creating new objects (1 query param)
- `projects_checklist_template_count` HEAD `/api/projects/checklist-template/` — Get number of items in the collection matching the request parameters (1 query param)
- `projects_other_users_list` GET `/api/projects/{project_uuid}/other_users/` — Users with a role in the caller's other projects of the same organization, whom the caller may add to the current project (path: project_uuid | 16 query params)
- `projects_other_users_count` HEAD `/api/projects/{project_uuid}/other_users/` — Get number of items in the collection matching the request parameters (path: project_uuid | 16 query params)
- `projects_retrieve` GET `/api/projects/{uuid}/` — Retrieve project details (path: uuid | 1 query param)
- `projects_update` PUT `/api/projects/{uuid}/` — Update project details (path: uuid | request body)
- `projects_partial_update` PATCH `/api/projects/{uuid}/` — Partially update project details (path: uuid | request body)
- `projects_destroy` DELETE `/api/projects/{uuid}/` — Delete a project (path: uuid)
- `projects_add_user` POST `/api/projects/{uuid}/add_user/` — Grant a role to a user (path: uuid | request body)
- `projects_checklist_retrieve` GET `/api/projects/{uuid}/checklist/` — Get checklist with questions and existing answers (path: uuid | 1 query param)
- `projects_completion_status_retrieve` GET `/api/projects/{uuid}/completion_status/` — Get checklist completion status (path: uuid)
- `projects_delete_user` POST `/api/projects/{uuid}/delete_user/` — Revoke a role from a user (path: uuid | request body)
- `projects_history_list` GET `/api/projects/{uuid}/history/` — Get version history (path: uuid | 39 query params)
- `projects_history_at_retrieve` GET `/api/projects/{uuid}/history/at/` — Get object state at a specific timestamp (path: uuid | 1 query param)
- `projects_list_users_list` GET `/api/projects/{uuid}/list_users/` — List users and their roles in a scope (path: uuid | 11 query params)
- `projects_list_users_count` HEAD `/api/projects/{uuid}/list_users/` — List users and their roles in a scope (path: uuid | 11 query params)
- `projects_move_project` POST `/api/projects/{uuid}/move_project/` — Move project to another customer (path: uuid | request body)
- `projects_recover` POST `/api/projects/{uuid}/recover/` — Recover a soft-deleted project (path: uuid | request body)
- `projects_set_slug` POST `/api/projects/{uuid}/set_slug/` — Set project slug (path: uuid | request body)
- `projects_stats_retrieve` GET `/api/projects/{uuid}/stats/` — Get project resource usage statistics (path: uuid | 2 query params)
- `projects_submit_answers` POST `/api/projects/{uuid}/submit_answers/` — Submit checklist answers (path: uuid | request body)
- `projects_sync_user_roles` POST `/api/projects/{uuid}/sync_user_roles/` — Trigger user role sync for this project (path: uuid)
- `projects_update_affiliation` POST `/api/projects/{uuid}/update_affiliation/` — Update affiliation for a project (path: uuid | request body)
- `projects_update_user` POST `/api/projects/{uuid}/update_user/` — Update a user's role expiration (path: uuid | request body)
- `projects_upload_answer_file` POST `/api/projects/{uuid}/upload_answer_file/` — Upload one file for a FILE or MULTIPLE_FILES question, apart from the answers (path: uuid | request body)

## promotions-campaigns
Module: `waldur_api_client.api.promotions_campaigns`

- `promotions_campaigns_list` GET `/api/promotions-campaigns/` (9 query params)
- `promotions_campaigns_count` HEAD `/api/promotions-campaigns/` — Get number of items in the collection matching the request parameters (9 query params)
- `promotions_campaigns_create` POST `/api/promotions-campaigns/` (request body)
- `promotions_campaigns_retrieve` GET `/api/promotions-campaigns/{uuid}/` (path: uuid)
- `promotions_campaigns_update` PUT `/api/promotions-campaigns/{uuid}/` (path: uuid | request body)
- `promotions_campaigns_destroy` DELETE `/api/promotions-campaigns/{uuid}/` (path: uuid)
- `promotions_campaigns_activate` POST `/api/promotions-campaigns/{uuid}/activate/` — Activate campaign (path: uuid)
- `promotions_campaigns_orders_list` GET `/api/promotions-campaigns/{uuid}/orders/` — Return a list of orders for which the campaign is applied (path: uuid | 1 query param)
- `promotions_campaigns_resources_list` GET `/api/promotions-campaigns/{uuid}/resources/` — Return a list of resources for which the campaign is applied (path: uuid | 1 query param)
- `promotions_campaigns_terminate` POST `/api/promotions-campaigns/{uuid}/terminate/` — Terminate campaign (path: uuid)

## proposal-bulk-step-decisions
Module: `waldur_api_client.api.proposal_bulk_step_decisions`

- `proposal_bulk_step_decisions_list` GET `/api/proposal-bulk-step-decisions/` (5 query params)
- `proposal_bulk_step_decisions_count` HEAD `/api/proposal-bulk-step-decisions/` — Get number of items in the collection matching the request parameters (5 query params)
- `proposal_bulk_step_decisions_retrieve` GET `/api/proposal-bulk-step-decisions/{uuid}/` (path: uuid)

## proposal-calendar-feed
Module: `waldur_api_client.api.proposal_calendar_feed`

- `proposal_calendar_feed_retrieve` GET `/api/proposal-calendar-feed/` — Whether the caller has a calendar feed (no params)
- `proposal_calendar_feed_create` POST `/api/proposal-calendar-feed/` — Make the caller's calendar feed (no params)
- `proposal_calendar_feed_revoke` POST `/api/proposal-calendar-feed/revoke/` — Revoke the caller's calendar feed (no params)
- `proposal_calendar_feed_ics_retrieve` GET `/api/proposal-calendar-feed/{token}.ics` — A calendar feed as iCalendar (path: token)

## proposal-expert-availability
Module: `waldur_api_client.api.proposal_expert_availability`

- `proposal_expert_availability_list` GET `/api/proposal-expert-availability/` — The rounds the caller may answer for -- of the calls they hold the panel member role for, on the round or on its call, whose results are not out yet -- the soonest cut-off first, each with their answer and the call managers' decision (no params)
- `proposal_expert_availability_count` HEAD `/api/proposal-expert-availability/` — Get number of items in the collection matching the request parameters (no params)
- `proposal_expert_availability_answer` POST `/api/proposal-expert-availability/answer/` — Answer whether one is available to evaluate a round's proposals (request body)

## proposal-expert-contracts
Module: `waldur_api_client.api.proposal_expert_contracts`

- `proposal_expert_contracts_list` GET `/api/proposal-expert-contracts/` (7 query params)
- `proposal_expert_contracts_count` HEAD `/api/proposal-expert-contracts/` — Get number of items in the collection matching the request parameters (7 query params)
- `proposal_expert_contracts_create` POST `/api/proposal-expert-contracts/` (request body)
- `proposal_expert_contracts_experts_list` GET `/api/proposal-expert-contracts/experts/` — A call's experts and their contracts, per round (7 query params)
- `proposal_expert_contracts_experts_count` HEAD `/api/proposal-expert-contracts/experts/` — A call's experts and their contracts, per round (7 query params)
- `proposal_expert_contracts_uncontracted_list` GET `/api/proposal-expert-contracts/uncontracted/` — Roles held without a signed expert contract (7 query params)
- `proposal_expert_contracts_uncontracted_count` HEAD `/api/proposal-expert-contracts/uncontracted/` — Roles held without a signed expert contract (7 query params)
- `proposal_expert_contracts_retrieve` GET `/api/proposal-expert-contracts/{uuid}/` (path: uuid)
- `proposal_expert_contracts_update` PUT `/api/proposal-expert-contracts/{uuid}/` (path: uuid | request body)
- `proposal_expert_contracts_partial_update` PATCH `/api/proposal-expert-contracts/{uuid}/` (path: uuid | request body)
- `proposal_expert_contracts_destroy` DELETE `/api/proposal-expert-contracts/{uuid}/` (path: uuid)

## proposal-my-requested-resources
Module: `waldur_api_client.api.proposal_my_requested_resources`

- `proposal_my_requested_resources_list` GET `/api/proposal-my-requested-resources/` (14 query params)
- `proposal_my_requested_resources_count` HEAD `/api/proposal-my-requested-resources/` — Get number of items in the collection matching the request parameters (14 query params)
- `proposal_my_requested_resources_retrieve` GET `/api/proposal-my-requested-resources/{uuid}/` (path: uuid)

## proposal-my-tasks
Module: `waldur_api_client.api.proposal_my_tasks`

- `proposal_my_tasks_list` GET `/api/proposal-my-tasks/` (4 query params)
- `proposal_my_tasks_count` HEAD `/api/proposal-my-tasks/` — Get number of items in the collection matching the request parameters (4 query params)
- `proposal_my_tasks_summary_retrieve` GET `/api/proposal-my-tasks/summary/` — Summarise the current user's open tasks (2 query params)

## proposal-offering-demand
Module: `waldur_api_client.api.proposal_offering_demand`

- `proposal_offering_demand_list` GET `/api/proposal-offering-demand/` (5 query params)
- `proposal_offering_demand_count` HEAD `/api/proposal-offering-demand/` — Get number of items in the collection matching the request parameters (5 query params)

## proposal-proposals
Module: `waldur_api_client.api.proposal_proposals`

- `proposal_proposals_list` GET `/api/proposal-proposals/` (24 query params)
- `proposal_proposals_count` HEAD `/api/proposal-proposals/` — Get number of items in the collection matching the request parameters (23 query params)
- `proposal_proposals_create` POST `/api/proposal-proposals/` (request body)
- `proposal_proposals_dashboard_stats_retrieve` GET `/api/proposal-proposals/dashboard-stats/` — Get submitter dashboard stats (no params)
- `proposal_proposals_facets_list` GET `/api/proposal-proposals/facets/` — Count the values each filter can still take (26 query params)
- `proposal_proposals_retrieve` GET `/api/proposal-proposals/{uuid}/` (path: uuid | 1 query param)
- `proposal_proposals_destroy` DELETE `/api/proposal-proposals/{uuid}/` (path: uuid)
- `proposal_proposals_accept_contribution` POST `/api/proposal-proposals/{uuid}/accept_contribution/` — Take over a contribution slot handed to the caller (path: uuid | request body)
- `proposal_proposals_add_assessment` POST `/api/proposal-proposals/{uuid}/add_assessment/` — Open an assessment of the caller's own beside an offering's, on an active step that takes additional assessments, until the step's deadline (path: uuid | request body)
- `proposal_proposals_add_user` POST `/api/proposal-proposals/{uuid}/add_user/` — Grant a role to a user (path: uuid | request body)
- `proposal_proposals_administrative_checks_list` GET `/api/proposal-proposals/{uuid}/administrative_checks/` — Results of the proposal's automatic administrative checks (path: uuid | 23 query params)
- `proposal_proposals_advance_workflow_step` POST `/api/proposal-proposals/{uuid}/advance_workflow_step/` — Manually advance a workflow that is awaiting call-manager confirmation (path: uuid)
- `proposal_proposals_approve_contribution` POST `/api/proposal-proposals/{uuid}/approve_contribution/` — Approve the submitted contribution of a step others approve -- the consensus report, say (path: uuid | request body)
- `proposal_proposals_approve_role_assignment` POST `/api/proposal-proposals/{uuid}/approve_role_assignment/` — Approve a pick waiting for a call manager's approval: it takes effect, and its holder is told, as for a pick made by the call's managers (path: uuid | request body)
- `proposal_proposals_attach_document` POST `/api/proposal-proposals/{uuid}/attach_document/` — Attach document to proposal (path: uuid | request body)
- `proposal_proposals_awarded_resources_list` GET `/api/proposal-proposals/{uuid}/awarded_resources/` — List what the allocation decision awards the proposal (path: uuid)
- `proposal_proposals_awarded_resources_set` POST `/api/proposal-proposals/{uuid}/awarded_resources/` — Add an item to the award (path: uuid | request body)
- `proposal_proposals_awarded_resources_retrieve` GET `/api/proposal-proposals/{uuid}/awarded_resources/{obj_uuid}/` — Read, change or remove an item of the award (path: obj_uuid, uuid)
- `proposal_proposals_awarded_resources_update` PUT `/api/proposal-proposals/{uuid}/awarded_resources/{obj_uuid}/` — Read, change or remove an item of the award (path: obj_uuid, uuid | request body)
- `proposal_proposals_awarded_resources_partial_update` PATCH `/api/proposal-proposals/{uuid}/awarded_resources/{obj_uuid}/` — Read, change or remove an item of the award (path: obj_uuid, uuid | request body)
- `proposal_proposals_awarded_resources_destroy` DELETE `/api/proposal-proposals/{uuid}/awarded_resources/{obj_uuid}/` — Read, change or remove an item of the award (path: obj_uuid, uuid)
- `proposal_proposals_budget_retrieve` GET `/api/proposal-proposals/{uuid}/budget/` — Where the proposal's award stands against the call's budgets for its round: per budget row, the offered total, what the other proposals were awarded, what remains, this award and whether it fits (path: uuid)
- `proposal_proposals_cancel_change_request` POST `/api/proposal-proposals/{uuid}/cancel_change_request/` — Call off an open request for changes to the applicant: the step is its actor's again, with its full duration (path: uuid | request body)
- `proposal_proposals_change_requests_list` GET `/api/proposal-proposals/{uuid}/change_requests/` — The requests for changes made on the proposal, open and closed, oldest first: the rounds of changes asked of its applicant, and the contributions reopened (path: uuid | 23 query params)
- `proposal_proposals_checklist_retrieve` GET `/api/proposal-proposals/{uuid}/checklist/` — Get checklist with questions and existing answers (path: uuid | 1 query param)
- `proposal_proposals_checklist_review_retrieve` GET `/api/proposal-proposals/{uuid}/checklist_review/` — Get checklist with questions and existing answers including review logic (reviewers only) (path: uuid)
- `proposal_proposals_complete_workflow_step` POST `/api/proposal-proposals/{uuid}/complete_workflow_step/` — Complete an active workflow step with an outcome: the one step_uuid names, as several steps of a stage may be active at once (path: uuid | request body)
- `proposal_proposals_completion_review_status_retrieve` GET `/api/proposal-proposals/{uuid}/completion_review_status/` — Get checklist completion status with review triggers (reviewers only) (path: uuid)
- `proposal_proposals_completion_status_retrieve` GET `/api/proposal-proposals/{uuid}/completion_status/` — Get checklist completion status (path: uuid)
- `proposal_proposals_contributions_list` GET `/api/proposal-proposals/{uuid}/contributions/` — List the contributions to the proposal's workflow steps the caller may read: one per person or per requested offering, with status, outcome and conditions (path: uuid | 24 query params)
- `proposal_proposals_decline_contribution` POST `/api/proposal-proposals/{uuid}/decline_contribution/` — Decline a contribution of one's own, or, as a call manager, withdraw an open contribution from the step's work (path: uuid | request body)
- `proposal_proposals_delegate_contribution` POST `/api/proposal-proposals/{uuid}/delegate_contribution/` — Hand a contribution slot to someone the step's delegable_to allows -- an offering manager of the slot's offering, or a holder of an evaluator role on the proposal -- or take it back with a null user_uuid (path: uuid | request body)
- `proposal_proposals_delete_user` POST `/api/proposal-proposals/{uuid}/delete_user/` — Revoke a role from a user (path: uuid | request body)
- `proposal_proposals_detach_documents` POST `/api/proposal-proposals/{uuid}/detach_documents/` — Detach documents from proposal (path: uuid | request body)
- `proposal_proposals_discard_suggested_reviewers` POST `/api/proposal-proposals/{uuid}/discard_suggested_reviewers/` — Set suggested reviewers aside, unless already invited (path: uuid | 23 query params | request body)
- `proposal_proposals_earlier_reports_list` GET `/api/proposal-proposals/{uuid}/earlier_reports/` — The report one of the proposal's workflow steps gave the earlier proposal this one resubmits, with the feedback of the earlier decision: one, or none when the step starts from none, the call's managers have not confirmed the resubmission or the earlier evaluation did not come to the step (path: uuid | 24 query params)
- `proposal_proposals_extend_contribution` POST `/api/proposal-proposals/{uuid}/extend_contribution/` — Give one open contribution to the proposal a due date later than its step's deadline (path: uuid | request body)
- `proposal_proposals_extend_contribution_approval` POST `/api/proposal-proposals/{uuid}/extend_contribution_approval/` — Give one of those asked to approve a contribution another due date (path: uuid | request body)
- `proposal_proposals_invite_suggested_reviewers` POST `/api/proposal-proposals/{uuid}/invite_suggested_reviewers/` — Invite suggested reviewers to the call's reviewer pool, as an invitation by e-mail is sent: the call's response window and the invitation e-mail apply (path: uuid | request body)
- `proposal_proposals_list_users_list` GET `/api/proposal-proposals/{uuid}/list_users/` — List users and their roles in a scope (path: uuid | 11 query params)
- `proposal_proposals_list_users_count` HEAD `/api/proposal-proposals/{uuid}/list_users/` — List users and their roles in a scope (path: uuid | 11 query params)
- `proposal_proposals_my_reviewer_suggestions_list` GET `/api/proposal-proposals/{uuid}/my_reviewer_suggestions/` — The reviewers the caller suggested for the proposal, with where each stands (path: uuid)
- `proposal_proposals_my_reviewer_suggestions_create` POST `/api/proposal-proposals/{uuid}/my_reviewer_suggestions/` — Suggest a reviewer for the proposal: an existing user or an e-mail address, with a note (path: uuid | request body)
- `proposal_proposals_offering_assessments_list` GET `/api/proposal-proposals/{uuid}/offering_assessments/` — What the proposal's per-offering assessments concluded about each requested offering -- accepted, conditionally accepted with its conditions, or rejected -- for the allocation decision (path: uuid | 23 query params)
- `proposal_proposals_open_final_report` POST `/api/proposal-proposals/{uuid}/open_final_report/` — Open an accepted proposal's final report ahead of its due date, or for a project without an end date (path: uuid)
- `proposal_proposals_pdf_retrieve` GET `/api/proposal-proposals/{uuid}/pdf/` — Download the proposal as PDF (path: uuid)
- `proposal_proposals_pick_assessment` POST `/api/proposal-proposals/{uuid}/pick_assessment/` — Pick the assessment that stands for an offering with several submitted: its outcome, conditions and recommended amounts are the offering's (path: uuid | request body)
- `proposal_proposals_preview_as` POST `/api/proposal-proposals/{uuid}/preview-as/` — Preview the proposal as a role of its call (path: uuid | request body)
- `proposal_proposals_preview_roles_list` GET `/api/proposal-proposals/{uuid}/preview-roles/` — The roles the proposal may be previewed as (path: uuid)
- `proposal_proposals_provision_awarded_item` POST `/api/proposal-proposals/{uuid}/provision_awarded_item/` — Order an item of an allocated proposal's award again: one that allocation could not order (see its provision_error) or whose order the provider refused (path: uuid | request body)
- `proposal_proposals_reject_role_assignment` POST `/api/proposal-proposals/{uuid}/reject_role_assignment/` — Reject a pick waiting for a call manager's approval, saying why: the pick is revoked, and whoever made it reads the reason (approval_reason) among the proposal's revoked assignments and picks someone else (path: uuid | request body)
- `proposal_proposals_reject_workflow_step` POST `/api/proposal-proposals/{uuid}/reject_workflow_step/` — Reject the proposal at an active workflow step: the one step_uuid names (path: uuid | request body)
- `proposal_proposals_release_step_report` POST `/api/proposal-proposals/{uuid}/release_step_report/` — Release the report of a completed assessment step configured to be released, such as a consolidated report or final feedback, to the applicant -- optionally as an edited text (path: uuid | request body)
- `proposal_proposals_released_reports_list` GET `/api/proposal-proposals/{uuid}/released_reports/` — The reports of the proposal's steps released to the applicant, such as the consolidated report or final feedback (path: uuid | 23 query params)
- `proposal_proposals_reopen_contribution` POST `/api/proposal-proposals/{uuid}/reopen_contribution/` — Reopen a submitted contribution -- one offering's technical assessment, say -- for its contributor to revise and submit again, by due_at (path: uuid | request body)
- `proposal_proposals_reopen_decision` POST `/api/proposal-proposals/{uuid}/reopen_decision/` — Reopen an allocation decision held for the round's publication: the decision step becomes active again with its outcome cleared, and the proposal counts as undecided until it is decided anew (path: uuid | request body)
- `proposal_proposals_request_changes` POST `/api/proposal-proposals/{uuid}/request_changes/` — Send a proposal in review back to its applicant to change the parts named, at a step that allows it (path: uuid | request body)
- `proposal_proposals_request_extension` POST `/api/proposal-proposals/{uuid}/request_extension/` — Request an extension of an accepted proposal's allocation: opens an extension run on the call's extension steps (path: uuid | request body)
- `proposal_proposals_resources_list` GET `/api/proposal-proposals/{uuid}/resources/` — List resources for a proposal (path: uuid)
- `proposal_proposals_resources_set` POST `/api/proposal-proposals/{uuid}/resources/` — Create resource for a proposal (path: uuid | request body)
- `proposal_proposals_resources_retrieve` GET `/api/proposal-proposals/{uuid}/resources/{obj_uuid}/` (path: obj_uuid, uuid)
- `proposal_proposals_resources_update` PUT `/api/proposal-proposals/{uuid}/resources/{obj_uuid}/` (path: obj_uuid, uuid | request body)
- `proposal_proposals_resources_partial_update` PATCH `/api/proposal-proposals/{uuid}/resources/{obj_uuid}/` (path: obj_uuid, uuid | request body)
- `proposal_proposals_resources_destroy` DELETE `/api/proposal-proposals/{uuid}/resources/{obj_uuid}/` (path: obj_uuid, uuid)
- `proposal_proposals_resource_checklist_retrieve` GET `/api/proposal-proposals/{uuid}/resources/{obj_uuid}/checklist/` — The questions the call offering asks of this resource request, with the request's answers (path: obj_uuid, uuid | 1 query param)
- `proposal_proposals_resource_completion_status_retrieve` GET `/api/proposal-proposals/{uuid}/resources/{obj_uuid}/completion_status/` — How far this resource request's answers to its call offering's questions are: completed, percentage, unanswered required questions (path: obj_uuid, uuid)
- `proposal_proposals_resource_purchase_order_set` POST `/api/proposal-proposals/{uuid}/resources/{obj_uuid}/purchase_order/` — Upload or replace the purchase order of a requested resource (path: obj_uuid, uuid | request body)
- `proposal_proposals_resource_purchase_order_delete` DELETE `/api/proposal-proposals/{uuid}/resources/{obj_uuid}/purchase_order/` — Remove the purchase order of a requested resource (path: obj_uuid, uuid)
- `proposal_proposals_resource_submit_answers` POST `/api/proposal-proposals/{uuid}/resources/{obj_uuid}/submit_answers/` — Answer the questions the call offering asks of this resource request (path: obj_uuid, uuid | request body)
- `proposal_proposals_resource_upload_answer_file` POST `/api/proposal-proposals/{uuid}/resources/{obj_uuid}/upload_answer_file/` — Upload one file for a file question the call offering asks of this resource request, apart from the answers, for resource_submit_answers to name by the stored_file_id returned (path: obj_uuid, uuid | request body)
- `proposal_proposals_resubmission_candidates_list` GET `/api/proposal-proposals/{uuid}/resubmission_candidates/` — The earlier proposals the caller may name as the one this draft resubmits: those they manage, of the same call or one of its predecessors, whose evaluation ended without an award and whose result is out (path: uuid | 23 query params)
- `proposal_proposals_return_contribution` POST `/api/proposal-proposals/{uuid}/return_contribution/` — Return the submitted contribution of a step others approve to its author, saying what to change (path: uuid | request body)
- `proposal_proposals_review_resubmission` POST `/api/proposal-proposals/{uuid}/review_resubmission/` — Confirm that the proposal resubmits the earlier one its applicant names, or clear the link (path: uuid | request body)
- `proposal_proposals_reviewer_suggestion_candidates_list` GET `/api/proposal-proposals/{uuid}/reviewer_suggestion_candidates/` — Registered users the caller may suggest as reviewers: those with a published reviewer profile and those in the call's reviewer pool, at most 20, never with their e-mail address (path: uuid | 1 query param)
- `proposal_proposals_revoke_role_assignment` POST `/api/proposal-proposals/{uuid}/revoke_role_assignment/` — Take an evaluator role away (path: uuid | request body)
- `proposal_proposals_role_assignment_candidates_list` GET `/api/proposal-proposals/{uuid}/role_assignment_candidates/` — Users who may hold the role on the proposal by its eligibility, at most 50 (10 for a role any user may hold), with whether they can be assigned: a conflict of interest on record or another evaluator role on the proposal rules them out, and to staff and those overseeing the call the conflict's type and evidence come with it (conflict_type, conflict_reason) (path: uuid | 2 query params)
- `proposal_proposals_role_assignments_list` GET `/api/proposal-proposals/{uuid}/role_assignments/` — Who holds the call's evaluator roles on the proposal (path: uuid | 1 query param)
- `proposal_proposals_role_assignments_set` POST `/api/proposal-proposals/{uuid}/role_assignments/` — Assign an evaluator role on the proposal (path: uuid | request body)
- `proposal_proposals_run_administrative_checks` POST `/api/proposal-proposals/{uuid}/run_administrative_checks/` — Run the proposal's automatic administrative checks again (path: uuid)
- `proposal_proposals_runs_list` GET `/api/proposal-proposals/{uuid}/runs/` — The accepted proposal's extension requests and final report, oldest first (path: uuid)
- `proposal_proposals_runs_retrieve` GET `/api/proposal-proposals/{uuid}/runs/{obj_uuid}/` — Read an extension request or final report, or change what an open extension asks for -- the proposal's team, while its request step runs -- or grants: whoever completes its decision, while that runs (path: obj_uuid, uuid)
- `proposal_proposals_runs_partial_update` PATCH `/api/proposal-proposals/{uuid}/runs/{obj_uuid}/` — Read an extension request or final report, or change what an open extension asks for -- the proposal's team, while its request step runs -- or grants: whoever completes its decision, while that runs (path: obj_uuid, uuid | request body)
- `proposal_proposals_set_awarded_duration` POST `/api/proposal-proposals/{uuid}/set_awarded_duration/` — Set the project length the award grants, from the call's allowed_duration_months (path: uuid | request body)
- `proposal_proposals_set_evaluation_track` POST `/api/proposal-proposals/{uuid}/set_evaluation_track/` — Move the proposal to another evaluation track of its call, with a reason (path: uuid | request body)
- `proposal_proposals_set_panel` POST `/api/proposal-proposals/{uuid}/set_panel/` — Move the proposal to another panel of its call, or off any panel (path: uuid | request body)
- `proposal_proposals_set_resubmission` POST `/api/proposal-proposals/{uuid}/set_resubmission/` — Name the earlier proposal this draft resubmits, or none (path: uuid | request body)
- `proposal_proposals_set_role_lead` POST `/api/proposal-proposals/{uuid}/set_role_lead/` — Mark a holder as the lead of their role, in place of any other (path: uuid | request body)
- `proposal_proposals_step_checklist_responses_list` GET `/api/proposal-proposals/{uuid}/step-checklist-responses/` — List the contributions to a workflow step with their checklist answers, for the threaded view of the step: one entry per contribution (per person or per requested offering) the caller may read (path: uuid | 25 query params)
- `proposal_proposals_step_checklist_retrieve` GET `/api/proposal-proposals/{uuid}/step-checklist/` — Get a workflow step's checklist with questions and answers (path: uuid | 4 query params)
- `proposal_proposals_step_inputs_list` GET `/api/proposal-proposals/{uuid}/step_inputs/` — What the input steps of one of the proposal's workflow steps produced: their contributions with answers, reviews and outcome (path: uuid | 24 query params)
- `proposal_proposals_submit_step_checklist_answers` POST `/api/proposal-proposals/{uuid}/submit-step-checklist-answers/` — Submit answers to a workflow step's checklist (path: uuid | 3 query params | request body)
- `proposal_proposals_submit` POST `/api/proposal-proposals/{uuid}/submit/` — Submit a proposal (path: uuid)
- `proposal_proposals_submit_answers` POST `/api/proposal-proposals/{uuid}/submit_answers/` — Submit checklist answers (path: uuid | request body)
- `proposal_proposals_submit_changes` POST `/api/proposal-proposals/{uuid}/submit_changes/` — Submit the changes requested of the applicant, every open request at once: several steps of a stage may each have asked (path: uuid | 23 query params)
- `proposal_proposals_submit_contribution` POST `/api/proposal-proposals/{uuid}/submit_contribution/` — Submit a contribution to a workflow step with its outcome (path: uuid | request body)
- `proposal_proposals_suggested_reviewers_list` GET `/api/proposal-proposals/{uuid}/suggested_reviewers/` — The reviewers the proposal's evaluators suggested, merged per suggested person, with who suggested them, where each stands and the conflicts of interest known (path: uuid)
- `proposal_proposals_unlockable_parts_retrieve` GET `/api/proposal-proposals/{uuid}/unlockable_parts/` — The parts of the proposal a request for changes may unlock: the Project details fields the call collects, and its documents, requested resources, team and compliance answers (path: uuid | 1 query param)
- `proposal_proposals_update_project_details` POST `/api/proposal-proposals/{uuid}/update_project_details/` — Update project details of a proposal (path: uuid | request body)
- `proposal_proposals_update_user` POST `/api/proposal-proposals/{uuid}/update_user/` — Update a user's role expiration (path: uuid | request body)
- `proposal_proposals_upload_step_checklist_answer_file` POST `/api/proposal-proposals/{uuid}/upload-step-checklist-answer-file/` — Upload one file for a file question of a workflow step's checklist, apart from the answers, for submit-step-checklist-answers to name by the stored_file_id returned (path: uuid | 3 query params | request body)
- `proposal_proposals_upload_answer_file` POST `/api/proposal-proposals/{uuid}/upload_answer_file/` — Upload one file for a FILE or MULTIPLE_FILES question, apart from the answers (path: uuid | request body)
- `proposal_proposals_withdraw` POST `/api/proposal-proposals/{uuid}/withdraw/` — Withdraw a submitted proposal from evaluation, at its applicant's request (path: uuid | request body)
- `proposal_proposals_withdraw_reviewer_suggestion` POST `/api/proposal-proposals/{uuid}/withdraw_reviewer_suggestion/` — Take back one's own reviewer suggestion while it is pending and the step collecting it is active (path: uuid | request body)
- `proposal_proposals_withdraw_run` POST `/api/proposal-proposals/{uuid}/withdraw_run/` — Call off the open extension request or final report (path: uuid | request body)
- `proposal_proposals_workflow_mails_list` GET `/api/proposal-proposals/{uuid}/workflow-mails/` — Workflow mail of the proposal, as sent (path: uuid | 1 query param)
- `proposal_proposals_workflow_timeline_retrieve` GET `/api/proposal-proposals/{uuid}/workflow-timeline/` — Timeline of the proposal's workflow (path: uuid)
- `proposal_proposals_workflow_states_list` GET `/api/proposal-proposals/{uuid}/workflow_states/` — List all workflow step instances for this proposal (path: uuid | 23 query params)

## proposal-protected-calls
Module: `waldur_api_client.api.proposal_protected_calls`

- `proposal_protected_calls_list` GET `/api/proposal-protected-calls/` (13 query params)
- `proposal_protected_calls_count` HEAD `/api/proposal-protected-calls/` — Get number of items in the collection matching the request parameters (12 query params)
- `proposal_protected_calls_create` POST `/api/proposal-protected-calls/` (request body)
- `proposal_protected_calls_administrative_check_catalog_list` GET `/api/proposal-protected-calls/administrative_check_catalog/` — List the automatic administrative checks a call may run (administrative_checks): their keys, what each checks and the parameters it takes (12 query params)
- `proposal_protected_calls_administrative_check_catalog_count` HEAD `/api/proposal-protected-calls/administrative_check_catalog/` — Get number of items in the collection matching the request parameters (12 query params)
- `proposal_protected_calls_available_compliance_checklists_list` GET `/api/proposal-protected-calls/available_compliance_checklists/` — Get available compliance checklists for call creation/editing (14 query params)
- `proposal_protected_calls_available_compliance_checklists_count` HEAD `/api/proposal-protected-calls/available_compliance_checklists/` — Get number of items in the collection matching the request parameters (14 query params)
- `proposal_protected_calls_dashboard_stats_retrieve` GET `/api/proposal-protected-calls/dashboard-stats/` — Get call manager dashboard stats (no params)
- `proposal_protected_calls_import_call` POST `/api/proposal-protected-calls/import_call/` — Import call configuration (request body)
- `proposal_protected_calls_step_checklists_list` GET `/api/proposal-protected-calls/step_checklists/` — List checklists that can be attached to a workflow step (WORKFLOW_STEP-typed) (13 query params)
- `proposal_protected_calls_step_checklists_count` HEAD `/api/proposal-protected-calls/step_checklists/` — Get number of items in the collection matching the request parameters (13 query params)
- `proposal_protected_calls_workflow_step_kinds_list` GET `/api/proposal-protected-calls/workflow_step_kinds/` — List the kinds a call's workflow steps are made of: their outcome sets, default completer and the step fields that apply to them (12 query params)
- `proposal_protected_calls_workflow_step_kinds_count` HEAD `/api/proposal-protected-calls/workflow_step_kinds/` — Get number of items in the collection matching the request parameters (12 query params)
- `proposal_protected_calls_retrieve` GET `/api/proposal-protected-calls/{uuid}/` (path: uuid | 1 query param)
- `proposal_protected_calls_update` PUT `/api/proposal-protected-calls/{uuid}/` (path: uuid | request body)
- `proposal_protected_calls_partial_update` PATCH `/api/proposal-protected-calls/{uuid}/` (path: uuid | request body)
- `proposal_protected_calls_destroy` DELETE `/api/proposal-protected-calls/{uuid}/` (path: uuid)
- `proposal_protected_calls_activate` POST `/api/proposal-protected-calls/{uuid}/activate/` — Activate a call (path: uuid)
- `proposal_protected_calls_add_user` POST `/api/proposal-protected-calls/{uuid}/add_user/` — Grant a role to a user (path: uuid | request body)
- `proposal_protected_calls_affinity_matrix_retrieve` GET `/api/proposal-protected-calls/{uuid}/affinity-matrix/` — Get affinity matrix for reviewer-proposal matching (path: uuid | 1 query param)
- `proposal_protected_calls_apply_template` POST `/api/proposal-protected-calls/{uuid}/apply_template/` — Replace the call's workflow with a template's (path: uuid | request body)
- `proposal_protected_calls_archive` POST `/api/proposal-protected-calls/{uuid}/archive/` — Archive a call (path: uuid | request body)
- `proposal_protected_calls_assignment_configuration_retrieve` GET `/api/proposal-protected-calls/{uuid}/assignment-configuration/` — Get or update the call's assignment settings: the response window of review assignments, reminders and reassignment (path: uuid)
- `proposal_protected_calls_assignment_configuration_partial_update` PATCH `/api/proposal-protected-calls/{uuid}/assignment-configuration/` — Get or update the call's assignment settings: the response window of review assignments, reminders and reassignment (path: uuid | request body)
- `proposal_protected_calls_assignment_summary_retrieve` GET `/api/proposal-protected-calls/{uuid}/assignment-summary/` — Who holds a round's panel-based evaluator roles, per panel (path: uuid | 2 query params)
- `proposal_protected_calls_attach_documents` POST `/api/proposal-protected-calls/{uuid}/attach_documents/` — Attach documents to call (path: uuid | request body)
- `proposal_protected_calls_calendar_retrieve` GET `/api/proposal-protected-calls/{uuid}/calendar/` — The call's calendar (path: uuid | 3 query params)
- `proposal_protected_calls_coi_configuration_retrieve` GET `/api/proposal-protected-calls/{uuid}/coi-configuration/` — Get COI configuration for this call (path: uuid)
- `proposal_protected_calls_coi_configuration_partial_update` PATCH `/api/proposal-protected-calls/{uuid}/coi-configuration/` — Get COI configuration for this call (path: uuid | request body)
- `proposal_protected_calls_compliance_overview_retrieve` GET `/api/proposal-protected-calls/{uuid}/compliance_overview/` — Get compliance overview for call manager showing all proposals and their compliance status (path: uuid)
- `proposal_protected_calls_compute_affinities` POST `/api/proposal-protected-calls/{uuid}/compute-affinities/` — Compute affinity scores for all reviewer-proposal pairs (path: uuid)
- `proposal_protected_calls_conflict_summary_retrieve` GET `/api/proposal-protected-calls/{uuid}/conflict-summary/` — Get summary statistics of conflicts for this call (path: uuid)
- `proposal_protected_calls_conflicts_list` GET `/api/proposal-protected-calls/{uuid}/conflicts/` — List all conflicts of interest detected for this call (path: uuid | 12 query params)
- `proposal_protected_calls_create_manual_assignment` POST `/api/proposal-protected-calls/{uuid}/create-manual-assignment/` — Create a manual assignment batch for a specific reviewer (path: uuid | request body)
- `proposal_protected_calls_decidable_workflow_steps` POST `/api/proposal-protected-calls/{uuid}/decidable_workflow_steps/` — The decision steps the selected proposals of the call stand on that decide_workflow_steps takes, each with its outcomes and the proposals standing on it that the caller may act on, the largest group first (path: uuid | 12 query params | request body)
- `proposal_protected_calls_decide_workflow_steps` POST `/api/proposal-protected-calls/{uuid}/decide_workflow_steps/` — Decide one decision step for many proposals of the call at once, with one outcome and reason (path: uuid | request body)
- `proposal_protected_calls_delete_user` POST `/api/proposal-protected-calls/{uuid}/delete_user/` — Revoke a role from a user (path: uuid | request body)
- `proposal_protected_calls_detach_documents` POST `/api/proposal-protected-calls/{uuid}/detach_documents/` — Detach documents from call (path: uuid | request body)
- `proposal_protected_calls_detect_conflicts` POST `/api/proposal-protected-calls/{uuid}/detect-conflicts/` — Trigger automated COI detection for all reviewer-proposal pairs (path: uuid | request body)
- `proposal_protected_calls_duplicate` POST `/api/proposal-protected-calls/{uuid}/duplicate/` — Duplicate a call (path: uuid | request body)
- `proposal_protected_calls_expert_availability_list` GET `/api/proposal-protected-calls/{uuid}/expert-availability/` — The experts' availability for a round (path: uuid | 2 query params)
- `proposal_protected_calls_export_assignment_summary` GET `/api/proposal-protected-calls/{uuid}/export-assignment-summary/` — Export who holds a round's panel-based evaluator roles (path: uuid | 3 query params)
- `proposal_protected_calls_export_evaluations` GET `/api/proposal-protected-calls/{uuid}/export-evaluations/` — Download the call's step contributions as CSV or as an Excel workbook, one row per proposal and contribution: individual and consolidated reports, technical assessments and every other contribution to a step, with its outcome, conditions, comment and one column per question of the step's form (path: uuid | 6 query params)
- `proposal_protected_calls_export_panel_sheet` GET `/api/proposal-protected-calls/{uuid}/export-panel-sheet/` — Download a panel's evaluation sheet: one row per proposal routed to the panel, with the amounts it requests, its review scores and their average per criterion, the outcome of each assessment step and the technical assessment of each requested offering (path: uuid | 3 query params)
- `proposal_protected_calls_export_proposals` GET `/api/proposal-protected-calls/{uuid}/export-proposals/` — Download the call's proposals as CSV or as an Excel workbook, one row per proposal, with one column per requested offering component (path: uuid | 8 query params)
- `proposal_protected_calls_export_reviews` GET `/api/proposal-protected-calls/{uuid}/export-reviews/` — Download the call's reviews as CSV or as an Excel workbook, one row per review (path: uuid | 8 query params)
- `proposal_protected_calls_export_call` POST `/api/proposal-protected-calls/{uuid}/export_call/` — Export call configuration (path: uuid | request body)
- `proposal_protected_calls_extend_contributions` POST `/api/proposal-protected-calls/{uuid}/extend_contributions/` — Give several open contributions to the call's proposals one due date, later than the deadline of each one's step: one evaluator's contributions on selected proposals, say (path: uuid | request body)
- `proposal_protected_calls_generate_assignments` POST `/api/proposal-protected-calls/{uuid}/generate-assignments/` — Generate assignment batches for reviewers (path: uuid | request body)
- `proposal_protected_calls_generate_suggestions` POST `/api/proposal-protected-calls/{uuid}/generate-suggestions/` — Generate reviewer suggestions with configurable matching source (path: uuid | request body)
- `proposal_protected_calls_import_assignments` POST `/api/proposal-protected-calls/{uuid}/import-assignments/` — Assign proposals of a round to reviewers from a CSV file with a header row: reviewer_email, and proposal_slug or proposal_uuid (path: uuid | request body)
- `proposal_protected_calls_invite_by_email` POST `/api/proposal-protected-calls/{uuid}/invite-by-email/` — Invite a reviewer by email address (path: uuid | request body)
- `proposal_protected_calls_list_users_list` GET `/api/proposal-protected-calls/{uuid}/list_users/` — List users and their roles in a scope (path: uuid | 11 query params)
- `proposal_protected_calls_list_users_count` HEAD `/api/proposal-protected-calls/{uuid}/list_users/` — List users and their roles in a scope (path: uuid | 11 query params)
- `proposal_protected_calls_matching_configuration_retrieve` GET `/api/proposal-protected-calls/{uuid}/matching-configuration/` — Get or update matching configuration for this call (path: uuid)
- `proposal_protected_calls_matching_configuration_partial_update` PATCH `/api/proposal-protected-calls/{uuid}/matching-configuration/` — Get or update matching configuration for this call (path: uuid | request body)
- `proposal_protected_calls_notification_mail_types_list` GET `/api/proposal-protected-calls/{uuid}/notification_mail_types/` — Mail types the call may word itself (path: uuid)
- `proposal_protected_calls_notification_overrides_list` GET `/api/proposal-protected-calls/{uuid}/notification_overrides/` — The call's own wording of the mail it sends (path: uuid)
- `proposal_protected_calls_notification_overrides_set` POST `/api/proposal-protected-calls/{uuid}/notification_overrides/` — Word a mail of the call itself: subject, text body and HTML body, replacing the portal's wording for that mail on this call (path: uuid | request body)
- `proposal_protected_calls_notification_overrides_retrieve` GET `/api/proposal-protected-calls/{uuid}/notification_overrides/{obj_uuid}/` (path: obj_uuid, uuid)
- `proposal_protected_calls_notification_overrides_update` PUT `/api/proposal-protected-calls/{uuid}/notification_overrides/{obj_uuid}/` (path: obj_uuid, uuid | request body)
- `proposal_protected_calls_notification_overrides_partial_update` PATCH `/api/proposal-protected-calls/{uuid}/notification_overrides/{obj_uuid}/` (path: obj_uuid, uuid | request body)
- `proposal_protected_calls_notification_overrides_destroy` DELETE `/api/proposal-protected-calls/{uuid}/notification_overrides/{obj_uuid}/` (path: obj_uuid, uuid)
- `proposal_protected_calls_notification_preview_retrieve` GET `/api/proposal-protected-calls/{uuid}/notification_preview/` — Preview a mail of the call (path: uuid | 8 query params)
- `proposal_protected_calls_notification_preview_draft` POST `/api/proposal-protected-calls/{uuid}/notification_preview_draft/` — Preview a draft of the call's wording of a mail (path: uuid | request body)
- `proposal_protected_calls_notification_preview_send` POST `/api/proposal-protected-calls/{uuid}/notification_preview_send/` — Mail a preview of a mail of the call to oneself (path: uuid | request body)
- `proposal_protected_calls_notification_settings_list` GET `/api/proposal-protected-calls/{uuid}/notification_settings/` — Every mail the call may switch off, and whether it is sent (path: uuid)
- `proposal_protected_calls_notification_settings_set` PUT `/api/proposal-protected-calls/{uuid}/notification_settings/` — Switch one mail of the call off, or on again (path: uuid | request body)
- `proposal_protected_calls_notify_proposals` POST `/api/proposal-protected-calls/{uuid}/notify-proposals/` — Email the applicants or the reviewers of selected proposals of this call (path: uuid | request body)
- `proposal_protected_calls_offering_components_list` GET `/api/proposal-protected-calls/{uuid}/offering_components/` — List the call's component rules: per component of a call offering, what a proposal may request of it (path: uuid)
- `proposal_protected_calls_offering_components_set` POST `/api/proposal-protected-calls/{uuid}/offering_components/` — Set what a proposal may request of a component of a call offering: one billed by its limit that the offering's plan prices (path: uuid | request body)
- `proposal_protected_calls_offering_components_retrieve` GET `/api/proposal-protected-calls/{uuid}/offering_components/{obj_uuid}/` (path: obj_uuid, uuid)
- `proposal_protected_calls_offering_components_update` PUT `/api/proposal-protected-calls/{uuid}/offering_components/{obj_uuid}/` (path: obj_uuid, uuid | request body)
- `proposal_protected_calls_offering_components_partial_update` PATCH `/api/proposal-protected-calls/{uuid}/offering_components/{obj_uuid}/` (path: obj_uuid, uuid | request body)
- `proposal_protected_calls_offering_components_destroy` DELETE `/api/proposal-protected-calls/{uuid}/offering_components/{obj_uuid}/` (path: obj_uuid, uuid)
- `proposal_protected_calls_offerings_list` GET `/api/proposal-protected-calls/{uuid}/offerings/` — List offerings for a call (path: uuid | 1 query param)
- `proposal_protected_calls_offerings_set` POST `/api/proposal-protected-calls/{uuid}/offerings/` — Create offering for a call (path: uuid | request body)
- `proposal_protected_calls_offerings_retrieve` GET `/api/proposal-protected-calls/{uuid}/offerings/{obj_uuid}/` (path: obj_uuid, uuid)
- `proposal_protected_calls_offerings_update` PUT `/api/proposal-protected-calls/{uuid}/offerings/{obj_uuid}/` (path: obj_uuid, uuid | request body)
- `proposal_protected_calls_offerings_partial_update` PATCH `/api/proposal-protected-calls/{uuid}/offerings/{obj_uuid}/` (path: obj_uuid, uuid | request body)
- `proposal_protected_calls_offerings_destroy` DELETE `/api/proposal-protected-calls/{uuid}/offerings/{obj_uuid}/` (path: obj_uuid, uuid)
- `proposal_protected_calls_offering_contact_email` POST `/api/proposal-protected-calls/{uuid}/offerings/{obj_uuid}/contact_email/` — Set where the provider of a call offering is reached about its awards, in any state of the offering; empty for the offering's managers (path: obj_uuid, uuid | request body)
- `proposal_protected_calls_offering_optional_to_accept` POST `/api/proposal-protected-calls/{uuid}/offerings/{obj_uuid}/optional_to_accept/` — Choose whether applicants may decline what is awarded on a call offering while accepting the rest of their award, in any state of the offering (path: obj_uuid, uuid | request body)
- `proposal_protected_calls_offering_request_checklist` POST `/api/proposal-protected-calls/{uuid}/offerings/{obj_uuid}/request_checklist/` — Choose the form asked on each resource request for a call offering, in any state of the offering -- a resource_request checklist, or null to ask nothing (path: obj_uuid, uuid | request body)
- `proposal_protected_calls_offering_rounds` POST `/api/proposal-protected-calls/{uuid}/offerings/{obj_uuid}/rounds/` — Choose the rounds whose proposals may request a call offering, in any state of the offering; an empty list opens it to every round (path: obj_uuid, uuid | request body)
- `proposal_protected_calls_offering_single_request_per_proposal` POST `/api/proposal-protected-calls/{uuid}/offerings/{obj_uuid}/single_request_per_proposal/` — Choose whether a proposal may hold at most one request for a call offering, in any state of the offering (path: obj_uuid, uuid | request body)
- `proposal_protected_calls_panels_list` GET `/api/proposal-protected-calls/{uuid}/panels/` — List the call's panels: the science domains each covers, its chair and members (path: uuid)
- `proposal_protected_calls_panels_set` POST `/api/proposal-protected-calls/{uuid}/panels/` — Add a panel to the call (path: uuid | request body)
- `proposal_protected_calls_panels_retrieve` GET `/api/proposal-protected-calls/{uuid}/panels/{obj_uuid}/` (path: obj_uuid, uuid)
- `proposal_protected_calls_panels_update` PUT `/api/proposal-protected-calls/{uuid}/panels/{obj_uuid}/` (path: obj_uuid, uuid | request body)
- `proposal_protected_calls_panels_partial_update` PATCH `/api/proposal-protected-calls/{uuid}/panels/{obj_uuid}/` (path: obj_uuid, uuid | request body)
- `proposal_protected_calls_panels_destroy` DELETE `/api/proposal-protected-calls/{uuid}/panels/{obj_uuid}/` (path: obj_uuid, uuid)
- `proposal_protected_calls_people_list` GET `/api/proposal-protected-calls/{uuid}/people/` — List the call's people and their positions (path: uuid | 5 query params)
- `proposal_protected_calls_people_count` HEAD `/api/proposal-protected-calls/{uuid}/people/` — List the call's people and their positions (path: uuid | 5 query params)
- `proposal_protected_calls_proposal_roles_list` GET `/api/proposal-protected-calls/{uuid}/proposal_roles/` — List the evaluator roles the call gives on its proposals, such as a lead and a second rapporteur (path: uuid)
- `proposal_protected_calls_proposal_roles_set` POST `/api/proposal-protected-calls/{uuid}/proposal_roles/` — Add an evaluator role to the call (path: uuid | request body)
- `proposal_protected_calls_proposal_roles_retrieve` GET `/api/proposal-protected-calls/{uuid}/proposal_roles/{obj_uuid}/` (path: obj_uuid, uuid)
- `proposal_protected_calls_proposal_roles_update` PUT `/api/proposal-protected-calls/{uuid}/proposal_roles/{obj_uuid}/` (path: obj_uuid, uuid | request body)
- `proposal_protected_calls_proposal_roles_partial_update` PATCH `/api/proposal-protected-calls/{uuid}/proposal_roles/{obj_uuid}/` (path: obj_uuid, uuid | request body)
- `proposal_protected_calls_proposal_roles_destroy` DELETE `/api/proposal-protected-calls/{uuid}/proposal_roles/{obj_uuid}/` (path: obj_uuid, uuid)
- `proposal_protected_calls_proposals_compliance_answers_list` GET `/api/proposal-protected-calls/{uuid}/proposals/{proposal_uuid}/compliance-answers/` — Get detailed compliance answers for a specific proposal (call managers only) (path: proposal_uuid, uuid | 12 query params)
- `proposal_protected_calls_proposed_assignments_list` GET `/api/proposal-protected-calls/{uuid}/proposed-assignments/` — Get proposed reviewer-proposal assignments (path: uuid | 12 query params)
- `proposal_protected_calls_reports_budgets_retrieve` GET `/api/proposal-protected-calls/{uuid}/reports/budgets/` — Per resource pool, and per component awarded or asked for without one: what it offers, what was requested, awarded and remains, and what proposals still waiting for their decision ask of it (path: uuid | 3 query params)
- `proposal_protected_calls_reports_portfolio_retrieve` GET `/api/proposal-protected-calls/{uuid}/reports/portfolio/` — Per call and round: proposals submitted, the outcome mix, the success rate (accepted out of decided) and the mean overall score of the submitted reviews; with submissions per month (path: uuid | 3 query params)
- `proposal_protected_calls_reports_reviewers_retrieve` GET `/api/proposal-protected-calls/{uuid}/reports/reviewers/` — Per reviewer of the proposals: assignments sent and how they were answered, reviews by state and overdue, the median days to answer and to review, and the mean score given (path: uuid | 3 query params)
- `proposal_protected_calls_reports_rounds_retrieve` GET `/api/proposal-protected-calls/{uuid}/reports/rounds/` — Per round: the days from its cut-off to the evaluation, deciding, the results' publication and their adoption, and how late the results came against its allocation date (path: uuid | 3 query params)
- `proposal_protected_calls_reports_workflow_retrieve` GET `/api/proposal-protected-calls/{uuid}/reports/workflow/` — Per workflow step, summed over the calls by step key: proposals waiting at it, overdue there, completed late, and the median and 90th percentile days it took; with each call's own figures (path: uuid | 3 query params)
- `proposal_protected_calls_resource_pool_usage_list` GET `/api/proposal-protected-calls/{uuid}/resource_pool_usage/` — The call's resource pools as a matrix: per component rule, a cell for the whole call and one per round, each with what its pool offers and what was requested, awarded and remains (path: uuid)
- `proposal_protected_calls_resource_pools_list` GET `/api/proposal-protected-calls/{uuid}/resource_pools/` — List the call's resource pools: per component rule, how much the call awards over the whole call or one round (path: uuid)
- `proposal_protected_calls_resource_pools_set` POST `/api/proposal-protected-calls/{uuid}/resource_pools/` — Add a resource pool to a component rule of the call: for the whole call (no round) or one round (path: uuid | request body)
- `proposal_protected_calls_resource_pools_retrieve` GET `/api/proposal-protected-calls/{uuid}/resource_pools/{obj_uuid}/` (path: obj_uuid, uuid)
- `proposal_protected_calls_resource_pools_update` PUT `/api/proposal-protected-calls/{uuid}/resource_pools/{obj_uuid}/` (path: obj_uuid, uuid | request body)
- `proposal_protected_calls_resource_pools_partial_update` PATCH `/api/proposal-protected-calls/{uuid}/resource_pools/{obj_uuid}/` (path: obj_uuid, uuid | request body)
- `proposal_protected_calls_resource_pools_destroy` DELETE `/api/proposal-protected-calls/{uuid}/resource_pools/{obj_uuid}/` (path: obj_uuid, uuid)
- `proposal_protected_calls_resource_templates_list` GET `/api/proposal-protected-calls/{uuid}/resource_templates/` — List resource templates for a call (path: uuid)
- `proposal_protected_calls_resource_templates_set` POST `/api/proposal-protected-calls/{uuid}/resource_templates/` — Create resource template for a call (path: uuid | request body)
- `proposal_protected_calls_resource_templates_retrieve` GET `/api/proposal-protected-calls/{uuid}/resource_templates/{obj_uuid}/` (path: obj_uuid, uuid)
- `proposal_protected_calls_resource_templates_update` PUT `/api/proposal-protected-calls/{uuid}/resource_templates/{obj_uuid}/` (path: obj_uuid, uuid | request body)
- `proposal_protected_calls_resource_templates_partial_update` PATCH `/api/proposal-protected-calls/{uuid}/resource_templates/{obj_uuid}/` (path: obj_uuid, uuid | request body)
- `proposal_protected_calls_resource_templates_destroy` DELETE `/api/proposal-protected-calls/{uuid}/resource_templates/{obj_uuid}/` (path: obj_uuid, uuid)
- `proposal_protected_calls_review_proposal_compliance` POST `/api/proposal-protected-calls/{uuid}/review_proposal_compliance/` — Mark proposal compliance as reviewed by call manager (path: uuid | request body)
- `proposal_protected_calls_reviewer_pool_list` GET `/api/proposal-protected-calls/{uuid}/reviewer-pool/` — List reviewer pool members for a call (path: uuid)
- `proposal_protected_calls_invite_reviewers` POST `/api/proposal-protected-calls/{uuid}/reviewer-pool/` — Invite reviewers to join the call's reviewer pool (path: uuid | 12 query params | request body)
- `proposal_protected_calls_rounds_bulk_set` POST `/api/proposal-protected-calls/{uuid}/rounds-bulk-set/` — Create multiple rounds on a call at a fixed cadence (path: uuid | 12 query params | request body)
- `proposal_protected_calls_rounds_list` GET `/api/proposal-protected-calls/{uuid}/rounds/` — List rounds for a call (path: uuid)
- `proposal_protected_calls_rounds_set` POST `/api/proposal-protected-calls/{uuid}/rounds/` — Create a round for a call (path: uuid | 2 query params | request body)
- `proposal_protected_calls_rounds_retrieve` GET `/api/proposal-protected-calls/{uuid}/rounds/{obj_uuid}/` (path: obj_uuid, uuid)
- `proposal_protected_calls_rounds_update` PUT `/api/proposal-protected-calls/{uuid}/rounds/{obj_uuid}/` (path: obj_uuid, uuid | request body)
- `proposal_protected_calls_rounds_partial_update` PATCH `/api/proposal-protected-calls/{uuid}/rounds/{obj_uuid}/` (path: obj_uuid, uuid | request body)
- `proposal_protected_calls_rounds_destroy` DELETE `/api/proposal-protected-calls/{uuid}/rounds/{obj_uuid}/` (path: obj_uuid, uuid)
- `proposal_protected_calls_rounds_advance_workflow_step` POST `/api/proposal-protected-calls/{uuid}/rounds/{obj_uuid}/advance_workflow_step/` — Move on every proposal of the round parked on a completed step of manual transition, named by step_uuid or its key, as the manual advance on each proposal would (path: obj_uuid, uuid | request body)
- `proposal_protected_calls_rounds_allocate_in_submission_order` POST `/api/proposal-protected-calls/{uuid}/rounds/{obj_uuid}/allocate_in_submission_order/` — Take the allocation decision of every proposal of an ended round at it, first come first served: in submission order, approve each while its award fits what remains of every budget it draws on; decline those below the decision's quality threshold, and those that no longer fit (or leave them, on_depleted=leave) -- a later, smaller proposal still gets its chance (path: obj_uuid, uuid | request body)
- `proposal_protected_calls_rounds_apply_schedule` POST `/api/proposal-protected-calls/{uuid}/rounds/{obj_uuid}/apply_schedule/` — Move the deadlines of proposals at the round's steps that the round's schedule would now set differently, after the working calendar changed; their reminders are sent again (path: obj_uuid, uuid)
- `proposal_protected_calls_rounds_close` POST `/api/proposal-protected-calls/{uuid}/rounds/{obj_uuid}/close/` (path: obj_uuid, uuid | request body)
- `proposal_protected_calls_rounds_complete` POST `/api/proposal-protected-calls/{uuid}/rounds/{obj_uuid}/complete/` — Close a round whose results have been published (path: obj_uuid, uuid)
- `proposal_protected_calls_rounds_complete_workflow_step` POST `/api/proposal-protected-calls/{uuid}/rounds/{obj_uuid}/complete_workflow_step/` — Complete a call step -- named by step_uuid or its key -- with one outcome for every proposal of the round where that step is active, each as if completed on the proposal: same gates, notifications and ledger (path: obj_uuid, uuid | request body)
- `proposal_protected_calls_rounds_complete_workflow_step_for_selection` POST `/api/proposal-protected-calls/{uuid}/rounds/{obj_uuid}/complete_workflow_step_for_selection/` — Complete an assessment -- named by step_uuid or its key, such as scientific_review -- for a selection of the round's proposals, and start the steps each goes on to (the response to reviews, say) with the deadline due_at: for these proposals alone, in place of the steps' duration and the round's due date for them (path: obj_uuid, uuid | request body)
- `proposal_protected_calls_rounds_open_workflow_step` POST `/api/proposal-protected-calls/{uuid}/rounds/{obj_uuid}/open_workflow_step/` — Open a step run once per round (round_scoped) for the round, named by step_uuid or its key (path: obj_uuid, uuid | request body)
- `proposal_protected_calls_rounds_publish_results` POST `/api/proposal-protected-calls/{uuid}/rounds/{obj_uuid}/publish_results/` — Publish all allocation decisions of an ended round at once: announce every held decision to its applicant and carry it out (path: obj_uuid, uuid | request body)
- `proposal_protected_calls_rounds_record_adoption` POST `/api/proposal-protected-calls/{uuid}/rounds/{obj_uuid}/record_adoption/` — Record that the round's results were adopted: the date, a note and optionally the adopting document (path: obj_uuid, uuid | request body)
- `proposal_protected_calls_rounds_schedule_retrieve` GET `/api/proposal-protected-calls/{uuid}/rounds/{obj_uuid}/schedule/` — The round's step schedule: for every evaluation step its planned start and due date, where the date comes from (the round's fixed due date, the round's duration, or the call's duration), warnings, and the deadlines of proposals at the step the schedule would now set differently (path: obj_uuid, uuid)
- `proposal_protected_calls_rounds_schedule_partial_update` PATCH `/api/proposal-protected-calls/{uuid}/rounds/{obj_uuid}/schedule/` — Set a step's fixed due date or its duration in this round, or clear either (null) to fall back to the next source (path: obj_uuid, uuid | request body)
- `proposal_protected_calls_rounds_set_workflow_step_due_date` POST `/api/proposal-protected-calls/{uuid}/rounds/{obj_uuid}/set_workflow_step_due_date/` — Set when a step of the call is due in this round, for every proposal of it, or clear it (null) to count the step's duration again (path: obj_uuid, uuid | 12 query params | request body)
- `proposal_protected_calls_rounds_start_deciding` POST `/api/proposal-protected-calls/{uuid}/rounds/{obj_uuid}/start_deciding/` — Move an ended round from evaluating to deciding: its proposals have been evaluated and go to the decision body (path: obj_uuid, uuid)
- `proposal_protected_calls_run_workflow_scenarios` POST `/api/proposal-protected-calls/{uuid}/run-workflow-scenarios/` — Run the call's saved scenarios (path: uuid)
- `proposal_protected_calls_save_as_template` POST `/api/proposal-protected-calls/{uuid}/save_as_template/` — Save call configuration as a template (path: uuid | request body)
- `proposal_protected_calls_send_all_assignments` POST `/api/proposal-protected-calls/{uuid}/send-all-assignments/` — Send all draft assignment batches for this call (path: uuid | request body)
- `proposal_protected_calls_send_invitations` POST `/api/proposal-protected-calls/{uuid}/send-invitations/` — Send invitations to all confirmed suggestions: to the round named, on a call whose team is per round (path: uuid | request body)
- `proposal_protected_calls_set_expert_availability` POST `/api/proposal-protected-calls/{uuid}/set-expert-availability/` — Decide whether an expert is available for a round (path: uuid | request body)
- `proposal_protected_calls_start_application_form` POST `/api/proposal-protected-calls/{uuid}/start_application_form/` — Give the call an application form of its own: a copy of a template, a copy of another call's application form, or a blank form (path: uuid | request body)
- `proposal_protected_calls_stats_retrieve` GET `/api/proposal-protected-calls/{uuid}/stats/` — Proposal, review and workflow step counts per call and round (path: uuid)
- `proposal_protected_calls_suggestions_list` GET `/api/proposal-protected-calls/{uuid}/suggestions/` — List all reviewer suggestions for this call with affinity scores (path: uuid | 12 query params)
- `proposal_protected_calls_update_user` POST `/api/proposal-protected-calls/{uuid}/update_user/` — Update a user's role expiration (path: uuid | request body)
- `proposal_protected_calls_workflow_check_retrieve` GET `/api/proposal-protected-calls/{uuid}/workflow-check/` — Check the call's workflow (path: uuid)
- `proposal_protected_calls_workflow_description_retrieve` GET `/api/proposal-protected-calls/{uuid}/workflow-description/` — Describe the call's workflow (path: uuid)
- `proposal_protected_calls_workflow_diff_retrieve` GET `/api/proposal-protected-calls/{uuid}/workflow-diff/` — Compare two workflow versions of the call (path: uuid | 2 query params)
- `proposal_protected_calls_workflow_dry_run` POST `/api/proposal-protected-calls/{uuid}/workflow-dry-run/` — Dry-run the call's workflow (path: uuid | request body)
- `proposal_protected_calls_workflow_paths_retrieve` GET `/api/proposal-protected-calls/{uuid}/workflow-paths/` — Paths the call's proposals took through its workflow (path: uuid | 1 query param)
- `proposal_protected_calls_workflow_progress_retrieve` GET `/api/proposal-protected-calls/{uuid}/workflow-progress/` — Workflow progress of the call's proposals (path: uuid | 1 query param)
- `proposal_protected_calls_workflow_report_retrieve` GET `/api/proposal-protected-calls/{uuid}/workflow-report/` — Download the call's workflow validation as PDF (path: uuid)
- `proposal_protected_calls_workflow_scenarios_retrieve` GET `/api/proposal-protected-calls/{uuid}/workflow-scenarios/` — The call's saved scenarios and their last results (path: uuid)
- `proposal_protected_calls_workflow_versions_list` GET `/api/proposal-protected-calls/{uuid}/workflow-versions/` — List the call's workflow versions (path: uuid | 12 query params)
- `proposal_protected_calls_workflow_versions_retrieve` GET `/api/proposal-protected-calls/{uuid}/workflow-versions/{number}/` — Get one workflow version of the call (path: number, uuid)
- `proposal_protected_calls_workflow_steps_list` GET `/api/proposal-protected-calls/{uuid}/workflow_steps/` — List workflow steps for a call (path: uuid)
- `proposal_protected_calls_workflow_steps_set` POST `/api/proposal-protected-calls/{uuid}/workflow_steps/` — Create or update a workflow step for a call (path: uuid | request body)
- `proposal_protected_calls_workflow_steps_retrieve` GET `/api/proposal-protected-calls/{uuid}/workflow_steps/{obj_uuid}/` (path: obj_uuid, uuid)
- `proposal_protected_calls_workflow_steps_update` PUT `/api/proposal-protected-calls/{uuid}/workflow_steps/{obj_uuid}/` (path: obj_uuid, uuid | request body)
- `proposal_protected_calls_workflow_steps_partial_update` PATCH `/api/proposal-protected-calls/{uuid}/workflow_steps/{obj_uuid}/` (path: obj_uuid, uuid | request body)
- `proposal_protected_calls_workflow_steps_destroy` DELETE `/api/proposal-protected-calls/{uuid}/workflow_steps/{obj_uuid}/` (path: obj_uuid, uuid)
- `proposal_protected_calls_workflow_steps_start_form` POST `/api/proposal-protected-calls/{uuid}/workflow_steps/{obj_uuid}/start_form/` — Give a workflow step a form of the call's own: a copy of a template, a copy of a step's form (of this call, the step itself included, or of another call the user may update), or a blank form (path: obj_uuid, uuid | request body)

## proposal-public-calls
Module: `waldur_api_client.api.proposal_public_calls`

- `proposal_public_calls_list` GET `/api/proposal-public-calls/` (13 query params)
- `proposal_public_calls_count` HEAD `/api/proposal-public-calls/` — Get number of items in the collection matching the request parameters (12 query params)
- `proposal_public_calls_retrieve` GET `/api/proposal-public-calls/{uuid}/` (path: uuid | 2 query params)
- `proposal_public_calls_check_eligibility_retrieve` GET `/api/proposal-public-calls/{uuid}/check_eligibility/` — Check if the current user is eligible to submit proposals to this call (path: uuid)
- `proposal_public_calls_offering_request_checklist_retrieve` GET `/api/proposal-public-calls/{uuid}/offerings/{obj_uuid}/request_checklist/` — The questions an accepted offering of the call asks of each resource request, before any request exists: the shape of a request's checklist answer, with completion null and no existing answers (path: obj_uuid, uuid | 1 query param)

## proposal-rankings
Module: `waldur_api_client.api.proposal_rankings`

- `proposal_rankings_list` GET `/api/proposal-rankings/` (6 query params)
- `proposal_rankings_count` HEAD `/api/proposal-rankings/` — Get number of items in the collection matching the request parameters (6 query params)
- `proposal_rankings_create` POST `/api/proposal-rankings/` (request body)
- `proposal_rankings_export_csv_retrieve` GET `/api/proposal-rankings/export_csv/` — The round's ranking as CSV: one row per ranked proposal, with a recommended:<requested offering uuid>:<component type> column per offering component of the call (2 query params)
- `proposal_rankings_import_csv` POST `/api/proposal-rankings/import_csv/` — Create or update the round's ranking from a CSV in the export's format (request body)
- `proposal_rankings_retrieve` GET `/api/proposal-rankings/{uuid}/` (path: uuid)
- `proposal_rankings_partial_update` PATCH `/api/proposal-rankings/{uuid}/` (path: uuid | request body)
- `proposal_rankings_destroy` DELETE `/api/proposal-rankings/{uuid}/` (path: uuid)

## proposal-requested-offerings
Module: `waldur_api_client.api.proposal_requested_offerings`

- `proposal_requested_offerings_list` GET `/api/proposal-requested-offerings/` (9 query params)
- `proposal_requested_offerings_count` HEAD `/api/proposal-requested-offerings/` — Get number of items in the collection matching the request parameters (9 query params)
- `proposal_requested_offerings_facets_list` GET `/api/proposal-requested-offerings/facets/` — Count the values each filter can still take (12 query params)
- `proposal_requested_offerings_team_slots_list` GET `/api/proposal-requested-offerings/team_slots/` — The open slots of the teams of every offering the caller sees here -- their colleagues' and delegates' as well as their own -- across the calls (9 query params)
- `proposal_requested_offerings_team_slots_count` HEAD `/api/proposal-requested-offerings/team_slots/` — Get number of items in the collection matching the request parameters (9 query params)
- `proposal_requested_offerings_retrieve` GET `/api/proposal-requested-offerings/{uuid}/` (path: uuid)
- `proposal_requested_offerings_accept` POST `/api/proposal-requested-offerings/{uuid}/accept/` — Accept a requested offering (path: uuid)
- `proposal_requested_offerings_cancel` POST `/api/proposal-requested-offerings/{uuid}/cancel/` — Decline the request: the offering does not take part in the call (path: uuid | request body)
- `proposal_requested_offerings_delegate_slots` POST `/api/proposal-requested-offerings/{uuid}/delegate_slots/` — Hand several of the team's open slots to one person, or take them back with a null user_uuid (path: uuid | request body)
- `proposal_requested_offerings_set_default_delegate` POST `/api/proposal-requested-offerings/{uuid}/set_default_delegate/` — Name who the offering's slots are handed to as they open, on steps whose slots may be handed within the team, or nobody with a null user_uuid (path: uuid | request body)
- `proposal_requested_offerings_team_retrieve` GET `/api/proposal-requested-offerings/{uuid}/team/` — The offering's team by name: its managers, who do the team's part of each step, and everyone else with a role on the offering, whom a slot may be handed to (path: uuid)
- `proposal_requested_offerings_team_step_slots_list` GET `/api/proposal-requested-offerings/{uuid}/team_step_slots/` — The team's open slots in the call: per proposal at a step the team has a part in, who holds it and when it is due (path: uuid)
- `proposal_requested_offerings_team_steps_list` GET `/api/proposal-requested-offerings/{uuid}/team_steps/` — The steps of the call's workflow the offering's team acts in: those its offering managers complete, and those each requested offering's team contributes to (path: uuid)

## proposal-requested-resources
Module: `waldur_api_client.api.proposal_requested_resources`

- `proposal_requested_resources_list` GET `/api/proposal-requested-resources/` (13 query params)
- `proposal_requested_resources_count` HEAD `/api/proposal-requested-resources/` — Get number of items in the collection matching the request parameters (13 query params)
- `proposal_requested_resources_retrieve` GET `/api/proposal-requested-resources/{uuid}/` (path: uuid)

## proposal-reviews
Module: `waldur_api_client.api.proposal_reviews`

- `proposal_reviews_list` GET `/api/proposal-reviews/` (13 query params)
- `proposal_reviews_count` HEAD `/api/proposal-reviews/` — Get number of items in the collection matching the request parameters (12 query params)
- `proposal_reviews_create` POST `/api/proposal-reviews/` (request body)
- `proposal_reviews_dashboard_stats_retrieve` GET `/api/proposal-reviews/dashboard-stats/` — Get reviewer dashboard stats and deadlines (no params)
- `proposal_reviews_facets_list` GET `/api/proposal-reviews/facets/` — Count the values each filter can still take (15 query params)
- `proposal_reviews_retrieve` GET `/api/proposal-reviews/{uuid}/` (path: uuid | 1 query param)
- `proposal_reviews_update` PUT `/api/proposal-reviews/{uuid}/` (path: uuid | request body)
- `proposal_reviews_partial_update` PATCH `/api/proposal-reviews/{uuid}/` (path: uuid | request body)
- `proposal_reviews_destroy` DELETE `/api/proposal-reviews/{uuid}/` (path: uuid)
- `proposal_reviews_reject` POST `/api/proposal-reviews/{uuid}/reject/` — Reject a review, changing its state to REJECTED: the reviewer sends back a review they accepted (path: uuid | request body)
- `proposal_reviews_submit` POST `/api/proposal-reviews/{uuid}/submit/` — Submit a review, changing its state to SUBMITTED (path: uuid | request body)

## proposal-role-assignments
Module: `waldur_api_client.api.proposal_role_assignments`

- `proposal_role_assignments_list` GET `/api/proposal-role-assignments/` (6 query params)
- `proposal_role_assignments_count` HEAD `/api/proposal-role-assignments/` — Get number of items in the collection matching the request parameters (6 query params)
- `proposal_role_assignments_retrieve` GET `/api/proposal-role-assignments/{uuid}/` (path: uuid)
- `proposal_role_assignments_confirm_no_conflict` POST `/api/proposal-role-assignments/{uuid}/confirm_no_conflict/` — Confirm having no conflict of interest with the proposal, as the holder of the role (path: uuid)
- `proposal_role_assignments_report_conflict` POST `/api/proposal-role-assignments/{uuid}/report_conflict/` — Report a conflict of interest with the proposal, as the holder of the role, before or after confirming having none (path: uuid | request body)

## proposal-step-discussions
Module: `waldur_api_client.api.proposal_step_discussions`

- `proposal_step_discussions_list` GET `/api/proposal-step-discussions/` (6 query params)
- `proposal_step_discussions_count` HEAD `/api/proposal-step-discussions/` — Get number of items in the collection matching the request parameters (6 query params)
- `proposal_step_discussions_open` POST `/api/proposal-step-discussions/open/` — Open a step's discussion (request body)
- `proposal_step_discussions_startable_list` GET `/api/proposal-step-discussions/startable/` — List the discussions the current user could start (no params)
- `proposal_step_discussions_startable_count` HEAD `/api/proposal-step-discussions/startable/` — List the discussions the current user could start (no params)
- `proposal_step_discussions_retrieve` GET `/api/proposal-step-discussions/{uuid}/` (path: uuid)

## provider-canned-responses
Module: `waldur_api_client.api.provider_canned_responses`

- `provider_canned_responses_list` GET `/api/provider-canned-responses/` (3 query params)
- `provider_canned_responses_count` HEAD `/api/provider-canned-responses/` — Get number of items in the collection matching the request parameters (3 query params)
- `provider_canned_responses_create` POST `/api/provider-canned-responses/` (request body)
- `provider_canned_responses_retrieve` GET `/api/provider-canned-responses/{uuid}/` (path: uuid)
- `provider_canned_responses_update` PUT `/api/provider-canned-responses/{uuid}/` (path: uuid | request body)
- `provider_canned_responses_partial_update` PATCH `/api/provider-canned-responses/{uuid}/` (path: uuid | request body)
- `provider_canned_responses_destroy` DELETE `/api/provider-canned-responses/{uuid}/` (path: uuid)
- `provider_canned_responses_render` POST `/api/provider-canned-responses/{uuid}/render/` — Render a canned response with context variables (path: uuid | request body)

## provider-helpdesks
Module: `waldur_api_client.api.provider_helpdesks`

- `provider_helpdesks_list` GET `/api/provider-helpdesks/` (3 query params)
- `provider_helpdesks_count` HEAD `/api/provider-helpdesks/` — Get number of items in the collection matching the request parameters (3 query params)
- `provider_helpdesks_create` POST `/api/provider-helpdesks/` (request body)
- `provider_helpdesks_retrieve` GET `/api/provider-helpdesks/{uuid}/` (path: uuid)
- `provider_helpdesks_update` PUT `/api/provider-helpdesks/{uuid}/` (path: uuid | request body)
- `provider_helpdesks_partial_update` PATCH `/api/provider-helpdesks/{uuid}/` (path: uuid | request body)
- `provider_helpdesks_destroy` DELETE `/api/provider-helpdesks/{uuid}/` (path: uuid)
- `provider_helpdesks_validate` POST `/api/provider-helpdesks/{uuid}/validate/` — Validate provider helpdesk backend connectivity (path: uuid)

## provider-invoice-items
Module: `waldur_api_client.api.provider_invoice_items`

- `provider_invoice_items_list` GET `/api/provider-invoice-items/` (6 query params)
- `provider_invoice_items_count` HEAD `/api/provider-invoice-items/` — Get number of items in the collection matching the request parameters (6 query params)
- `provider_invoice_items_retrieve` GET `/api/provider-invoice-items/{id}/` (path: id)

## provider-support-users
Module: `waldur_api_client.api.provider_support_users`

- `provider_support_users_list` GET `/api/provider-support-users/` (4 query params)
- `provider_support_users_count` HEAD `/api/provider-support-users/` — Get number of items in the collection matching the request parameters (4 query params)
- `provider_support_users_create` POST `/api/provider-support-users/` (request body)
- `provider_support_users_team_workload_list` GET `/api/provider-support-users/team_workload/` — Get workload for all team members (4 query params)
- `provider_support_users_team_workload_count` HEAD `/api/provider-support-users/team_workload/` — Get workload for all team members (4 query params)
- `provider_support_users_retrieve` GET `/api/provider-support-users/{uuid}/` (path: uuid)
- `provider_support_users_update` PUT `/api/provider-support-users/{uuid}/` (path: uuid | request body)
- `provider_support_users_partial_update` PATCH `/api/provider-support-users/{uuid}/` (path: uuid | request body)
- `provider_support_users_destroy` DELETE `/api/provider-support-users/{uuid}/` (path: uuid)

## provider-tickets
Module: `waldur_api_client.api.provider_tickets`

- `provider_tickets_list` GET `/api/provider-tickets/` (8 query params)
- `provider_tickets_count` HEAD `/api/provider-tickets/` — Get number of items in the collection matching the request parameters (8 query params)
- `provider_tickets_facets_list` GET `/api/provider-tickets/facets/` — Count the values each filter can still take (11 query params)
- `provider_tickets_stats_retrieve` GET `/api/provider-tickets/stats/` — Get statistics for provider tickets (1 query param)
- `provider_tickets_stats_count` HEAD `/api/provider-tickets/stats/` — Get statistics for provider tickets (1 query param)
- `provider_tickets_retrieve` GET `/api/provider-tickets/{uuid}/` (path: uuid)
- `provider_tickets_update` PUT `/api/provider-tickets/{uuid}/` (path: uuid)
- `provider_tickets_partial_update` PATCH `/api/provider-tickets/{uuid}/` (path: uuid)
- `provider_tickets_assign` POST `/api/provider-tickets/{uuid}/assign/` (path: uuid | request body)
- `provider_tickets_claim` POST `/api/provider-tickets/{uuid}/claim/` (path: uuid)
- `provider_tickets_comment` POST `/api/provider-tickets/{uuid}/comment/` (path: uuid | request body)
- `provider_tickets_customer_context_retrieve` GET `/api/provider-tickets/{uuid}/customer_context/` — Get customer context for this ticket (path: uuid)
- `provider_tickets_resolve` POST `/api/provider-tickets/{uuid}/resolve/` (path: uuid)

## public
Module: `waldur_api_client.api.public`

- `public_dr_status_retrieve` GET `/api/public/dr-status/{token}/` (path: token)

## public-maintenance-announcements
Module: `waldur_api_client.api.public_maintenance_announcements`

- `public_maintenance_announcements_list` GET `/api/public-maintenance-announcements/` — List public maintenance announcements (10 query params)
- `public_maintenance_announcements_count` HEAD `/api/public-maintenance-announcements/` — List public maintenance announcements (10 query params)
- `public_maintenance_announcements_retrieve` GET `/api/public-maintenance-announcements/{uuid}/` — Retrieve a public maintenance announcement (path: uuid)

## query
Module: `waldur_api_client.api.query`

- `query` POST `/api/query/` — Execute read-only SQL query (request body)

## rabbitmq-overview
Module: `waldur_api_client.api.rabbitmq_overview`

- `rabbitmq_overview_retrieve` GET `/api/rabbitmq-overview/` — Get RabbitMQ cluster overview statistics (no params)

## rabbitmq-stats
Module: `waldur_api_client.api.rabbitmq_stats`

- `rabbitmq_stats_retrieve` GET `/api/rabbitmq-stats/` — Get RabbitMQ subscription queue statistics (no params)
- `rabbitmq_stats` POST `/api/rabbitmq-stats/` — Purge or delete RabbitMQ subscription queues (request body)

## rabbitmq-user-stats
Module: `waldur_api_client.api.rabbitmq_user_stats`

- `rabbitmq_user_stats_list` GET `/api/rabbitmq-user-stats/` — Get RabbitMQ user connection statistics (no params)

## rabbitmq-vhost-stats
Module: `waldur_api_client.api.rabbitmq_vhost_stats`

- `rabbitmq_vhost_stats_list` GET `/api/rabbitmq-vhost-stats/` (no params)

## rancher-apps
Module: `waldur_api_client.api.rancher_apps`

- `rancher_apps_list` GET `/api/rancher-apps/` (21 query params)
- `rancher_apps_count` HEAD `/api/rancher-apps/` — Get number of items in the collection matching the request parameters (20 query params)
- `rancher_apps_create` POST `/api/rancher-apps/` (request body)
- `rancher_apps_retrieve` GET `/api/rancher-apps/{uuid}/` (path: uuid | 1 query param)
- `rancher_apps_update` PUT `/api/rancher-apps/{uuid}/` (path: uuid | request body)
- `rancher_apps_partial_update` PATCH `/api/rancher-apps/{uuid}/` (path: uuid | request body)
- `rancher_apps_destroy` DELETE `/api/rancher-apps/{uuid}/` (path: uuid)
- `rancher_apps_pull` POST `/api/rancher-apps/{uuid}/pull/` — Synchronize resource state (path: uuid)
- `rancher_apps_set_erred` POST `/api/rancher-apps/{uuid}/set_erred/` — Mark resource as ERRED (path: uuid | request body)
- `rancher_apps_set_ok` POST `/api/rancher-apps/{uuid}/set_ok/` — Mark resource as OK (path: uuid)
- `rancher_apps_unlink` POST `/api/rancher-apps/{uuid}/unlink/` — Unlink resource (path: uuid)

## rancher-catalogs
Module: `waldur_api_client.api.rancher_catalogs`

- `rancher_catalogs_list` GET `/api/rancher-catalogs/` (no params)
- `rancher_catalogs_count` HEAD `/api/rancher-catalogs/` — Get number of items in the collection matching the request parameters (no params)
- `rancher_catalogs_create` POST `/api/rancher-catalogs/` (request body)
- `rancher_catalogs_retrieve` GET `/api/rancher-catalogs/{uuid}/` (path: uuid)
- `rancher_catalogs_update` PUT `/api/rancher-catalogs/{uuid}/` (path: uuid | request body)
- `rancher_catalogs_partial_update` PATCH `/api/rancher-catalogs/{uuid}/` (path: uuid | request body)
- `rancher_catalogs_destroy` DELETE `/api/rancher-catalogs/{uuid}/` (path: uuid)
- `rancher_catalogs_refresh` POST `/api/rancher-catalogs/{uuid}/refresh/` (path: uuid)

## rancher-cluster-security-groups
Module: `waldur_api_client.api.rancher_cluster_security_groups`

- `rancher_cluster_security_groups_list` GET `/api/rancher-cluster-security-groups/` (3 query params)
- `rancher_cluster_security_groups_count` HEAD `/api/rancher-cluster-security-groups/` — Get number of items in the collection matching the request parameters (3 query params)
- `rancher_cluster_security_groups_retrieve` GET `/api/rancher-cluster-security-groups/{uuid}/` (path: uuid)
- `rancher_cluster_security_groups_update` PUT `/api/rancher-cluster-security-groups/{uuid}/` (path: uuid | request body)
- `rancher_cluster_security_groups_partial_update` PATCH `/api/rancher-cluster-security-groups/{uuid}/` (path: uuid | request body)

## rancher-cluster-templates
Module: `waldur_api_client.api.rancher_cluster_templates`

- `rancher_cluster_templates_list` GET `/api/rancher-cluster-templates/` (no params)
- `rancher_cluster_templates_count` HEAD `/api/rancher-cluster-templates/` — Get number of items in the collection matching the request parameters (no params)
- `rancher_cluster_templates_retrieve` GET `/api/rancher-cluster-templates/{uuid}/` (path: uuid)

## rancher-clusters
Module: `waldur_api_client.api.rancher_clusters`

- `rancher_clusters_list` GET `/api/rancher-clusters/` (18 query params)
- `rancher_clusters_count` HEAD `/api/rancher-clusters/` — Get number of items in the collection matching the request parameters (17 query params)
- `rancher_clusters_retrieve` GET `/api/rancher-clusters/{uuid}/` (path: uuid | 1 query param)
- `rancher_clusters_update` PUT `/api/rancher-clusters/{uuid}/` (path: uuid | request body)
- `rancher_clusters_partial_update` PATCH `/api/rancher-clusters/{uuid}/` (path: uuid | request body)
- `rancher_clusters_create_management_security_group` POST `/api/rancher-clusters/{uuid}/create_management_security_group/` (path: uuid | request body)
- `rancher_clusters_import_yaml` POST `/api/rancher-clusters/{uuid}/import_yaml/` (path: uuid | request body)
- `rancher_clusters_pull` POST `/api/rancher-clusters/{uuid}/pull/` — Synchronize resource state (path: uuid)
- `rancher_clusters_set_erred` POST `/api/rancher-clusters/{uuid}/set_erred/` — Mark resource as ERRED (path: uuid | request body)
- `rancher_clusters_set_ok` POST `/api/rancher-clusters/{uuid}/set_ok/` — Mark resource as OK (path: uuid)
- `rancher_clusters_unlink` POST `/api/rancher-clusters/{uuid}/unlink/` — Unlink resource (path: uuid)

## rancher-hpas
Module: `waldur_api_client.api.rancher_hpas`

- `rancher_hpas_list` GET `/api/rancher-hpas/` (8 query params)
- `rancher_hpas_count` HEAD `/api/rancher-hpas/` — Get number of items in the collection matching the request parameters (8 query params)
- `rancher_hpas_create` POST `/api/rancher-hpas/` (request body)
- `rancher_hpas_retrieve` GET `/api/rancher-hpas/{uuid}/` (path: uuid)
- `rancher_hpas_update` PUT `/api/rancher-hpas/{uuid}/` (path: uuid | request body)
- `rancher_hpas_partial_update` PATCH `/api/rancher-hpas/{uuid}/` (path: uuid | request body)
- `rancher_hpas_destroy` DELETE `/api/rancher-hpas/{uuid}/` (path: uuid)
- `rancher_hpas_pull` POST `/api/rancher-hpas/{uuid}/pull/` — Synchronize resource state (path: uuid)
- `rancher_hpas_set_erred` POST `/api/rancher-hpas/{uuid}/set_erred/` — Mark resource as ERRED (path: uuid | request body)
- `rancher_hpas_set_ok` POST `/api/rancher-hpas/{uuid}/set_ok/` — Mark resource as OK (path: uuid)
- `rancher_hpas_unlink` POST `/api/rancher-hpas/{uuid}/unlink/` — Unlink resource (path: uuid)
- `rancher_hpas_yaml_retrieve` GET `/api/rancher-hpas/{uuid}/yaml/` (path: uuid)
- `rancher_hpas_yaml_update` PUT `/api/rancher-hpas/{uuid}/yaml/` (path: uuid | request body)

## rancher-ingresses
Module: `waldur_api_client.api.rancher_ingresses`

- `rancher_ingresses_list` GET `/api/rancher-ingresses/` (21 query params)
- `rancher_ingresses_count` HEAD `/api/rancher-ingresses/` — Get number of items in the collection matching the request parameters (20 query params)
- `rancher_ingresses_create` POST `/api/rancher-ingresses/` (request body)
- `rancher_ingresses_retrieve` GET `/api/rancher-ingresses/{uuid}/` (path: uuid | 1 query param)
- `rancher_ingresses_update` PUT `/api/rancher-ingresses/{uuid}/` (path: uuid | request body)
- `rancher_ingresses_partial_update` PATCH `/api/rancher-ingresses/{uuid}/` (path: uuid | request body)
- `rancher_ingresses_destroy` DELETE `/api/rancher-ingresses/{uuid}/` (path: uuid)
- `rancher_ingresses_pull` POST `/api/rancher-ingresses/{uuid}/pull/` — Synchronize resource state (path: uuid)
- `rancher_ingresses_set_erred` POST `/api/rancher-ingresses/{uuid}/set_erred/` — Mark resource as ERRED (path: uuid | request body)
- `rancher_ingresses_set_ok` POST `/api/rancher-ingresses/{uuid}/set_ok/` — Mark resource as OK (path: uuid)
- `rancher_ingresses_unlink` POST `/api/rancher-ingresses/{uuid}/unlink/` — Unlink resource (path: uuid)
- `rancher_ingresses_yaml_retrieve` GET `/api/rancher-ingresses/{uuid}/yaml/` (path: uuid)
- `rancher_ingresses_yaml_update` PUT `/api/rancher-ingresses/{uuid}/yaml/` (path: uuid | request body)

## rancher-namespaces
Module: `waldur_api_client.api.rancher_namespaces`

- `rancher_namespaces_list` GET `/api/rancher-namespaces/` (7 query params)
- `rancher_namespaces_count` HEAD `/api/rancher-namespaces/` — Get number of items in the collection matching the request parameters (7 query params)
- `rancher_namespaces_retrieve` GET `/api/rancher-namespaces/{uuid}/` (path: uuid)

## rancher-nodes
Module: `waldur_api_client.api.rancher_nodes`

- `rancher_nodes_list` GET `/api/rancher-nodes/` (1 query param)
- `rancher_nodes_count` HEAD `/api/rancher-nodes/` — Get number of items in the collection matching the request parameters (1 query param)
- `rancher_nodes_create` POST `/api/rancher-nodes/` (request body)
- `rancher_nodes_retrieve` GET `/api/rancher-nodes/{uuid}/` (path: uuid)
- `rancher_nodes_destroy` DELETE `/api/rancher-nodes/{uuid}/` (path: uuid)
- `rancher_nodes_console_retrieve` GET `/api/rancher-nodes/{uuid}/console/` — Returns console URL for the node (path: uuid)
- `rancher_nodes_console_log_retrieve` GET `/api/rancher-nodes/{uuid}/console_log/` — Returns console log for the node (path: uuid | 1 query param)
- `rancher_nodes_link_openstack` POST `/api/rancher-nodes/{uuid}/link_openstack/` — Links node to OpenStack instance (path: uuid | request body)
- `rancher_nodes_pull` POST `/api/rancher-nodes/{uuid}/pull/` — Synchronize resource state (path: uuid)
- `rancher_nodes_set_erred` POST `/api/rancher-nodes/{uuid}/set_erred/` — Mark resource as ERRED (path: uuid | request body)
- `rancher_nodes_set_ok` POST `/api/rancher-nodes/{uuid}/set_ok/` — Mark resource as OK (path: uuid)
- `rancher_nodes_unlink` POST `/api/rancher-nodes/{uuid}/unlink/` — Unlink resource (path: uuid)
- `rancher_nodes_unlink_openstack` POST `/api/rancher-nodes/{uuid}/unlink_openstack/` — Unlinks node from OpenStack instance (path: uuid)

## rancher-projects
Module: `waldur_api_client.api.rancher_projects`

- `rancher_projects_list` GET `/api/rancher-projects/` (5 query params)
- `rancher_projects_count` HEAD `/api/rancher-projects/` — Get number of items in the collection matching the request parameters (5 query params)
- `rancher_projects_retrieve` GET `/api/rancher-projects/{uuid}/` (path: uuid)
- `rancher_projects_secrets_list` GET `/api/rancher-projects/{uuid}/secrets/` — Returns project's secrets (path: uuid)

## rancher-role-templates
Module: `waldur_api_client.api.rancher_role_templates`

- `rancher_role_templates_list` GET `/api/rancher-role-templates/` (4 query params)
- `rancher_role_templates_count` HEAD `/api/rancher-role-templates/` — Get number of items in the collection matching the request parameters (4 query params)
- `rancher_role_templates_retrieve` GET `/api/rancher-role-templates/{uuid}/` (path: uuid)

## rancher-services
Module: `waldur_api_client.api.rancher_services`

- `rancher_services_list` GET `/api/rancher-services/` (21 query params)
- `rancher_services_count` HEAD `/api/rancher-services/` — Get number of items in the collection matching the request parameters (20 query params)
- `rancher_services_create` POST `/api/rancher-services/` (request body)
- `rancher_services_retrieve` GET `/api/rancher-services/{uuid}/` (path: uuid | 1 query param)
- `rancher_services_update` PUT `/api/rancher-services/{uuid}/` (path: uuid | request body)
- `rancher_services_partial_update` PATCH `/api/rancher-services/{uuid}/` (path: uuid | request body)
- `rancher_services_destroy` DELETE `/api/rancher-services/{uuid}/` (path: uuid)
- `rancher_services_pull` POST `/api/rancher-services/{uuid}/pull/` — Synchronize resource state (path: uuid)
- `rancher_services_set_erred` POST `/api/rancher-services/{uuid}/set_erred/` — Mark resource as ERRED (path: uuid | request body)
- `rancher_services_set_ok` POST `/api/rancher-services/{uuid}/set_ok/` — Mark resource as OK (path: uuid)
- `rancher_services_unlink` POST `/api/rancher-services/{uuid}/unlink/` — Unlink resource (path: uuid)
- `rancher_services_yaml_retrieve` GET `/api/rancher-services/{uuid}/yaml/` (path: uuid)
- `rancher_services_yaml_update` PUT `/api/rancher-services/{uuid}/yaml/` (path: uuid | request body)

## rancher-template-versions
Module: `waldur_api_client.api.rancher_template_versions`

- `rancher_template_versions_retrieve` GET `/api/rancher-template-versions/{template_uuid}/{version}/` (path: template_uuid, version)

## rancher-templates
Module: `waldur_api_client.api.rancher_templates`

- `rancher_templates_list` GET `/api/rancher-templates/` (8 query params)
- `rancher_templates_count` HEAD `/api/rancher-templates/` — Get number of items in the collection matching the request parameters (8 query params)
- `rancher_templates_retrieve` GET `/api/rancher-templates/{uuid}/` (path: uuid)

## rancher-users
Module: `waldur_api_client.api.rancher_users`

- `rancher_users_list` GET `/api/rancher-users/` (6 query params)
- `rancher_users_count` HEAD `/api/rancher-users/` — Get number of items in the collection matching the request parameters (6 query params)
- `rancher_users_retrieve` GET `/api/rancher-users/{uuid}/` (path: uuid)

## rancher-workloads
Module: `waldur_api_client.api.rancher_workloads`

- `rancher_workloads_list` GET `/api/rancher-workloads/` (8 query params)
- `rancher_workloads_count` HEAD `/api/rancher-workloads/` — Get number of items in the collection matching the request parameters (8 query params)
- `rancher_workloads_create` POST `/api/rancher-workloads/` (request body)
- `rancher_workloads_retrieve` GET `/api/rancher-workloads/{uuid}/` (path: uuid)
- `rancher_workloads_update` PUT `/api/rancher-workloads/{uuid}/` (path: uuid | request body)
- `rancher_workloads_partial_update` PATCH `/api/rancher-workloads/{uuid}/` (path: uuid | request body)
- `rancher_workloads_destroy` DELETE `/api/rancher-workloads/{uuid}/` (path: uuid)
- `rancher_workloads_redeploy` POST `/api/rancher-workloads/{uuid}/redeploy/` (path: uuid)
- `rancher_workloads_yaml_retrieve` GET `/api/rancher-workloads/{uuid}/yaml/` (path: uuid)
- `rancher_workloads_yaml_update` PUT `/api/rancher-workloads/{uuid}/yaml/` (path: uuid | request body)

## reauthentication
Module: `waldur_api_client.api.reauthentication`

- `reauthentication_passkey_begin` POST `/api/reauthentication/passkey/begin/` — Begin re-authentication with a passkey (request body)
- `reauthentication_passkey_finish` POST `/api/reauthentication/passkey/finish/` — Finish re-authentication with a passkey (request body)
- `reauthentication_password` POST `/api/reauthentication/password/` — Re-authenticate with a password (request body)

## remote-eduteams
Module: `waldur_api_client.api.remote_eduteams`

- `remote_eduteams` POST `/api/remote-eduteams/` — Allows to pull user details from remote eduTEAMS instance (request body)

## remote-waldur-api
Module: `waldur_api_client.api.remote_waldur_api`

- `remote_waldur_api_cancel_termination` POST `/api/remote-waldur-api/cancel_termination/{uuid}` — Cancel termination order (path: uuid)
- `remote_waldur_api_import_offering` POST `/api/remote-waldur-api/import_offering/` — Create local offering from remote (request body)
- `remote_waldur_api_pull_offering_details` POST `/api/remote-waldur-api/pull_offering_details/{uuid}/` (path: uuid)
- `remote_waldur_api_pull_offering_orders` POST `/api/remote-waldur-api/pull_offering_orders/{uuid}/` (path: uuid)
- `remote_waldur_api_pull_offering_resources` POST `/api/remote-waldur-api/pull_offering_resources/{uuid}/` (path: uuid)
- `remote_waldur_api_pull_offering_robot_accounts` POST `/api/remote-waldur-api/pull_offering_robot_accounts/{uuid}/` (path: uuid)
- `remote_waldur_api_pull_offering_usage` POST `/api/remote-waldur-api/pull_offering_usage/{uuid}/` (path: uuid)
- `remote_waldur_api_pull_offering_users` POST `/api/remote-waldur-api/pull_offering_users/{uuid}/` (path: uuid)
- `remote_waldur_api_pull_order` POST `/api/remote-waldur-api/pull_order/{uuid}` — Schedule order pull task (path: uuid)
- `remote_waldur_api_pull_resource_robot_accounts` POST `/api/remote-waldur-api/pull_resource_robot_accounts/{uuid}/` (path: uuid)
- `remote_waldur_api_push_project_data` POST `/api/remote-waldur-api/push_project_data/{uuid}/` (path: uuid)
- `remote_waldur_api_remote_categories` POST `/api/remote-waldur-api/remote_categories/` — List remote marketplace categories (request body)
- `remote_waldur_api_remote_customers` POST `/api/remote-waldur-api/remote_customers/` — List remote customers owned by current user (request body)
- `remote_waldur_api_remote_resource_order_status_retrieve` GET `/api/remote-waldur-api/remote_resource_order_status/{resource_uuid}/` — Get remote order details (path: resource_uuid)
- `remote_waldur_api_remote_resource_status_retrieve` GET `/api/remote-waldur-api/remote_resource_status/{resource_uuid}/` — Get remote resource sync status (path: resource_uuid)
- `remote_waldur_api_remote_resource_team_status_list` GET `/api/remote-waldur-api/remote_resource_team_status/{resource_uuid}/` — Get remote resource team members (path: resource_uuid)
- `remote_waldur_api_shared_offerings` POST `/api/remote-waldur-api/shared_offerings/` — List remote importable offerings for particular customer (1 query param | request body)
- `remote_waldur_api_sync_resource` POST `/api/remote-waldur-api/sync_resource/{uuid}/` (path: uuid)
- `remote_waldur_api_sync_resource_project_permissions` POST `/api/remote-waldur-api/sync_resource_project_permissions/{uuid}/` — Queue a push of the resource's project team to the remote Waldur (path: uuid)

## reviewer-bids
Module: `waldur_api_client.api.reviewer_bids`

- `reviewer_bids_list` GET `/api/reviewer-bids/` (5 query params)
- `reviewer_bids_count` HEAD `/api/reviewer-bids/` — Get number of items in the collection matching the request parameters (5 query params)
- `reviewer_bids_bulk_submit` POST `/api/reviewer-bids/bulk-submit/` — Submit multiple bids at once (request body)
- `reviewer_bids_my_bids_list` GET `/api/reviewer-bids/my-bids/` — Get my bids for a specific call (5 query params)
- `reviewer_bids_my_bids_count` HEAD `/api/reviewer-bids/my-bids/` — Get number of items in the collection matching the request parameters (5 query params)
- `reviewer_bids_submit` POST `/api/reviewer-bids/submit/` — Submit a bid on a proposal (request body)
- `reviewer_bids_retrieve` GET `/api/reviewer-bids/{uuid}/` (path: uuid)
- `reviewer_bids_update` PUT `/api/reviewer-bids/{uuid}/` (path: uuid | request body)
- `reviewer_bids_partial_update` PATCH `/api/reviewer-bids/{uuid}/` (path: uuid | request body)
- `reviewer_bids_destroy` DELETE `/api/reviewer-bids/{uuid}/` (path: uuid)

## reviewer-invitations
Module: `waldur_api_client.api.reviewer_invitations`

- `reviewer_invitations_retrieve` GET `/api/reviewer-invitations/{token}/` — Get invitation details by token (path: token)
- `reviewer_invitations_accept` POST `/api/reviewer-invitations/{token}/accept/` — Accept a reviewer invitation (path: token | request body)
- `reviewer_invitations_decline` POST `/api/reviewer-invitations/{token}/decline/` — Decline a reviewer invitation (path: token | request body)

## reviewer-profiles
Module: `waldur_api_client.api.reviewer_profiles`

- `reviewer_profiles_list` GET `/api/reviewer-profiles/` (8 query params)
- `reviewer_profiles_count` HEAD `/api/reviewer-profiles/` — Get number of items in the collection matching the request parameters (8 query params)
- `reviewer_profiles_create` POST `/api/reviewer-profiles/` — Create the reviewer profile of the current user, as POST to me/ does (request body)
- `reviewer_profiles_me_retrieve` GET `/api/reviewer-profiles/me/` — Get or create reviewer profile for the current user (no params)
- `reviewer_profiles_me_count` HEAD `/api/reviewer-profiles/me/` — Get number of items in the collection matching the request parameters (no params)
- `reviewer_profiles_me` POST `/api/reviewer-profiles/me/` — Get or create reviewer profile for the current user (request body)
- `reviewer_profiles_me_partial_update` PATCH `/api/reviewer-profiles/me/` — Get or create reviewer profile for the current user (request body)
- `reviewer_profiles_publish` POST `/api/reviewer-profiles/publish/` — Publish reviewer profile for discovery by call managers (request body)
- `reviewer_profiles_unpublish` POST `/api/reviewer-profiles/unpublish/` — Unpublish reviewer profile to remove it from discovery (request body)
- `nested_reviewer_profile_affiliations_list` GET `/api/reviewer-profiles/{reviewer_profile_uuid}/affiliations/` (path: reviewer_profile_uuid)
- `nested_reviewer_profile_affiliations_count` HEAD `/api/reviewer-profiles/{reviewer_profile_uuid}/affiliations/` — Get number of items in the collection matching the request parameters (path: reviewer_profile_uuid)
- `nested_reviewer_profile_affiliations_create` POST `/api/reviewer-profiles/{reviewer_profile_uuid}/affiliations/` (path: reviewer_profile_uuid | request body)
- `nested_reviewer_profile_affiliations_retrieve` GET `/api/reviewer-profiles/{reviewer_profile_uuid}/affiliations/{uuid}/` (path: reviewer_profile_uuid, uuid)
- `nested_reviewer_profile_affiliations_update` PUT `/api/reviewer-profiles/{reviewer_profile_uuid}/affiliations/{uuid}/` (path: reviewer_profile_uuid, uuid | request body)
- `nested_reviewer_profile_affiliations_partial_update` PATCH `/api/reviewer-profiles/{reviewer_profile_uuid}/affiliations/{uuid}/` (path: reviewer_profile_uuid, uuid | request body)
- `nested_reviewer_profile_affiliations_destroy` DELETE `/api/reviewer-profiles/{reviewer_profile_uuid}/affiliations/{uuid}/` (path: reviewer_profile_uuid, uuid)
- `nested_reviewer_profile_expertise_list` GET `/api/reviewer-profiles/{reviewer_profile_uuid}/expertise/` (path: reviewer_profile_uuid)
- `nested_reviewer_profile_expertise_count` HEAD `/api/reviewer-profiles/{reviewer_profile_uuid}/expertise/` — Get number of items in the collection matching the request parameters (path: reviewer_profile_uuid)
- `nested_reviewer_profile_expertise_create` POST `/api/reviewer-profiles/{reviewer_profile_uuid}/expertise/` (path: reviewer_profile_uuid | request body)
- `nested_reviewer_profile_expertise_retrieve` GET `/api/reviewer-profiles/{reviewer_profile_uuid}/expertise/{uuid}/` (path: reviewer_profile_uuid, uuid)
- `nested_reviewer_profile_expertise_update` PUT `/api/reviewer-profiles/{reviewer_profile_uuid}/expertise/{uuid}/` (path: reviewer_profile_uuid, uuid | request body)
- `nested_reviewer_profile_expertise_partial_update` PATCH `/api/reviewer-profiles/{reviewer_profile_uuid}/expertise/{uuid}/` (path: reviewer_profile_uuid, uuid | request body)
- `nested_reviewer_profile_expertise_destroy` DELETE `/api/reviewer-profiles/{reviewer_profile_uuid}/expertise/{uuid}/` (path: reviewer_profile_uuid, uuid)
- `nested_reviewer_profile_publications_list` GET `/api/reviewer-profiles/{reviewer_profile_uuid}/publications/` (path: reviewer_profile_uuid)
- `nested_reviewer_profile_publications_count` HEAD `/api/reviewer-profiles/{reviewer_profile_uuid}/publications/` — Get number of items in the collection matching the request parameters (path: reviewer_profile_uuid)
- `nested_reviewer_profile_publications_create` POST `/api/reviewer-profiles/{reviewer_profile_uuid}/publications/` (path: reviewer_profile_uuid | request body)
- `nested_reviewer_profile_publications_retrieve` GET `/api/reviewer-profiles/{reviewer_profile_uuid}/publications/{uuid}/` (path: reviewer_profile_uuid, uuid)
- `nested_reviewer_profile_publications_update` PUT `/api/reviewer-profiles/{reviewer_profile_uuid}/publications/{uuid}/` (path: reviewer_profile_uuid, uuid | request body)
- `nested_reviewer_profile_publications_partial_update` PATCH `/api/reviewer-profiles/{reviewer_profile_uuid}/publications/{uuid}/` (path: reviewer_profile_uuid, uuid | request body)
- `nested_reviewer_profile_publications_destroy` DELETE `/api/reviewer-profiles/{reviewer_profile_uuid}/publications/{uuid}/` (path: reviewer_profile_uuid, uuid)
- `reviewer_profiles_retrieve` GET `/api/reviewer-profiles/{uuid}/` (path: uuid)
- `reviewer_profiles_update` PUT `/api/reviewer-profiles/{uuid}/` (path: uuid | request body)
- `reviewer_profiles_partial_update` PATCH `/api/reviewer-profiles/{uuid}/` (path: uuid | request body)
- `reviewer_profiles_destroy` DELETE `/api/reviewer-profiles/{uuid}/` (path: uuid)
- `reviewer_profiles_connect_orcid_retrieve` GET `/api/reviewer-profiles/{uuid}/connect-orcid/` — Get ORCID OAuth authorization URL (path: uuid)
- `reviewer_profiles_connect_orcid_callback` POST `/api/reviewer-profiles/{uuid}/connect-orcid/callback/` — Complete ORCID OAuth connection with authorization code (path: uuid | request body)
- `reviewer_profiles_disconnect_orcid` POST `/api/reviewer-profiles/{uuid}/disconnect-orcid/` — Disconnect ORCID from profile (path: uuid | request body)
- `reviewer_profiles_import_publications` POST `/api/reviewer-profiles/{uuid}/import-publications/` — Import publications from ORCID or other sources (path: uuid | request body)
- `reviewer_profiles_sync_orcid` POST `/api/reviewer-profiles/{uuid}/sync-orcid/` — Sync profile data from ORCID (path: uuid | request body)

## reviewer-registry
Module: `waldur_api_client.api.reviewer_registry`

- `reviewer_registry_list` GET `/api/reviewer-registry/` (4 query params)
- `reviewer_registry_count` HEAD `/api/reviewer-registry/` — Get number of items in the collection matching the request parameters (4 query params)
- `reviewer_registry_retrieve` GET `/api/reviewer-registry/{uuid}/` (path: uuid)
- `reviewer_registry_approve_publication` POST `/api/reviewer-registry/{uuid}/approve-publication/` — Approve the reviewer's pending request to publish their profile (path: uuid | request body)
- `reviewer_registry_reject_publication` POST `/api/reviewer-registry/{uuid}/reject-publication/` — Reject the reviewer's pending request to publish their profile; the comment is shown to the reviewer (path: uuid | request body)
- `reviewer_registry_set_standing` POST `/api/reviewer-registry/{uuid}/set-standing/` — Set the reviewer's standing (path: uuid | request body)

## reviewer-suggestions
Module: `waldur_api_client.api.reviewer_suggestions`

- `reviewer_suggestions_list` GET `/api/reviewer-suggestions/` (5 query params)
- `reviewer_suggestions_count` HEAD `/api/reviewer-suggestions/` — Get number of items in the collection matching the request parameters (5 query params)
- `reviewer_suggestions_retrieve` GET `/api/reviewer-suggestions/{uuid}/` (path: uuid)
- `reviewer_suggestions_destroy` DELETE `/api/reviewer-suggestions/{uuid}/` — Delete a reviewer suggestion (path: uuid)
- `reviewer_suggestions_confirm` POST `/api/reviewer-suggestions/{uuid}/confirm/` — Confirm a reviewer suggestion (path: uuid | request body)
- `reviewer_suggestions_reject` POST `/api/reviewer-suggestions/{uuid}/reject/` — Reject a reviewer suggestion (path: uuid | request body)

## role-availabilities
Module: `waldur_api_client.api.role_availabilities`

- `role_availabilities_list` GET `/api/role-availabilities/` (4 query params)
- `role_availabilities_count` HEAD `/api/role-availabilities/` — Get number of items in the collection matching the request parameters (4 query params)
- `role_availabilities_retrieve` GET `/api/role-availabilities/{uuid}/` (path: uuid)
- `role_availabilities_destroy` DELETE `/api/role-availabilities/{uuid}/` (path: uuid)

## roles
Module: `waldur_api_client.api.roles`

- `roles_list` GET `/api/roles/` — List roles (10 query params)
- `roles_count` HEAD `/api/roles/` — List roles (9 query params)
- `roles_create` POST `/api/roles/` — Create a new role (request body)
- `roles_hygiene_report_retrieve` GET `/api/roles/hygiene_report/` — Role hygiene report (no params)
- `roles_hygiene_report_count` HEAD `/api/roles/hygiene_report/` — Role hygiene report (no params)
- `roles_retrieve` GET `/api/roles/{uuid}/` — Get role details (path: uuid | 1 query param)
- `roles_update` PUT `/api/roles/{uuid}/` — Update a role (path: uuid | request body)
- `roles_partial_update` PATCH `/api/roles/{uuid}/` (path: uuid | request body)
- `roles_destroy` DELETE `/api/roles/{uuid}/` — Delete a role (path: uuid)
- `roles_clone_to_customer` POST `/api/roles/{uuid}/clone_to_customer/` — Clone a role into an organization (path: uuid | request body)
- `roles_disable` POST `/api/roles/{uuid}/disable/` — Disable a role (path: uuid)
- `roles_enable` POST `/api/roles/{uuid}/enable/` — Enable a role (path: uuid)
- `roles_update_descriptions_update` PUT `/api/roles/{uuid}/update_descriptions/` — Update role descriptions (path: uuid | request body)

## round-meeting-notes
Module: `waldur_api_client.api.round_meeting_notes`

- `round_meeting_notes_list` GET `/api/round-meeting-notes/` (4 query params)
- `round_meeting_notes_count` HEAD `/api/round-meeting-notes/` — Get number of items in the collection matching the request parameters (4 query params)
- `round_meeting_notes_create` POST `/api/round-meeting-notes/` (request body)
- `round_meeting_notes_retrieve` GET `/api/round-meeting-notes/{uuid}/` (path: uuid)
- `round_meeting_notes_partial_update` PATCH `/api/round-meeting-notes/{uuid}/` (path: uuid | request body)
- `round_meeting_notes_destroy` DELETE `/api/round-meeting-notes/{uuid}/` (path: uuid)
- `round_meeting_notes_checklist_retrieve` GET `/api/round-meeting-notes/{uuid}/checklist/` — Get checklist with questions and existing answers (path: uuid | 1 query param)
- `round_meeting_notes_completion_status_retrieve` GET `/api/round-meeting-notes/{uuid}/completion_status/` — Get checklist completion status (path: uuid)
- `round_meeting_notes_reopen` POST `/api/round-meeting-notes/{uuid}/reopen/` — Hand a submitted round report back to its author, for the call's managers, while proposals stand at its step: a proposal that reached the step after the report was submitted then joins it (path: uuid)
- `round_meeting_notes_submit` POST `/api/round-meeting-notes/{uuid}/submit/` — Submit a round report, as its author (path: uuid)
- `round_meeting_notes_submit_answers` POST `/api/round-meeting-notes/{uuid}/submit_answers/` — Answer the round report's form, as its author, until the report is submitted (path: uuid | request body)
- `round_meeting_notes_upload_answer_file` POST `/api/round-meeting-notes/{uuid}/upload_answer_file/` — Upload one file for a FILE or MULTIPLE_FILES question, apart from the answers (path: uuid | request body)

## science-domains
Module: `waldur_api_client.api.science_domains`

- `science_domains_list` GET `/api/science-domains/` (3 query params)
- `science_domains_count` HEAD `/api/science-domains/` — Get number of items in the collection matching the request parameters (3 query params)
- `science_domains_create` POST `/api/science-domains/` (request body)
- `science_domains_load_preset` POST `/api/science-domains/load_preset/` — Load a science domain preset (request body)
- `science_domains_presets_list` GET `/api/science-domains/presets/` — List available science domain presets (3 query params)
- `science_domains_presets_count` HEAD `/api/science-domains/presets/` — List available science domain presets (3 query params)
- `science_domains_retrieve` GET `/api/science-domains/{uuid}/` (path: uuid)
- `science_domains_update` PUT `/api/science-domains/{uuid}/` (path: uuid | request body)
- `science_domains_partial_update` PATCH `/api/science-domains/{uuid}/` (path: uuid | request body)
- `science_domains_destroy` DELETE `/api/science-domains/{uuid}/` (path: uuid)

## science-sub-domains
Module: `waldur_api_client.api.science_sub_domains`

- `science_sub_domains_list` GET `/api/science-sub-domains/` (6 query params)
- `science_sub_domains_count` HEAD `/api/science-sub-domains/` — Get number of items in the collection matching the request parameters (6 query params)
- `science_sub_domains_create` POST `/api/science-sub-domains/` (request body)
- `science_sub_domains_retrieve` GET `/api/science-sub-domains/{uuid}/` (path: uuid)
- `science_sub_domains_update` PUT `/api/science-sub-domains/{uuid}/` (path: uuid | request body)
- `science_sub_domains_partial_update` PATCH `/api/science-sub-domains/{uuid}/` (path: uuid | request body)
- `science_sub_domains_destroy` DELETE `/api/science-sub-domains/{uuid}/` (path: uuid)

## service-account-tokens
Module: `waldur_api_client.api.service_account_tokens`

- `service_account_tokens_list` GET `/api/service-account-tokens/` (4 query params)
- `service_account_tokens_count` HEAD `/api/service-account-tokens/` — Get number of items in the collection matching the request parameters (4 query params)
- `service_account_tokens_retrieve` GET `/api/service-account-tokens/{uuid}/` (path: uuid)
- `service_account_tokens_destroy` DELETE `/api/service-account-tokens/{uuid}/` — Revoke a service account's token (path: uuid)
- `service_account_tokens_add_target` POST `/api/service-account-tokens/{uuid}/add_target/` — Let a service account's token serve another target (path: uuid | request body)
- `service_account_tokens_remove_target` POST `/api/service-account-tokens/{uuid}/remove_target/` — Stop a service account's token serving a target (path: uuid | request body)
- `service_account_tokens_rotate` POST `/api/service-account-tokens/{uuid}/rotate/` — Rotate a service account's token (path: uuid)

## service-settings
Module: `waldur_api_client.api.service_settings`

- `service_settings_list` GET `/api/service-settings/` (11 query params)
- `service_settings_count` HEAD `/api/service-settings/` — Get number of items in the collection matching the request parameters (10 query params)
- `service_settings_retrieve` GET `/api/service-settings/{uuid}/` (path: uuid | 1 query param)

## sram-groups
Module: `waldur_api_client.api.sram_groups`

- `sram_groups_list` GET `/api/sram-groups/` — SRAM collaborations and groups provisioned into Waldur (3 query params)
- `sram_groups_count` HEAD `/api/sram-groups/` — Get number of items in the collection matching the request parameters (3 query params)
- `sram_groups_retrieve` GET `/api/sram-groups/{uuid}/` — SRAM collaborations and groups provisioned into Waldur (path: uuid)

## sram-project-rules
Module: `waldur_api_client.api.sram_project_rules`

- `sram_project_rules_list` GET `/api/sram-project-rules/` — Rules granting project roles to holders of SRAM placeholder roles (no params)
- `sram_project_rules_count` HEAD `/api/sram-project-rules/` — Get number of items in the collection matching the request parameters (no params)
- `sram_project_rules_create` POST `/api/sram-project-rules/` — Rules granting project roles to holders of SRAM placeholder roles (request body)
- `sram_project_rules_retrieve` GET `/api/sram-project-rules/{uuid}/` — Rules granting project roles to holders of SRAM placeholder roles (path: uuid)
- `sram_project_rules_update` PUT `/api/sram-project-rules/{uuid}/` — Rules granting project roles to holders of SRAM placeholder roles (path: uuid | request body)
- `sram_project_rules_partial_update` PATCH `/api/sram-project-rules/{uuid}/` — Rules granting project roles to holders of SRAM placeholder roles (path: uuid | request body)
- `sram_project_rules_destroy` DELETE `/api/sram-project-rules/{uuid}/` — Rules granting project roles to holders of SRAM placeholder roles (path: uuid)
- `sram_project_rules_preview_list` GET `/api/sram-project-rules/{uuid}/preview/` — Preview a rule (path: uuid)

## staff-passkeys
Module: `waldur_api_client.api.staff_passkeys`

- `staff_passkeys_list` GET `/api/staff-passkeys/` (no params)
- `staff_passkeys_count` HEAD `/api/staff-passkeys/` — Get number of items in the collection matching the request parameters (no params)
- `staff_passkeys_revoke` POST `/api/staff-passkeys/{uuid}/revoke/` — Revoke another user's passkey (path: uuid | request body)

## stats
Module: `waldur_api_client.api.stats`

- `stats_celery_retrieve` GET `/api/stats/celery/` — Get Celery worker statistics (no params)
- `stats_database_retrieve` GET `/api/stats/database/` — Get comprehensive database statistics (no params)
- `stats_query` POST `/api/stats/query/` — Execute read-only SQL query (request body)
- `stats_table_growth_retrieve` GET `/api/stats/table-growth/` — Get table growth statistics (no params)
- `stats_table_growth` POST `/api/stats/table-growth/` — Trigger table size sampling (no params)

## support
Module: `waldur_api_client.api.support`

- `support_settings_atlassian_current_settings_retrieve` GET `/api/support/settings/atlassian/current_settings/` — Get current Atlassian settings (masked secrets) (no params)
- `support_settings_atlassian_discover_custom_fields` POST `/api/support/settings/atlassian/discover_custom_fields/` — Discover available custom fields (request body)
- `support_settings_atlassian_discover_priorities` POST `/api/support/settings/atlassian/discover_priorities/` — Discover available priorities (request body)
- `support_settings_atlassian_discover_projects` POST `/api/support/settings/atlassian/discover_projects/` — Discover available Service Desk projects (request body)
- `support_settings_atlassian_discover_request_types` POST `/api/support/settings/atlassian/discover_request_types/` — Discover request types for a selected project (request body)
- `support_settings_atlassian_preview_settings` POST `/api/support/settings/atlassian/preview_settings/` — Generate preview of settings to be saved (request body)
- `support_settings_atlassian_save_settings` POST `/api/support/settings/atlassian/save_settings/` — Save selected settings (request body)
- `support_settings_atlassian_validate_credentials` POST `/api/support/settings/atlassian/validate_credentials/` — Validate Atlassian credentials without saving them (request body)

## support-attachments
Module: `waldur_api_client.api.support_attachments`

- `support_attachments_list` GET `/api/support-attachments/` (3 query params)
- `support_attachments_count` HEAD `/api/support-attachments/` — Get number of items in the collection matching the request parameters (2 query params)
- `support_attachments_create` POST `/api/support-attachments/` (request body)
- `support_attachments_retrieve` GET `/api/support-attachments/{uuid}/` (path: uuid | 1 query param)
- `support_attachments_destroy` DELETE `/api/support-attachments/{uuid}/` (path: uuid)

## support-canned-responses
Module: `waldur_api_client.api.support_canned_responses`

- `support_canned_responses_list` GET `/api/support-canned-responses/` (3 query params)
- `support_canned_responses_count` HEAD `/api/support-canned-responses/` — Get number of items in the collection matching the request parameters (3 query params)
- `support_canned_responses_create` POST `/api/support-canned-responses/` (request body)
- `support_canned_responses_retrieve` GET `/api/support-canned-responses/{uuid}/` (path: uuid)
- `support_canned_responses_update` PUT `/api/support-canned-responses/{uuid}/` (path: uuid | request body)
- `support_canned_responses_partial_update` PATCH `/api/support-canned-responses/{uuid}/` (path: uuid | request body)
- `support_canned_responses_destroy` DELETE `/api/support-canned-responses/{uuid}/` (path: uuid)
- `support_canned_responses_render` POST `/api/support-canned-responses/{uuid}/render/` — Render a canned response with context variables (path: uuid | request body)

## support-comments
Module: `waldur_api_client.api.support_comments`

- `support_comments_list` GET `/api/support-comments/` (9 query params)
- `support_comments_count` HEAD `/api/support-comments/` — Get number of items in the collection matching the request parameters (9 query params)
- `support_comments_retrieve` GET `/api/support-comments/{uuid}/` (path: uuid)
- `support_comments_update` PUT `/api/support-comments/{uuid}/` (path: uuid | request body)
- `support_comments_partial_update` PATCH `/api/support-comments/{uuid}/` (path: uuid | request body)
- `support_comments_destroy` DELETE `/api/support-comments/{uuid}/` (path: uuid)

## support-feedback-average-report
Module: `waldur_api_client.api.support_feedback_average_report`

- `support_feedback_average_report_retrieve` GET `/api/support-feedback-average-report/` (no params)

## support-feedback-report
Module: `waldur_api_client.api.support_feedback_report`

- `support_feedback_report_retrieve` GET `/api/support-feedback-report/` (no params)

## support-feedbacks
Module: `waldur_api_client.api.support_feedbacks`

- `support_feedbacks_list` GET `/api/support-feedbacks/` (9 query params)
- `support_feedbacks_count` HEAD `/api/support-feedbacks/` — Get number of items in the collection matching the request parameters (9 query params)
- `support_feedbacks_create` POST `/api/support-feedbacks/` (request body)
- `support_feedbacks_retrieve` GET `/api/support-feedbacks/{uuid}/` (path: uuid)

## support-issue-links
Module: `waldur_api_client.api.support_issue_links`

- `support_issue_links_list` GET `/api/support-issue-links/` (3 query params)
- `support_issue_links_count` HEAD `/api/support-issue-links/` — Get number of items in the collection matching the request parameters (3 query params)
- `support_issue_links_create` POST `/api/support-issue-links/` (request body)
- `support_issue_links_retrieve` GET `/api/support-issue-links/{uuid}/` (path: uuid)
- `support_issue_links_update` PUT `/api/support-issue-links/{uuid}/` (path: uuid | request body)
- `support_issue_links_partial_update` PATCH `/api/support-issue-links/{uuid}/` (path: uuid | request body)
- `support_issue_links_destroy` DELETE `/api/support-issue-links/{uuid}/` (path: uuid)

## support-issue-statuses
Module: `waldur_api_client.api.support_issue_statuses`

- `support_issue_statuses_list` GET `/api/support-issue-statuses/` (no params)
- `support_issue_statuses_count` HEAD `/api/support-issue-statuses/` — Get number of items in the collection matching the request parameters (no params)
- `support_issue_statuses_create` POST `/api/support-issue-statuses/` (request body)
- `support_issue_statuses_retrieve` GET `/api/support-issue-statuses/{uuid}/` (path: uuid)
- `support_issue_statuses_update` PUT `/api/support-issue-statuses/{uuid}/` (path: uuid | request body)
- `support_issue_statuses_partial_update` PATCH `/api/support-issue-statuses/{uuid}/` (path: uuid | request body)
- `support_issue_statuses_destroy` DELETE `/api/support-issue-statuses/{uuid}/` (path: uuid)

## support-issue-tags
Module: `waldur_api_client.api.support_issue_tags`

- `support_issue_tags_list` GET `/api/support-issue-tags/` (1 query param)
- `support_issue_tags_count` HEAD `/api/support-issue-tags/` — Get number of items in the collection matching the request parameters (1 query param)
- `support_issue_tags_create` POST `/api/support-issue-tags/` (request body)
- `support_issue_tags_retrieve` GET `/api/support-issue-tags/{uuid}/` (path: uuid)
- `support_issue_tags_update` PUT `/api/support-issue-tags/{uuid}/` (path: uuid | request body)
- `support_issue_tags_partial_update` PATCH `/api/support-issue-tags/{uuid}/` (path: uuid | request body)
- `support_issue_tags_destroy` DELETE `/api/support-issue-tags/{uuid}/` (path: uuid)

## support-issues
Module: `waldur_api_client.api.support_issues`

- `support_issues_list` GET `/api/support-issues/` (28 query params)
- `support_issues_count` HEAD `/api/support-issues/` — Get number of items in the collection matching the request parameters (28 query params)
- `support_issues_create` POST `/api/support-issues/` (request body)
- `support_issues_bulk_update` POST `/api/support-issues/bulk_update/` — Bulk update multiple issues (request body)
- `support_issues_facets_list` GET `/api/support-issues/facets/` — Count the values each filter can still take (31 query params)
- `support_issues_retrieve` GET `/api/support-issues/{uuid}/` (path: uuid)
- `support_issues_update` PUT `/api/support-issues/{uuid}/` (path: uuid | request body)
- `support_issues_partial_update` PATCH `/api/support-issues/{uuid}/` (path: uuid | request body)
- `support_issues_destroy` DELETE `/api/support-issues/{uuid}/` (path: uuid)
- `support_issues_attach_resource` POST `/api/support-issues/{uuid}/attach_resource/` — Attach a marketplace resource to an issue (path: uuid | request body)
- `support_issues_comment` POST `/api/support-issues/{uuid}/comment/` (path: uuid | request body)
- `support_issues_escalate` POST `/api/support-issues/{uuid}/escalate/` — Escalate an issue (path: uuid | request body)
- `support_issues_reroute` POST `/api/support-issues/{uuid}/reroute/` — Re-route an already-routed issue to a different provider helpdesk (path: uuid | request body)
- `support_issues_route_to_provider` POST `/api/support-issues/{uuid}/route_to_provider/` — Manually route an issue to a provider helpdesk (path: uuid | request body)
- `support_issues_set_status` POST `/api/support-issues/{uuid}/set_status/` — Move an issue to another status (path: uuid | request body)
- `support_issues_sync` POST `/api/support-issues/{uuid}/sync/` (path: uuid)

## support-jira-webhook
Module: `waldur_api_client.api.support_jira_webhook`

- `support_jira_webhook` POST `/api/support-jira-webhook/` (request body)

## support-priorities
Module: `waldur_api_client.api.support_priorities`

- `support_priorities_list` GET `/api/support-priorities/` (2 query params)
- `support_priorities_count` HEAD `/api/support-priorities/` — Get number of items in the collection matching the request parameters (2 query params)
- `support_priorities_retrieve` GET `/api/support-priorities/{uuid}/` (path: uuid)

## support-provider-webhook
Module: `waldur_api_client.api.support_provider_webhook`

- `support_provider_webhook` POST `/api/support-provider-webhook/{provider_uuid}/{backend_type}/` (path: backend_type, provider_uuid | request body)

## support-request-types
Module: `waldur_api_client.api.support_request_types`

- `support_request_types_list` GET `/api/support-request-types/` (no params)
- `support_request_types_count` HEAD `/api/support-request-types/` — Get number of items in the collection matching the request parameters (no params)
- `support_request_types_retrieve` GET `/api/support-request-types/{uuid}/` (path: uuid)

## support-request-types-admin
Module: `waldur_api_client.api.support_request_types_admin`

- `support_request_types_admin_list` GET `/api/support-request-types-admin/` (2 query params)
- `support_request_types_admin_count` HEAD `/api/support-request-types-admin/` — Get number of items in the collection matching the request parameters (2 query params)
- `support_request_types_admin_create` POST `/api/support-request-types-admin/` (request body)
- `support_request_types_admin_reorder` POST `/api/support-request-types-admin/reorder/` — Bulk update order for multiple request types (request body)
- `support_request_types_admin_retrieve` GET `/api/support-request-types-admin/{uuid}/` (path: uuid)
- `support_request_types_admin_update` PUT `/api/support-request-types-admin/{uuid}/` (path: uuid | request body)
- `support_request_types_admin_partial_update` PATCH `/api/support-request-types-admin/{uuid}/` (path: uuid | request body)
- `support_request_types_admin_destroy` DELETE `/api/support-request-types-admin/{uuid}/` (path: uuid)
- `support_request_types_admin_activate` POST `/api/support-request-types-admin/{uuid}/activate/` — Activate a request type so it appears in issue creation (path: uuid)
- `support_request_types_admin_deactivate` POST `/api/support-request-types-admin/{uuid}/deactivate/` — Deactivate a request type so it no longer appears in issue creation (path: uuid)

## support-saved-filters
Module: `waldur_api_client.api.support_saved_filters`

- `support_saved_filters_list` GET `/api/support-saved-filters/` (2 query params)
- `support_saved_filters_count` HEAD `/api/support-saved-filters/` — Get number of items in the collection matching the request parameters (2 query params)
- `support_saved_filters_create` POST `/api/support-saved-filters/` (request body)
- `support_saved_filters_retrieve` GET `/api/support-saved-filters/{uuid}/` (path: uuid)
- `support_saved_filters_update` PUT `/api/support-saved-filters/{uuid}/` (path: uuid | request body)
- `support_saved_filters_partial_update` PATCH `/api/support-saved-filters/{uuid}/` (path: uuid | request body)
- `support_saved_filters_destroy` DELETE `/api/support-saved-filters/{uuid}/` (path: uuid)

## support-smax-webhook
Module: `waldur_api_client.api.support_smax_webhook`

- `support_smax_webhook` POST `/api/support-smax-webhook/` (request body)

## support-statistics
Module: `waldur_api_client.api.support_statistics`

- `support_statistics_retrieve` GET `/api/support-statistics/` (no params)

## support-templates
Module: `waldur_api_client.api.support_templates`

- `support_templates_list` GET `/api/support-templates/` (no params)
- `support_templates_count` HEAD `/api/support-templates/` — Get number of items in the collection matching the request parameters (no params)
- `support_templates_create` POST `/api/support-templates/` (request body)
- `support_templates_retrieve` GET `/api/support-templates/{uuid}/` (path: uuid)
- `support_templates_update` PUT `/api/support-templates/{uuid}/` (path: uuid | request body)
- `support_templates_partial_update` PATCH `/api/support-templates/{uuid}/` (path: uuid | request body)
- `support_templates_destroy` DELETE `/api/support-templates/{uuid}/` (path: uuid)
- `support_templates_create_attachments` POST `/api/support-templates/{uuid}/create_attachments/` — This view attaches documents to template (path: uuid | request body)
- `support_templates_delete_attachments` POST `/api/support-templates/{uuid}/delete_attachments/` (path: uuid | request body)

## support-users
Module: `waldur_api_client.api.support_users`

- `support_users_list` GET `/api/support-users/` (7 query params)
- `support_users_count` HEAD `/api/support-users/` — Get number of items in the collection matching the request parameters (7 query params)
- `support_users_create` POST `/api/support-users/` (request body)
- `support_users_retrieve` GET `/api/support-users/{uuid}/` (path: uuid)
- `support_users_update` PUT `/api/support-users/{uuid}/` (path: uuid | request body)
- `support_users_partial_update` PATCH `/api/support-users/{uuid}/` (path: uuid | request body)
- `support_users_destroy` DELETE `/api/support-users/{uuid}/` (path: uuid)
- `support_users_connections_retrieve` GET `/api/support-users/{uuid}/connections/` (path: uuid)
- `support_users_merge` POST `/api/support-users/{uuid}/merge/` (path: uuid | request body)

## support-zammad-webhook
Module: `waldur_api_client.api.support_zammad_webhook`

- `support_zammad_webhook` POST `/api/support-zammad-webhook/` (request body)

## sync-issues
Module: `waldur_api_client.api.sync_issues`

- `sync_issues_retrieve` GET `/api/sync-issues/` — This view triggers synchronization of issues from backend (no params)
- `sync_issues` POST `/api/sync-issues/` — This view triggers synchronization of issues from backend (no params)

## system-logs
Module: `waldur_api_client.api.system_logs`

- `system_logs_list` GET `/api/system-logs/` (9 query params)
- `system_logs_count` HEAD `/api/system-logs/` — Get number of items in the collection matching the request parameters (9 query params)
- `system_logs_instances_list` GET `/api/system-logs/instances/` — List system log instances (9 query params)
- `system_logs_instances_count` HEAD `/api/system-logs/instances/` — List system log instances (9 query params)
- `system_logs_stats_retrieve` GET `/api/system-logs/stats/` — Get system log statistics (no params)
- `system_logs_stats_count` HEAD `/api/system-logs/stats/` — Get system log statistics (no params)
- `system_logs_retrieve` GET `/api/system-logs/{id}/` (path: id)

## user-action-executions
Module: `waldur_api_client.api.user_action_executions`

- `user_action_executions_list` GET `/api/user-action-executions/` (1 query param)
- `user_action_executions_count` HEAD `/api/user-action-executions/` — Get number of items in the collection matching the request parameters (1 query param)
- `user_action_executions_retrieve` GET `/api/user-action-executions/{id}/` (path: id)

## user-action-providers
Module: `waldur_api_client.api.user_action_providers`

- `user_action_providers_list` GET `/api/user-action-providers/` (no params)
- `user_action_providers_count` HEAD `/api/user-action-providers/` — Get number of items in the collection matching the request parameters (no params)
- `user_action_providers_retrieve` GET `/api/user-action-providers/{id}/` (path: id)

## user-actions
Module: `waldur_api_client.api.user_actions`

- `user_actions_list` GET `/api/user-actions/` (10 query params)
- `user_actions_count` HEAD `/api/user-actions/` — Get number of items in the collection matching the request parameters (10 query params)
- `user_actions_bulk_silence` POST `/api/user-actions/bulk_silence/` — Bulk silence actions by filters (request body)
- `user_actions_summary_retrieve` GET `/api/user-actions/summary/` — Get action summary counts (no params)
- `user_actions_summary_count` HEAD `/api/user-actions/summary/` — Get number of items in the collection matching the request parameters (no params)
- `user_actions_update_actions` POST `/api/user-actions/update_actions/` — Staff-only action to trigger recalculation of the actions of every user (request body)
- `user_actions_retrieve` GET `/api/user-actions/{uuid}/` (path: uuid)
- `user_actions_execute_action` POST `/api/user-actions/{uuid}/execute_action/` — Execute a corrective action (path: uuid | request body)
- `user_actions_silence` POST `/api/user-actions/{uuid}/silence/` — Silence an action temporarily or permanently (path: uuid | request body)
- `user_actions_unsilence` POST `/api/user-actions/{uuid}/unsilence/` — Remove silence from an action (path: uuid)

## user-agreements
Module: `waldur_api_client.api.user_agreements`

- `user_agreements_list` GET `/api/user-agreements/` — List user agreements (2 query params)
- `user_agreements_count` HEAD `/api/user-agreements/` — List user agreements (2 query params)
- `user_agreements_create` POST `/api/user-agreements/` (request body)
- `user_agreements_retrieve` GET `/api/user-agreements/{uuid}/` — Retrieve user agreement (path: uuid)
- `user_agreements_update` PUT `/api/user-agreements/{uuid}/` (path: uuid | request body)
- `user_agreements_partial_update` PATCH `/api/user-agreements/{uuid}/` (path: uuid | request body)
- `user_agreements_destroy` DELETE `/api/user-agreements/{uuid}/` (path: uuid)

## user-group-invitations
Module: `waldur_api_client.api.user_group_invitations`

- `user_group_invitations_list` GET `/api/user-group-invitations/` — List group invitations (8 query params)
- `user_group_invitations_count` HEAD `/api/user-group-invitations/` — List group invitations (8 query params)
- `user_group_invitations_create` POST `/api/user-group-invitations/` — Create group invitation (request body)
- `user_group_invitations_retrieve` GET `/api/user-group-invitations/{uuid}/` — Retrieve group invitation (path: uuid)
- `user_group_invitations_update` PUT `/api/user-group-invitations/{uuid}/` — Update a group invitation (path: uuid | request body)
- `user_group_invitations_partial_update` PATCH `/api/user-group-invitations/{uuid}/` — Partially update a group invitation (path: uuid | request body)
- `user_group_invitations_destroy` DELETE `/api/user-group-invitations/{uuid}/` — Delete a group invitation (path: uuid)
- `user_group_invitations_cancel` POST `/api/user-group-invitations/{uuid}/cancel/` — Cancel a group invitation (path: uuid)
- `user_group_invitations_projects_list` GET `/api/user-group-invitations/{uuid}/projects/` — List projects for a customer-scoped group invitation (path: uuid)
- `user_group_invitations_submit_request` POST `/api/user-group-invitations/{uuid}/submit_request/` — Submit a permission request (path: uuid | request body)

## user-invitations
Module: `waldur_api_client.api.user_invitations`

- `user_invitations_list` GET `/api/user-invitations/` — List user invitations (12 query params)
- `user_invitations_count` HEAD `/api/user-invitations/` — List user invitations (12 query params)
- `user_invitations_create` POST `/api/user-invitations/` — Create user invitation (request body)
- `user_invitations_approve` POST `/api/user-invitations/approve/` — Approve a requested invitation (request body)
- `user_invitations_check_duplicates` POST `/api/user-invitations/check-duplicates/` — Check for duplicate invitations (request body)
- `user_invitations_reject` POST `/api/user-invitations/reject/` — Reject a requested invitation (request body)
- `user_invitations_retrieve` GET `/api/user-invitations/{uuid}/` — Retrieve user invitation (path: uuid)
- `user_invitations_update` PUT `/api/user-invitations/{uuid}/` — Update user invitation (path: uuid | request body)
- `user_invitations_partial_update` PATCH `/api/user-invitations/{uuid}/` — Partially update user invitation (path: uuid | request body)
- `user_invitations_destroy` DELETE `/api/user-invitations/{uuid}/` — Delete user invitation (path: uuid)
- `user_invitations_accept` POST `/api/user-invitations/{uuid}/accept/` — Accept an invitation (path: uuid | request body)
- `user_invitations_cancel` POST `/api/user-invitations/{uuid}/cancel/` — Cancel an invitation (path: uuid)
- `user_invitations_check` POST `/api/user-invitations/{uuid}/check/` — Check invitation validity (path: uuid)
- `user_invitations_delete` POST `/api/user-invitations/{uuid}/delete/` — Delete an invitation (staff only) (path: uuid)
- `user_invitations_details_retrieve` GET `/api/user-invitations/{uuid}/details/` — Get public invitation details (path: uuid)
- `user_invitations_send` POST `/api/user-invitations/{uuid}/send/` — Resend an invitation (path: uuid)

## user-permission-requests
Module: `waldur_api_client.api.user_permission_requests`

- `user_permission_requests_list` GET `/api/user-permission-requests/` — List permission requests (6 query params)
- `user_permission_requests_count` HEAD `/api/user-permission-requests/` — List permission requests (6 query params)
- `user_permission_requests_retrieve` GET `/api/user-permission-requests/{uuid}/` — Retrieve permission request (path: uuid)
- `user_permission_requests_destroy` DELETE `/api/user-permission-requests/{uuid}/` — Delete a permission request (staff only) (path: uuid)
- `user_permission_requests_approve` POST `/api/user-permission-requests/{uuid}/approve/` — Approve a permission request (path: uuid | request body)
- `user_permission_requests_cancel_request` POST `/api/user-permission-requests/{uuid}/cancel_request/` — Cancel a permission request (path: uuid)
- `user_permission_requests_reject` POST `/api/user-permission-requests/{uuid}/reject/` — Reject a permission request (path: uuid | request body)

## user-permissions
Module: `waldur_api_client.api.user_permissions`

- `user_permissions_list` GET `/api/user-permissions/` — List user permissions (20 query params)
- `user_permissions_count` HEAD `/api/user-permissions/` — List user permissions (20 query params)
- `user_permissions_retrieve` GET `/api/user-permissions/{uuid}/` — Get permission details (path: uuid)
- `user_permissions_restore` POST `/api/user-permissions/{uuid}/restore/` — Restore a revoked user role (path: uuid | request body)
- `user_permissions_revoke` POST `/api/user-permissions/{uuid}/revoke/` — Revoke a user role (path: uuid | request body)

## users
Module: `waldur_api_client.api.users`

- `users_list` GET `/api/users/` (27 query params)
- `users_count` HEAD `/api/users/` — Get number of items in the collection matching the request parameters (26 query params)
- `users_create` POST `/api/users/` (request body)
- `users_confirm_email` POST `/api/users/confirm_email/` — Confirm email change (request body)
- `users_dashboard_general_stats_retrieve` GET `/api/users/dashboard-general-stats/` — Get general dashboard stats (no params)
- `users_dashboard_pending_actions_list` GET `/api/users/dashboard-pending-actions/` — Get pending dashboard actions feed (26 query params)
- `users_me_retrieve` GET `/api/users/me/` — Get current user details (1 query param)
- `users_me_count` HEAD `/api/users/me/` — Get current user details (no params)
- `users_me_cookie_consent_update` PUT `/api/users/me/cookie-consent/` — Record the current user's cookie consent (request body)
- `users_profile_completeness_retrieve` GET `/api/users/profile_completeness/` — Check profile completeness (no params)
- `users_profile_completeness_count` HEAD `/api/users/profile_completeness/` — Check profile completeness (no params)
- `users_scim_sync_all` POST `/api/users/scim_sync_all/` — Trigger SCIM synchronization for all users (no params)
- `users_user_active_status_count_list` GET `/api/users/user_active_status_count/` — Get user counts by active status (26 query params)
- `users_user_active_status_count_count` HEAD `/api/users/user_active_status_count/` — Get user counts by active status (26 query params)
- `users_user_language_count_list` GET `/api/users/user_language_count/` — Get user counts by preferred language (26 query params)
- `users_user_language_count_count` HEAD `/api/users/user_language_count/` — Get user counts by preferred language (26 query params)
- `users_user_registration_trend_list` GET `/api/users/user_registration_trend/` — Get user registration trends by month (26 query params)
- `users_user_registration_trend_count` HEAD `/api/users/user_registration_trend/` — Get user registration trends by month (26 query params)
- `users_retrieve` GET `/api/users/{uuid}/` (path: uuid | 1 query param)
- `users_update` PUT `/api/users/{uuid}/` (path: uuid | request body)
- `users_partial_update` PATCH `/api/users/{uuid}/` (path: uuid | request body)
- `users_destroy` DELETE `/api/users/{uuid}/` (path: uuid)
- `users_cancel_change_email` POST `/api/users/{uuid}/cancel_change_email/` — Cancel email change request (path: uuid)
- `users_change_email` POST `/api/users/{uuid}/change_email/` — Request email change (path: uuid | request body)
- `users_change_password` POST `/api/users/{uuid}/change_password/` — Change user password (path: uuid | request body)
- `users_data_access_retrieve` GET `/api/users/{uuid}/data_access/` — Get user data access visibility (path: uuid)
- `users_data_access_history_list` GET `/api/users/{uuid}/data_access_history/` — Get user data access history (path: uuid | 29 query params)
- `users_features_retrieve` GET `/api/users/{uuid}/features/` — Effective feature flags of a user (path: uuid)
- `users_history_list` GET `/api/users/{uuid}/history/` — Get version history (path: uuid | 28 query params)
- `users_history_at_retrieve` GET `/api/users/{uuid}/history/at/` — Get object state at a specific timestamp (path: uuid | 1 query param)
- `users_identity_bridge_status_retrieve` GET `/api/users/{uuid}/identity_bridge_status/` — Get identity bridge status for a user (path: uuid)
- `users_pull_remote_user` POST `/api/users/{uuid}/pull_remote_user/` — Synchronize user details from eduTEAMS (path: uuid)
- `users_pull_scim_attributes` POST `/api/users/{uuid}/pull_scim_attributes/` — Pull SCIM attributes from external IdP for this user (path: uuid)
- `users_refresh_token` POST `/api/users/{uuid}/refresh_token/` — Refresh user auth token (path: uuid)
- `users_remove_password` POST `/api/users/{uuid}/remove_password/` — Remove user password (path: uuid)
- `users_send_notification` POST `/api/users/{uuid}/send_notification/` — Send action notification to a specific user (path: uuid)
- `users_token_retrieve` GET `/api/users/{uuid}/token/` — Get user auth token (path: uuid)
- `users_update_actions` POST `/api/users/{uuid}/update_actions/` — Recalculate user actions for a specific user (path: uuid | request body)

## version
Module: `waldur_api_client.api.version`

- `version_retrieve` GET `/api/version/` — Get application version (no params)

## vmware-clusters
Module: `waldur_api_client.api.vmware_clusters`

- `vmware_clusters_list` GET `/api/vmware-clusters/` (5 query params)
- `vmware_clusters_count` HEAD `/api/vmware-clusters/` — Get number of items in the collection matching the request parameters (5 query params)
- `vmware_clusters_retrieve` GET `/api/vmware-clusters/{uuid}/` (path: uuid)

## vmware-datastores
Module: `waldur_api_client.api.vmware_datastores`

- `vmware_datastores_list` GET `/api/vmware-datastores/` (5 query params)
- `vmware_datastores_count` HEAD `/api/vmware-datastores/` — Get number of items in the collection matching the request parameters (5 query params)
- `vmware_datastores_retrieve` GET `/api/vmware-datastores/{uuid}/` (path: uuid)

## vmware-disks
Module: `waldur_api_client.api.vmware_disks`

- `vmware_disks_list` GET `/api/vmware-disks/` (20 query params)
- `vmware_disks_count` HEAD `/api/vmware-disks/` — Get number of items in the collection matching the request parameters (19 query params)
- `vmware_disks_retrieve` GET `/api/vmware-disks/{uuid}/` (path: uuid | 1 query param)
- `vmware_disks_destroy` DELETE `/api/vmware-disks/{uuid}/` (path: uuid)
- `vmware_disks_extend` POST `/api/vmware-disks/{uuid}/extend/` — Increase disk capacity (path: uuid | request body)
- `vmware_disks_pull` POST `/api/vmware-disks/{uuid}/pull/` — Synchronize resource state (path: uuid)
- `vmware_disks_set_erred` POST `/api/vmware-disks/{uuid}/set_erred/` — Mark resource as ERRED (path: uuid | request body)
- `vmware_disks_set_ok` POST `/api/vmware-disks/{uuid}/set_ok/` — Mark resource as OK (path: uuid)
- `vmware_disks_unlink` POST `/api/vmware-disks/{uuid}/unlink/` — Unlink resource (path: uuid)

## vmware-folders
Module: `waldur_api_client.api.vmware_folders`

- `vmware_folders_list` GET `/api/vmware-folders/` (5 query params)
- `vmware_folders_count` HEAD `/api/vmware-folders/` — Get number of items in the collection matching the request parameters (5 query params)
- `vmware_folders_retrieve` GET `/api/vmware-folders/{uuid}/` (path: uuid)

## vmware-limits
Module: `waldur_api_client.api.vmware_limits`

- `vmware_limits_retrieve` GET `/api/vmware-limits/{uuid}/` (path: uuid)

## vmware-networks
Module: `waldur_api_client.api.vmware_networks`

- `vmware_networks_list` GET `/api/vmware-networks/` (6 query params)
- `vmware_networks_count` HEAD `/api/vmware-networks/` — Get number of items in the collection matching the request parameters (6 query params)
- `vmware_networks_retrieve` GET `/api/vmware-networks/{uuid}/` (path: uuid)

## vmware-ports
Module: `waldur_api_client.api.vmware_ports`

- `vmware_ports_list` GET `/api/vmware-ports/` (22 query params)
- `vmware_ports_count` HEAD `/api/vmware-ports/` — Get number of items in the collection matching the request parameters (21 query params)
- `vmware_ports_retrieve` GET `/api/vmware-ports/{uuid}/` (path: uuid | 1 query param)
- `vmware_ports_destroy` DELETE `/api/vmware-ports/{uuid}/` (path: uuid)
- `vmware_ports_pull` POST `/api/vmware-ports/{uuid}/pull/` — Synchronize resource state (path: uuid)
- `vmware_ports_set_erred` POST `/api/vmware-ports/{uuid}/set_erred/` — Mark resource as ERRED (path: uuid | request body)
- `vmware_ports_set_ok` POST `/api/vmware-ports/{uuid}/set_ok/` — Mark resource as OK (path: uuid)
- `vmware_ports_unlink` POST `/api/vmware-ports/{uuid}/unlink/` — Unlink resource (path: uuid)

## vmware-templates
Module: `waldur_api_client.api.vmware_templates`

- `vmware_templates_list` GET `/api/vmware-templates/` (4 query params)
- `vmware_templates_count` HEAD `/api/vmware-templates/` — Get number of items in the collection matching the request parameters (4 query params)
- `vmware_templates_retrieve` GET `/api/vmware-templates/{uuid}/` (path: uuid)

## vmware-virtual-machine
Module: `waldur_api_client.api.vmware_virtual_machine`

- `vmware_virtual_machine_list` GET `/api/vmware-virtual-machine/` (19 query params)
- `vmware_virtual_machine_count` HEAD `/api/vmware-virtual-machine/` — Get number of items in the collection matching the request parameters (18 query params)
- `vmware_virtual_machine_create` POST `/api/vmware-virtual-machine/` (request body)
- `vmware_virtual_machine_retrieve` GET `/api/vmware-virtual-machine/{uuid}/` (path: uuid | 1 query param)
- `vmware_virtual_machine_update` PUT `/api/vmware-virtual-machine/{uuid}/` (path: uuid | request body)
- `vmware_virtual_machine_partial_update` PATCH `/api/vmware-virtual-machine/{uuid}/` (path: uuid | request body)
- `vmware_virtual_machine_destroy` DELETE `/api/vmware-virtual-machine/{uuid}/` (path: uuid)
- `vmware_virtual_machine_console_retrieve` GET `/api/vmware-virtual-machine/{uuid}/console/` — This endpoint provides access to Virtual Machine Remote Console aka VMRC (path: uuid)
- `vmware_virtual_machine_create_disk` POST `/api/vmware-virtual-machine/{uuid}/create_disk/` (path: uuid | request body)
- `vmware_virtual_machine_create_port` POST `/api/vmware-virtual-machine/{uuid}/create_port/` (path: uuid | request body)
- `vmware_virtual_machine_pull` POST `/api/vmware-virtual-machine/{uuid}/pull/` — Synchronize resource state (path: uuid)
- `vmware_virtual_machine_reboot_guest` POST `/api/vmware-virtual-machine/{uuid}/reboot_guest/` (path: uuid)
- `vmware_virtual_machine_reset` POST `/api/vmware-virtual-machine/{uuid}/reset/` (path: uuid)
- `vmware_virtual_machine_set_erred` POST `/api/vmware-virtual-machine/{uuid}/set_erred/` — Mark resource as ERRED (path: uuid | request body)
- `vmware_virtual_machine_set_ok` POST `/api/vmware-virtual-machine/{uuid}/set_ok/` — Mark resource as OK (path: uuid)
- `vmware_virtual_machine_shutdown_guest` POST `/api/vmware-virtual-machine/{uuid}/shutdown_guest/` (path: uuid)
- `vmware_virtual_machine_start` POST `/api/vmware-virtual-machine/{uuid}/start/` (path: uuid)
- `vmware_virtual_machine_stop` POST `/api/vmware-virtual-machine/{uuid}/stop/` (path: uuid)
- `vmware_virtual_machine_suspend` POST `/api/vmware-virtual-machine/{uuid}/suspend/` (path: uuid)
- `vmware_virtual_machine_unlink` POST `/api/vmware-virtual-machine/{uuid}/unlink/` — Unlink resource (path: uuid)
- `vmware_virtual_machine_web_console_retrieve` GET `/api/vmware-virtual-machine/{uuid}/web_console/` — This endpoint provides access to HTML Console aka WMKS (path: uuid)

## web-shell-ticket
Module: `waldur_api_client.api.web_shell_ticket`

- `web_shell_ticket` POST `/api/web-shell-ticket/` — Open a web shell session (no params)
