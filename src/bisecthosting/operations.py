"""Generated route catalog from the official Starbase OpenAPI schema."""

OPERATIONS = {
    "accept_organization_invite": {
        "method": "POST",
        "path": "/api/client/organizations/{organization}/invite/accept",
        "operation_id": "Accept Organization Invite."
    },
    "activate_custom_theme": {
        "method": "POST",
        "path": "/api/client/account/themes/{theme}/activate",
        "operation_id": "Activate Custom Theme."
    },
    "activate_organization": {
        "method": "PATCH",
        "path": "/api/client/organizations/{organization}/activate",
        "operation_id": "Activate Organization."
    },
    "activate_user_boost": {
        "method": "POST",
        "path": "/api/client/servers/{server}/user-boost",
        "operation_id": "Activate User Boost."
    },
    "add_organization_member": {
        "method": "POST",
        "path": "/api/client/organizations/{organization}/members",
        "operation_id": "Add Organization Member."
    },
    "assign_servers": {
        "method": "POST",
        "path": "/api/client/fleets/{fleet}/servers/assign",
        "operation_id": "Assign Servers."
    },
    "bulk_add_subuser": {
        "method": "POST",
        "path": "/api/client/bulk/subusers",
        "operation_id": "Bulk Add Subuser."
    },
    "bulk_power_action": {
        "method": "POST",
        "path": "/api/client/bulk/power",
        "operation_id": "Bulk Power Action."
    },
    "bulk_power_action_post": {
        "method": "POST",
        "path": "/api/client/fleets/{fleet}/servers/power",
        "operation_id": "Bulk Power Action."
    },
    "bulk_reinstall_action": {
        "method": "POST",
        "path": "/api/client/bulk/reinstall",
        "operation_id": "Bulk Reinstall Action."
    },
    "bulk_remove_subuser": {
        "method": "POST",
        "path": "/api/client/bulk/subusers/remove",
        "operation_id": "Bulk Remove Subuser."
    },
    "bulk_tags_action": {
        "method": "POST",
        "path": "/api/client/bulk/tags",
        "operation_id": "Bulk Tags Action."
    },
    "cancel_live_activity_task": {
        "method": "POST",
        "path": "/api/client/servers/{server}/live-activity/{taskId}",
        "operation_id": "Cancel Live Activity Task."
    },
    "cancel_user_boost": {
        "method": "POST",
        "path": "/api/client/servers/{server}/user-boost/cancel",
        "operation_id": "Cancel User Boost."
    },
    "change_docker_image": {
        "method": "PUT",
        "path": "/api/client/servers/{server}/settings/docker-image",
        "operation_id": "Change Docker Image."
    },
    "change_file_permissions": {
        "method": "POST",
        "path": "/api/client/servers/{server}/files/chmod",
        "operation_id": "Change File Permissions."
    },
    "change_server_egg": {
        "method": "PUT",
        "path": "/api/client/servers/{server}/settings/update-egg",
        "operation_id": "Change Server Egg."
    },
    "check_directory_size": {
        "method": "POST",
        "path": "/api/client/servers/{server}/files/size",
        "operation_id": "Check Directory Size."
    },
    "complete_discord_oauth_callback": {
        "method": "GET",
        "path": "/api/client/account/discord/callback",
        "operation_id": "Complete Discord OAuth Callback."
    },
    "compress_files": {
        "method": "POST",
        "path": "/api/client/servers/{server}/files/compress",
        "operation_id": "Compress Files."
    },
    "configure_match_crash_detection": {
        "method": "PUT",
        "path": "/api/client/servers/{server}/settings/detection",
        "operation_id": "Configure Match & Crash Detection."
    },
    "configure_starcatcher": {
        "method": "POST",
        "path": "/api/client/servers/{server}/settings/starcatcher",
        "operation_id": "Configure Starcatcher."
    },
    "copy_file": {
        "method": "POST",
        "path": "/api/client/servers/{server}/files/copy",
        "operation_id": "Copy File."
    },
    "create_allocation": {
        "method": "POST",
        "path": "/api/client/servers/{server}/network/allocations",
        "operation_id": "Create Allocation."
    },
    "create_api_key": {
        "method": "POST",
        "path": "/api/client/account/api-keys",
        "operation_id": "Create API Key."
    },
    "create_custom_theme": {
        "method": "POST",
        "path": "/api/client/account/themes",
        "operation_id": "Create Custom Theme."
    },
    "create_database": {
        "method": "POST",
        "path": "/api/client/servers/{server}/databases",
        "operation_id": "Create Database."
    },
    "create_directory": {
        "method": "POST",
        "path": "/api/client/servers/{server}/files/create-folder",
        "operation_id": "Create Directory."
    },
    "create_fleet": {
        "method": "POST",
        "path": "/api/client/fleets",
        "operation_id": "Create Fleet."
    },
    "create_note": {
        "method": "PUT",
        "path": "/api/client/servers/{server}/note",
        "operation_id": "Create Note."
    },
    "create_organization": {
        "method": "POST",
        "path": "/api/client/organizations",
        "operation_id": "Create Organization."
    },
    "create_reverse_proxy": {
        "method": "POST",
        "path": "/api/client/servers/{server}/network/reverse-proxy",
        "operation_id": "Create Reverse Proxy."
    },
    "create_schedule": {
        "method": "POST",
        "path": "/api/client/servers/{server}/schedules",
        "operation_id": "Create Schedule."
    },
    "create_subdomain": {
        "method": "POST",
        "path": "/api/client/servers/{server}/network/subdomain",
        "operation_id": "Create Subdomain."
    },
    "create_subuser": {
        "method": "POST",
        "path": "/api/client/servers/{server}/users",
        "operation_id": "Create Subuser."
    },
    "create_task": {
        "method": "POST",
        "path": "/api/client/servers/{server}/schedules/{schedule}/tasks",
        "operation_id": "Create Task."
    },
    "create_user_backup": {
        "method": "POST",
        "path": "/api/client/servers/{server}/userbackups",
        "operation_id": "Create User Backup."
    },
    "decline_organization_invite": {
        "method": "POST",
        "path": "/api/client/organizations/{organization}/invite/decline",
        "operation_id": "Decline Organization Invite."
    },
    "decompress_file": {
        "method": "POST",
        "path": "/api/client/servers/{server}/files/decompress",
        "operation_id": "Decompress File."
    },
    "delete_all_offline_players": {
        "method": "DELETE",
        "path": "/api/client/servers/{server}/player/all",
        "operation_id": "Delete All Offline Players."
    },
    "delete_allocation": {
        "method": "DELETE",
        "path": "/api/client/servers/{server}/network/allocations/{allocation}",
        "operation_id": "Delete Allocation."
    },
    "delete_api_key": {
        "method": "DELETE",
        "path": "/api/client/account/api-keys/{identifier}",
        "operation_id": "Delete API Key."
    },
    "delete_custom_theme": {
        "method": "DELETE",
        "path": "/api/client/account/themes/{theme}",
        "operation_id": "Delete Custom Theme."
    },
    "delete_database": {
        "method": "DELETE",
        "path": "/api/client/servers/{server}/databases/{database}",
        "operation_id": "Delete Database."
    },
    "delete_datapack": {
        "method": "DELETE",
        "path": "/api/client/servers/{server}/minecraft/datapacks/{datapackId}",
        "operation_id": "Delete Datapack."
    },
    "delete_files": {
        "method": "POST",
        "path": "/api/client/servers/{server}/files/delete",
        "operation_id": "Delete Files."
    },
    "delete_fleet": {
        "method": "DELETE",
        "path": "/api/client/fleets/{fleet}",
        "operation_id": "Delete Fleet."
    },
    "delete_instance": {
        "method": "DELETE",
        "path": "/api/client/servers/{server}/instances/{instance}/remove",
        "operation_id": "Delete Instance."
    },
    "delete_note": {
        "method": "DELETE",
        "path": "/api/client/servers/{server}/note/{noteid}",
        "operation_id": "Delete Note."
    },
    "delete_organization": {
        "method": "DELETE",
        "path": "/api/client/organizations/{organization}",
        "operation_id": "Delete Organization."
    },
    "delete_player": {
        "method": "DELETE",
        "path": "/api/client/servers/{server}/player/{player}",
        "operation_id": "Delete Player."
    },
    "delete_plugin": {
        "method": "DELETE",
        "path": "/api/client/servers/{server}/minecraft/plugins/{pluginId}",
        "operation_id": "Delete Plugin."
    },
    "delete_reverse_proxy": {
        "method": "DELETE",
        "path": "/api/client/servers/{server}/network/reverse-proxy/{reverseProxy}",
        "operation_id": "Delete Reverse Proxy."
    },
    "delete_schedule": {
        "method": "DELETE",
        "path": "/api/client/servers/{server}/schedules/{schedule}",
        "operation_id": "Delete Schedule."
    },
    "delete_subdomain": {
        "method": "DELETE",
        "path": "/api/client/servers/{server}/network/subdomain",
        "operation_id": "Delete Subdomain."
    },
    "delete_subuser": {
        "method": "DELETE",
        "path": "/api/client/servers/{server}/users/{user}",
        "operation_id": "Delete Subuser."
    },
    "delete_task": {
        "method": "DELETE",
        "path": "/api/client/servers/{server}/schedules/{schedule}/tasks/{task}",
        "operation_id": "Delete Task."
    },
    "delete_user_backup": {
        "method": "DELETE",
        "path": "/api/client/servers/{server}/userbackups/{user_backup}/remove",
        "operation_id": "Delete User Backup."
    },
    "disable_2fa": {
        "method": "POST",
        "path": "/api/client/account/two-factor/disable",
        "operation_id": "Disable 2FA."
    },
    "disable_client_side_mods": {
        "method": "POST",
        "path": "/api/client/servers/{server}/client-mods/disable",
        "operation_id": "Disable Client-Side Mods."
    },
    "disconnect_discord_account": {
        "method": "POST",
        "path": "/api/client/account/discord/disconnect",
        "operation_id": "Disconnect Discord Account."
    },
    "dismiss_jar_prompt": {
        "method": "POST",
        "path": "/api/client/servers/{server}/startup/dismiss-jar-prompt",
        "operation_id": "Dismiss Jar Prompt."
    },
    "dispatch_command": {
        "method": "POST",
        "path": "/api/client/fleets/{fleet}/servers/command",
        "operation_id": "Dispatch Command."
    },
    "download_backup": {
        "method": "POST",
        "path": "/api/client/servers/{server}/dailybackups/{backup_id}/download",
        "operation_id": "Download Backup."
    },
    "download_file": {
        "method": "GET",
        "path": "/api/client/servers/{server}/files/download",
        "operation_id": "Download File."
    },
    "download_folder": {
        "method": "GET",
        "path": "/api/client/servers/{server}/files/download-folder",
        "operation_id": "Download Folder."
    },
    "download_instance": {
        "method": "POST",
        "path": "/api/client/servers/{server}/instances/{instance}/download",
        "operation_id": "Download Instance."
    },
    "download_remote_file_wget": {
        "method": "POST",
        "path": "/api/client/servers/{server}/files/wget",
        "operation_id": "Download Remote File (wget)."
    },
    "download_trash_files": {
        "method": "POST",
        "path": "/api/client/servers/{server}/files/download-trash",
        "operation_id": "Download Trash Files."
    },
    "download_user_backup": {
        "method": "POST",
        "path": "/api/client/servers/{server}/userbackups/{user_backup}/download",
        "operation_id": "Download User Backup."
    },
    "enable_2fa": {
        "method": "POST",
        "path": "/api/client/account/two-factor",
        "operation_id": "Enable 2FA."
    },
    "execute_schedule": {
        "method": "POST",
        "path": "/api/client/servers/{server}/schedules/{schedule}/execute",
        "operation_id": "Execute Schedule."
    },
    "fix_region_files": {
        "method": "PUT",
        "path": "/api/client/servers/{server}/files/region-fixer",
        "operation_id": "Fix Region Files."
    },
    "fleet_details": {
        "method": "GET",
        "path": "/api/client/fleets/{fleet}",
        "operation_id": "Fleet Details."
    },
    "fleet_server_install_states": {
        "method": "GET",
        "path": "/api/client/fleets/{fleet}/servers/install-states",
        "operation_id": "Fleet Server Install States."
    },
    "fleet_server_power_states": {
        "method": "GET",
        "path": "/api/client/fleets/{fleet}/servers/power-states",
        "operation_id": "Fleet Server Power States."
    },
    "fleet_telemetry": {
        "method": "GET",
        "path": "/api/client/fleets/{fleet}/telemetry",
        "operation_id": "Fleet Telemetry."
    },
    "generate_support_link": {
        "method": "POST",
        "path": "/api/client/servers/{server}/support/generate-link",
        "operation_id": "Generate Support Link."
    },
    "get_2fa_configuration": {
        "method": "GET",
        "path": "/api/client/account/two-factor",
        "operation_id": "Get 2FA Configuration."
    },
    "get_account_information": {
        "method": "GET",
        "path": "/api/client/account",
        "operation_id": "Get Account Information."
    },
    "get_activity_log_actors": {
        "method": "GET",
        "path": "/api/client/account/activity/actors",
        "operation_id": "Get Activity Log Actors."
    },
    "get_activity_log_event_keys": {
        "method": "GET",
        "path": "/api/client/account/activity/events",
        "operation_id": "Get Activity Log Event Keys."
    },
    "get_all_online_players": {
        "method": "GET",
        "path": "/api/client/servers/{server}/player/online",
        "operation_id": "Get All Online Players."
    },
    "get_connected_discord_user_data": {
        "method": "GET",
        "path": "/api/client/account/discord/userdata",
        "operation_id": "Get Connected Discord User Data."
    },
    "get_console_commands": {
        "method": "GET",
        "path": "/api/client/servers/{server}/console/console-commands",
        "operation_id": "Get Console Commands."
    },
    "get_discord_oauth_connect_url": {
        "method": "GET",
        "path": "/api/client/account/discord/connect",
        "operation_id": "Get Discord OAuth Connect URL."
    },
    "get_feature_toggles": {
        "method": "GET",
        "path": "/api/client/account/features",
        "operation_id": "Get Feature Toggles."
    },
    "get_feedback_attachment_upload_url": {
        "method": "POST",
        "path": "/api/client/account/feedback/attachments/upload-url",
        "operation_id": "Get Feedback Attachment Upload URL."
    },
    "get_file_contents": {
        "method": "POST",
        "path": "/api/client/servers/{server}/files/contents",
        "operation_id": "Get File Contents."
    },
    "get_file_information": {
        "method": "POST",
        "path": "/api/client/servers/{server}/files/info",
        "operation_id": "Get File Information."
    },
    "get_instance_configuration": {
        "method": "GET",
        "path": "/api/client/servers/{server}/instances/config",
        "operation_id": "Get Instance Configuration."
    },
    "get_instance_usage": {
        "method": "GET",
        "path": "/api/client/servers/{server}/instances/usage",
        "operation_id": "Get Instance Usage."
    },
    "get_live_activity_task_logs": {
        "method": "GET",
        "path": "/api/client/servers/{server}/live-activity/{taskId}",
        "operation_id": "Get Live Activity Task Logs."
    },
    "get_organization_image_upload_url": {
        "method": "POST",
        "path": "/api/client/organizations/images/upload-url",
        "operation_id": "Get Organization Image Upload URL."
    },
    "get_schedule": {
        "method": "GET",
        "path": "/api/client/servers/{server}/schedules/{schedule}",
        "operation_id": "Get Schedule."
    },
    "get_server_activity_logs": {
        "method": "GET",
        "path": "/api/client/servers/{server}/activity",
        "operation_id": "Get Server Activity Logs."
    },
    "get_server_details": {
        "method": "GET",
        "path": "/api/client/servers/{server}",
        "operation_id": "Get Server Details."
    },
    "get_server_resources": {
        "method": "GET",
        "path": "/api/client/servers/{server}/resources",
        "operation_id": "Get Server Resources."
    },
    "get_subuser": {
        "method": "GET",
        "path": "/api/client/servers/{server}/users/{user}",
        "operation_id": "Get Subuser."
    },
    "get_upload_url": {
        "method": "GET",
        "path": "/api/client/servers/{server}/files/upload",
        "operation_id": "Get Upload URL."
    },
    "get_user_activity_logs": {
        "method": "GET",
        "path": "/api/client/account/activity",
        "operation_id": "Get User Activity Logs."
    },
    "get_user_backup_configuration": {
        "method": "GET",
        "path": "/api/client/servers/{server}/userbackups/config",
        "operation_id": "Get User Backup Configuration."
    },
    "get_user_language": {
        "method": "GET",
        "path": "/api/client/account/language",
        "operation_id": "Get User Language."
    },
    "get_user_theme": {
        "method": "GET",
        "path": "/api/client/account/theme",
        "operation_id": "Get User Theme."
    },
    "get_websocket_credentials": {
        "method": "GET",
        "path": "/api/client/servers/{server}/websocket",
        "operation_id": "Get Websocket Credentials."
    },
    "import_mariadb_file": {
        "method": "POST",
        "path": "/api/client/servers/{server}/files/mariadb-import/{database}",
        "operation_id": "Import MariaDB File."
    },
    "import_mysql_file": {
        "method": "POST",
        "path": "/api/client/servers/{server}/files/mysql-import/{database}",
        "operation_id": "Import MySQL File."
    },
    "install_datapack": {
        "method": "POST",
        "path": "/api/client/servers/{server}/minecraft/datapacks/{datapack}/install",
        "operation_id": "Install Datapack."
    },
    "install_legacy_mod": {
        "method": "POST",
        "path": "/api/client/servers/{server}/mods/{mod}/install",
        "operation_id": "Install Legacy Mod."
    },
    "install_minecraft_jar": {
        "method": "POST",
        "path": "/api/client/servers/{server}/minecraft/jars/{jar}/install",
        "operation_id": "Install Minecraft JAR."
    },
    "install_mod_version": {
        "method": "POST",
        "path": "/api/client/servers/{server}/mods/version/install",
        "operation_id": "Install Mod Version."
    },
    "install_plugin": {
        "method": "POST",
        "path": "/api/client/servers/{server}/minecraft/plugins/{pluginFileId}/install",
        "operation_id": "Install Plugin."
    },
    "install_statsmod": {
        "method": "POST",
        "path": "/api/client/servers/{server}/statsmod/{id}/install",
        "operation_id": "Install StatsMod."
    },
    "install_steam_mod": {
        "method": "POST",
        "path": "/api/client/servers/{server}/steam/install",
        "operation_id": "Install Steam Mod."
    },
    "list_allocations": {
        "method": "GET",
        "path": "/api/client/servers/{server}/network/allocations",
        "operation_id": "List Allocations."
    },
    "list_announcements": {
        "method": "GET",
        "path": "/api/client/servers/{server}/announcements",
        "operation_id": "List Announcements."
    },
    "list_api_keys": {
        "method": "GET",
        "path": "/api/client/account/api-keys",
        "operation_id": "List API Keys."
    },
    "list_available_statsmods": {
        "method": "GET",
        "path": "/api/client/servers/{server}/statsmod/list",
        "operation_id": "List Available StatsMods."
    },
    "list_backup_contents": {
        "method": "GET",
        "path": "/api/client/servers/{server}/dailybackups/{backup_id}/list",
        "operation_id": "List Backup Contents."
    },
    "list_bulk_subusers": {
        "method": "GET",
        "path": "/api/client/bulk/subusers",
        "operation_id": "List Bulk Subusers."
    },
    "list_client_side_mods": {
        "method": "GET",
        "path": "/api/client/servers/{server}/client-mods",
        "operation_id": "List Client-Side Mods."
    },
    "list_custom_themes": {
        "method": "GET",
        "path": "/api/client/account/themes",
        "operation_id": "List Custom Themes."
    },
    "list_daily_backups": {
        "method": "GET",
        "path": "/api/client/servers/{server}/dailybackups",
        "operation_id": "List Daily Backups."
    },
    "list_databases": {
        "method": "GET",
        "path": "/api/client/servers/{server}/databases",
        "operation_id": "List Databases."
    },
    "list_datapack_worlds": {
        "method": "GET",
        "path": "/api/client/servers/{server}/minecraft/datapacks/worlds",
        "operation_id": "List Datapack Worlds."
    },
    "list_datapacks": {
        "method": "GET",
        "path": "/api/client/servers/{server}/minecraft/datapacks",
        "operation_id": "List Datapacks."
    },
    "list_detached_servers": {
        "method": "GET",
        "path": "/api/client/fleets/{fleet}/variables/detached-servers",
        "operation_id": "List Detached Servers."
    },
    "list_egg_startup_variables": {
        "method": "GET",
        "path": "/api/client/fleets/eggs/{egg}/variables",
        "operation_id": "List Egg Startup Variables."
    },
    "list_eligible_servers": {
        "method": "GET",
        "path": "/api/client/fleets/{fleet}/eligible-servers",
        "operation_id": "List Eligible Servers."
    },
    "list_files": {
        "method": "GET",
        "path": "/api/client/servers/{server}/files/list",
        "operation_id": "List Files."
    },
    "list_fleet_eggs": {
        "method": "GET",
        "path": "/api/client/fleets/eggs",
        "operation_id": "List Fleet Eggs."
    },
    "list_fleet_servers": {
        "method": "GET",
        "path": "/api/client/fleets/{fleet}/servers",
        "operation_id": "List Fleet Servers."
    },
    "list_fleet_variables": {
        "method": "GET",
        "path": "/api/client/fleets/{fleet}/variables",
        "operation_id": "List Fleet Variables."
    },
    "list_fleets": {
        "method": "GET",
        "path": "/api/client/fleets",
        "operation_id": "List Fleets."
    },
    "list_import_providers": {
        "method": "GET",
        "path": "/api/client/servers/{server}/server-import/providers",
        "operation_id": "List Import Providers."
    },
    "list_installed_datapacks": {
        "method": "GET",
        "path": "/api/client/servers/{server}/minecraft/datapacks/installed",
        "operation_id": "List Installed Datapacks."
    },
    "list_installed_plugins": {
        "method": "GET",
        "path": "/api/client/servers/{server}/minecraft/plugins/installed",
        "operation_id": "List Installed Plugins."
    },
    "list_installed_statsmods": {
        "method": "GET",
        "path": "/api/client/servers/{server}/statsmod",
        "operation_id": "List Installed StatsMods."
    },
    "list_instance_files": {
        "method": "POST",
        "path": "/api/client/servers/{server}/instances/{instance}/list",
        "operation_id": "List Instance Files."
    },
    "list_instances": {
        "method": "GET",
        "path": "/api/client/servers/{server}/instances",
        "operation_id": "List Instances."
    },
    "list_jars": {
        "method": "GET",
        "path": "/api/client/jars",
        "operation_id": "List JARs."
    },
    "list_locations": {
        "method": "GET",
        "path": "/api/client/locations",
        "operation_id": "List Locations."
    },
    "list_minecraft_modloaders": {
        "method": "GET",
        "path": "/api/client/servers/{server}/minecraft/modloaders",
        "operation_id": "List Minecraft Modloaders."
    },
    "list_mod_categories": {
        "method": "POST",
        "path": "/api/client/servers/{server}/mods/category",
        "operation_id": "List Mod Categories."
    },
    "list_mod_updates": {
        "method": "GET",
        "path": "/api/client/servers/{server}/mods/version/get",
        "operation_id": "List Mod Updates."
    },
    "list_mods": {
        "method": "GET",
        "path": "/api/client/servers/{server}/mods",
        "operation_id": "List Mods."
    },
    "list_move_destinations": {
        "method": "GET",
        "path": "/api/client/fleets/{fleet}/destinations",
        "operation_id": "List Move Destinations."
    },
    "list_nests": {
        "method": "GET",
        "path": "/api/client/nests",
        "operation_id": "List Nests."
    },
    "list_notes": {
        "method": "GET",
        "path": "/api/client/servers/{server}/notes",
        "operation_id": "List Notes."
    },
    "list_notifications": {
        "method": "GET",
        "path": "/api/client/notifications",
        "operation_id": "List Notifications."
    },
    "list_organization_invites": {
        "method": "GET",
        "path": "/api/client/organizations/invites",
        "operation_id": "List Organization Invites."
    },
    "list_organizations": {
        "method": "GET",
        "path": "/api/client/organizations",
        "operation_id": "List Organizations."
    },
    "list_players": {
        "method": "GET",
        "path": "/api/client/servers/{server}/player",
        "operation_id": "List Players."
    },
    "list_plugin_data": {
        "method": "GET",
        "path": "/api/client/servers/{server}/minecraft/wrapper",
        "operation_id": "List Plugin Data."
    },
    "list_plugins": {
        "method": "GET",
        "path": "/api/client/servers/{server}/minecraft/plugins",
        "operation_id": "List Plugins."
    },
    "list_regions": {
        "method": "GET",
        "path": "/api/client/locations/regions",
        "operation_id": "List Regions."
    },
    "list_reverse_proxies": {
        "method": "GET",
        "path": "/api/client/servers/{server}/network/reverse-proxy",
        "operation_id": "List Reverse Proxies."
    },
    "list_schedules": {
        "method": "GET",
        "path": "/api/client/servers/{server}/schedules",
        "operation_id": "List Schedules."
    },
    "list_server_tags": {
        "method": "GET",
        "path": "/api/client/tags",
        "operation_id": "List Server Tags."
    },
    "list_servers": {
        "method": "GET",
        "path": "/api/client",
        "operation_id": "List Servers."
    },
    "list_stats_mods": {
        "method": "GET",
        "path": "/api/client/statsmods",
        "operation_id": "List Stats Mods."
    },
    "list_subusers": {
        "method": "GET",
        "path": "/api/client/servers/{server}/users",
        "operation_id": "List Subusers."
    },
    "list_system_permissions": {
        "method": "GET",
        "path": "/api/client/permissions",
        "operation_id": "List System Permissions."
    },
    "list_trash_dates": {
        "method": "GET",
        "path": "/api/client/servers/{server}/files/trash",
        "operation_id": "List Trash Dates."
    },
    "list_trash_files": {
        "method": "GET",
        "path": "/api/client/servers/{server}/files/list-trash",
        "operation_id": "List Trash Files."
    },
    "list_user_backup_files": {
        "method": "GET",
        "path": "/api/client/servers/{server}/userbackups/{user_backup}/list",
        "operation_id": "List User Backup Files."
    },
    "list_user_backups": {
        "method": "GET",
        "path": "/api/client/servers/{server}/userbackups",
        "operation_id": "List User Backups."
    },
    "list_variables": {
        "method": "GET",
        "path": "/api/client/servers/{server}/startup",
        "operation_id": "List Variables."
    },
    "lock_unlock_fleet_variable": {
        "method": "POST",
        "path": "/api/client/fleets/{fleet}/variables/lock",
        "operation_id": "Lock/Unlock Fleet Variable."
    },
    "mark_notification_as_read": {
        "method": "POST",
        "path": "/api/client/notifications/{notification_id}/mark-as-read",
        "operation_id": "Mark Notification as Read."
    },
    "move_servers": {
        "method": "POST",
        "path": "/api/client/fleets/{fleet}/servers/move",
        "operation_id": "Move Servers."
    },
    "organization_details": {
        "method": "GET",
        "path": "/api/client/organizations/{organization}",
        "operation_id": "Organization Details."
    },
    "pull_remote_file": {
        "method": "POST",
        "path": "/api/client/servers/{server}/files/pull",
        "operation_id": "Pull Remote File."
    },
    "query_mods": {
        "method": "POST",
        "path": "/api/client/servers/{server}/mods/query",
        "operation_id": "Query Mods."
    },
    "recache_mod": {
        "method": "POST",
        "path": "/api/client/servers/{server}/mods/{mod}/cache",
        "operation_id": "Recache Mod."
    },
    "reinstall_server": {
        "method": "POST",
        "path": "/api/client/servers/{server}/settings/reinstall",
        "operation_id": "Reinstall Server."
    },
    "remove_organization_member": {
        "method": "POST",
        "path": "/api/client/organizations/{organization}/members/remove",
        "operation_id": "Remove Organization Member."
    },
    "rename_files": {
        "method": "PUT",
        "path": "/api/client/servers/{server}/files/rename",
        "operation_id": "Rename Files."
    },
    "rename_instance": {
        "method": "POST",
        "path": "/api/client/servers/{server}/instances/{instance}/rename",
        "operation_id": "Rename Instance."
    },
    "rename_server": {
        "method": "POST",
        "path": "/api/client/servers/{server}/settings/rename",
        "operation_id": "Rename Server."
    },
    "rename_user_backup": {
        "method": "POST",
        "path": "/api/client/servers/{server}/userbackups/{user_backup}/rename",
        "operation_id": "Rename User Backup."
    },
    "resend_organization_invite": {
        "method": "POST",
        "path": "/api/client/organizations/{organization}/members/resend",
        "operation_id": "Resend Organization Invite."
    },
    "restore_backup": {
        "method": "POST",
        "path": "/api/client/servers/{server}/dailybackups/{backup_id}/restore",
        "operation_id": "Restore Backup."
    },
    "restore_trash_files": {
        "method": "POST",
        "path": "/api/client/servers/{server}/files/restore-trash",
        "operation_id": "Restore Trash Files."
    },
    "restore_user_backup": {
        "method": "POST",
        "path": "/api/client/servers/{server}/userbackups/{user_backup}/restore",
        "operation_id": "Restore User Backup."
    },
    "retry_server_install": {
        "method": "POST",
        "path": "/api/client/servers/{server}/settings/retry-install",
        "operation_id": "Retry Server Install."
    },
    "rotate_password": {
        "method": "POST",
        "path": "/api/client/servers/{server}/databases/{database}/rotate-password",
        "operation_id": "Rotate Password."
    },
    "rsync_remote_files": {
        "method": "POST",
        "path": "/api/client/servers/{server}/files/rsync",
        "operation_id": "Rsync Remote Files."
    },
    "search_file": {
        "method": "POST",
        "path": "/api/client/servers/{server}/files/search",
        "operation_id": "Search File."
    },
    "search_fleet_servers": {
        "method": "GET",
        "path": "/api/client/fleets/servers/search",
        "operation_id": "Search Fleet Servers."
    },
    "search_minecraft_modpacks": {
        "method": "GET",
        "path": "/api/client/servers/{server}/minecraft/jars",
        "operation_id": "Search Minecraft Modpacks."
    },
    "send_command": {
        "method": "POST",
        "path": "/api/client/servers/{server}/command",
        "operation_id": "Send Command."
    },
    "send_power_command": {
        "method": "POST",
        "path": "/api/client/servers/{server}/power",
        "operation_id": "Send Power Command."
    },
    "set_linked_instance_name": {
        "method": "POST",
        "path": "/api/client/servers/{server}/settings/linked-instance-name",
        "operation_id": "Set Linked Instance Name."
    },
    "set_minecraft_jar": {
        "method": "POST",
        "path": "/api/client/servers/{server}/minecraft/jars/{jar}/install-raw",
        "operation_id": "Set Minecraft Jar."
    },
    "start_server_import": {
        "method": "POST",
        "path": "/api/client/servers/{server}/server-import",
        "operation_id": "Start Server Import."
    },
    "submit_feedback": {
        "method": "POST",
        "path": "/api/client/account/feedback",
        "operation_id": "Submit Feedback."
    },
    "swap_active_instance": {
        "method": "POST",
        "path": "/api/client/servers/{server}/instances/{instance}/swap",
        "operation_id": "Swap Active Instance."
    },
    "swap_server_game": {
        "method": "POST",
        "path": "/api/client/servers/{server}/settings/swap-game",
        "operation_id": "Swap Server Game."
    },
    "tail_console_log": {
        "method": "GET",
        "path": "/api/client/servers/{server}/console",
        "operation_id": "Tail Console Log."
    },
    "test_import_connection": {
        "method": "POST",
        "path": "/api/client/servers/{server}/server-import/test-connection",
        "operation_id": "Test Import Connection."
    },
    "toggle_fleet_variable": {
        "method": "POST",
        "path": "/api/client/fleets/{fleet}/variables/toggle",
        "operation_id": "Toggle Fleet Variable."
    },
    "toggle_variable": {
        "method": "PUT",
        "path": "/api/client/servers/{server}/startup/toggle",
        "operation_id": "Toggle Variable."
    },
    "toggle_variable_detachment": {
        "method": "PUT",
        "path": "/api/client/servers/{server}/startup/detach",
        "operation_id": "Toggle Variable Detachment."
    },
    "transfer_mariadb_database": {
        "method": "POST",
        "path": "/api/client/servers/{server}/files/mariadb-transfer/{database}",
        "operation_id": "Transfer MariaDB Database."
    },
    "transfer_mysql_database": {
        "method": "POST",
        "path": "/api/client/servers/{server}/files/mysql-transfer/{database}",
        "operation_id": "Transfer MySQL Database."
    },
    "transfer_organization_ownership": {
        "method": "POST",
        "path": "/api/client/organizations/{organization}/transfer-ownership",
        "operation_id": "Transfer Organization Ownership."
    },
    "unassign_servers": {
        "method": "POST",
        "path": "/api/client/fleets/{fleet}/servers/unassign",
        "operation_id": "Unassign Servers."
    },
    "uninstall_legacy_mod": {
        "method": "POST",
        "path": "/api/client/servers/{server}/mods/{mod}/uninstall",
        "operation_id": "Uninstall Legacy Mod."
    },
    "uninstall_mod_version": {
        "method": "POST",
        "path": "/api/client/servers/{server}/mods/version/uninstall",
        "operation_id": "Uninstall Mod Version."
    },
    "uninstall_statsmod": {
        "method": "POST",
        "path": "/api/client/servers/{server}/statsmod/uninstall",
        "operation_id": "Uninstall StatsMod."
    },
    "update_all_mods": {
        "method": "POST",
        "path": "/api/client/servers/{server}/mods/version/updateAll",
        "operation_id": "Update All Mods."
    },
    "update_allocation": {
        "method": "POST",
        "path": "/api/client/servers/{server}/network/allocations/{allocation}",
        "operation_id": "Update Allocation."
    },
    "update_b_link_name": {
        "method": "POST",
        "path": "/api/client/servers/{server}/settings/blink/name",
        "operation_id": "Update B-Link Name."
    },
    "update_b_link_public_status": {
        "method": "POST",
        "path": "/api/client/servers/{server}/settings/blink/public",
        "operation_id": "Update B-Link Public Status."
    },
    "update_chat_regex": {
        "method": "POST",
        "path": "/api/client/servers/{server}/chat-regex",
        "operation_id": "Update Chat Regex."
    },
    "update_config_option": {
        "method": "POST",
        "path": "/api/client/servers/{server}/configs/{config_id}",
        "operation_id": "Update Config Option."
    },
    "update_custom_theme": {
        "method": "PATCH",
        "path": "/api/client/account/themes/{theme}",
        "operation_id": "Update Custom Theme."
    },
    "update_feature_toggles": {
        "method": "PUT",
        "path": "/api/client/account/features",
        "operation_id": "Update Feature Toggles."
    },
    "update_fleet": {
        "method": "PATCH",
        "path": "/api/client/fleets/{fleet}",
        "operation_id": "Update Fleet."
    },
    "update_fleet_variable": {
        "method": "POST",
        "path": "/api/client/fleets/{fleet}/variables/variable",
        "operation_id": "Update Fleet Variable."
    },
    "update_note": {
        "method": "POST",
        "path": "/api/client/servers/{server}/note/{noteid}",
        "operation_id": "Update Note."
    },
    "update_organization": {
        "method": "PATCH",
        "path": "/api/client/organizations/{organization}",
        "operation_id": "Update Organization."
    },
    "update_organization_member_access": {
        "method": "POST",
        "path": "/api/client/organizations/{organization}/members/access",
        "operation_id": "Update Organization Member Access."
    },
    "update_schedule": {
        "method": "POST",
        "path": "/api/client/servers/{server}/schedules/{schedule}",
        "operation_id": "Update Schedule."
    },
    "update_server": {
        "method": "POST",
        "path": "/api/client/servers/{server}/settings/update",
        "operation_id": "Update Server."
    },
    "update_server_location": {
        "method": "POST",
        "path": "/api/client/servers/{server}/location",
        "operation_id": "Update Server Location."
    },
    "update_server_tags": {
        "method": "POST",
        "path": "/api/client/servers/{server}/settings/tags",
        "operation_id": "Update Server Tags."
    },
    "update_subuser": {
        "method": "POST",
        "path": "/api/client/servers/{server}/users/{user}",
        "operation_id": "Update Subuser."
    },
    "update_task": {
        "method": "POST",
        "path": "/api/client/servers/{server}/schedules/{schedule}/tasks/{task}",
        "operation_id": "Update Task."
    },
    "update_user_backup": {
        "method": "POST",
        "path": "/api/client/servers/{server}/userbackups/{user_backup}/update",
        "operation_id": "Update User Backup."
    },
    "update_user_email": {
        "method": "PUT",
        "path": "/api/client/account/email",
        "operation_id": "Update User Email."
    },
    "update_user_language": {
        "method": "PUT",
        "path": "/api/client/account/language",
        "operation_id": "Update User Language."
    },
    "update_user_password": {
        "method": "PUT",
        "path": "/api/client/account/password",
        "operation_id": "Update User Password."
    },
    "update_user_profile": {
        "method": "PUT",
        "path": "/api/client/account/profile",
        "operation_id": "Update User Profile."
    },
    "update_user_theme": {
        "method": "PUT",
        "path": "/api/client/account/theme",
        "operation_id": "Update User Theme."
    },
    "update_variable": {
        "method": "PUT",
        "path": "/api/client/servers/{server}/startup/variable",
        "operation_id": "Update Variable."
    },
    "view_config_options": {
        "method": "GET",
        "path": "/api/client/servers/{server}/configs/{filename}",
        "operation_id": "View Config Options."
    },
    "write_file_contents": {
        "method": "POST",
        "path": "/api/client/servers/{server}/files/write",
        "operation_id": "Write File Contents."
    }
}
