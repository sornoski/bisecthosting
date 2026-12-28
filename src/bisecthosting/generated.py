"""Generated HTTP methods. Author: Sornoski. Version: 0.2.0. Contact: sornoski@gmail.com."""

from __future__ import annotations


class OperationsMixin:
    """All documented HTTP operations; use call() for programmatic dispatch."""

    def accept_organization_invite(self, *, organization, params=None, json=None):
        'Accept Organization Invite. POST /api/client/organizations/{organization}/invite/accept'
        return self.call('accept_organization_invite', path_params={'organization': organization}, params=params, json=json)

    def activate_custom_theme(self, *, theme, params=None, json=None):
        'Activate Custom Theme. POST /api/client/account/themes/{theme}/activate'
        return self.call('activate_custom_theme', path_params={'theme': theme}, params=params, json=json)

    def activate_organization(self, *, organization, params=None, json=None):
        'Activate Organization. PATCH /api/client/organizations/{organization}/activate'
        return self.call('activate_organization', path_params={'organization': organization}, params=params, json=json)

    def activate_user_boost(self, *, server, params=None, json=None):
        'Activate User Boost. POST /api/client/servers/{server}/user-boost'
        return self.call('activate_user_boost', path_params={'server': server}, params=params, json=json)

    def add_organization_member(self, *, organization, params=None, json=None):
        'Add Organization Member. POST /api/client/organizations/{organization}/members'
        return self.call('add_organization_member', path_params={'organization': organization}, params=params, json=json)

    def assign_servers(self, *, fleet, params=None, json=None):
        'Assign Servers. POST /api/client/fleets/{fleet}/servers/assign'
        return self.call('assign_servers', path_params={'fleet': fleet}, params=params, json=json)

    def bulk_add_subuser(self, *, params=None, json=None):
        'Bulk Add Subuser. POST /api/client/bulk/subusers'
        return self.call('bulk_add_subuser', path_params={}, params=params, json=json)

    def bulk_power_action(self, *, params=None, json=None):
        'Bulk Power Action. POST /api/client/bulk/power'
        return self.call('bulk_power_action', path_params={}, params=params, json=json)

    def bulk_power_action_post(self, *, fleet, params=None, json=None):
        'Bulk Power Action. POST /api/client/fleets/{fleet}/servers/power'
        return self.call('bulk_power_action_post', path_params={'fleet': fleet}, params=params, json=json)

    def bulk_reinstall_action(self, *, params=None, json=None):
        'Bulk Reinstall Action. POST /api/client/bulk/reinstall'
        return self.call('bulk_reinstall_action', path_params={}, params=params, json=json)

    def bulk_remove_subuser(self, *, params=None, json=None):
        'Bulk Remove Subuser. POST /api/client/bulk/subusers/remove'
        return self.call('bulk_remove_subuser', path_params={}, params=params, json=json)

    def bulk_tags_action(self, *, params=None, json=None):
        'Bulk Tags Action. POST /api/client/bulk/tags'
        return self.call('bulk_tags_action', path_params={}, params=params, json=json)

    def cancel_live_activity_task(self, *, server, taskId, params=None, json=None):
        'Cancel Live Activity Task. POST /api/client/servers/{server}/live-activity/{taskId}'
        return self.call('cancel_live_activity_task', path_params={'server': server, 'taskId': taskId}, params=params, json=json)

    def cancel_user_boost(self, *, server, params=None, json=None):
        'Cancel User Boost. POST /api/client/servers/{server}/user-boost/cancel'
        return self.call('cancel_user_boost', path_params={'server': server}, params=params, json=json)

    def change_docker_image(self, *, server, params=None, json=None):
        'Change Docker Image. PUT /api/client/servers/{server}/settings/docker-image'
        return self.call('change_docker_image', path_params={'server': server}, params=params, json=json)

    def change_file_permissions(self, *, server, params=None, json=None):
        'Change File Permissions. POST /api/client/servers/{server}/files/chmod'
        return self.call('change_file_permissions', path_params={'server': server}, params=params, json=json)

    def change_server_egg(self, *, server, params=None, json=None):
        'Change Server Egg. PUT /api/client/servers/{server}/settings/update-egg'
        return self.call('change_server_egg', path_params={'server': server}, params=params, json=json)

    def check_directory_size(self, *, server, params=None, json=None):
        'Check Directory Size. POST /api/client/servers/{server}/files/size'
        return self.call('check_directory_size', path_params={'server': server}, params=params, json=json)

    def complete_discord_oauth_callback(self, *, params=None, json=None):
        'Complete Discord OAuth Callback. GET /api/client/account/discord/callback'
        return self.call('complete_discord_oauth_callback', path_params={}, params=params, json=json)

    def compress_files(self, *, server, params=None, json=None):
        'Compress Files. POST /api/client/servers/{server}/files/compress'
        return self.call('compress_files', path_params={'server': server}, params=params, json=json)

    def configure_match_crash_detection(self, *, server, params=None, json=None):
        'Configure Match & Crash Detection. PUT /api/client/servers/{server}/settings/detection'
        return self.call('configure_match_crash_detection', path_params={'server': server}, params=params, json=json)

    def configure_starcatcher(self, *, server, params=None, json=None):
        'Configure Starcatcher. POST /api/client/servers/{server}/settings/starcatcher'
        return self.call('configure_starcatcher', path_params={'server': server}, params=params, json=json)

    def copy_file(self, *, server, params=None, json=None):
        'Copy File. POST /api/client/servers/{server}/files/copy'
        return self.call('copy_file', path_params={'server': server}, params=params, json=json)

    def create_allocation(self, *, server, params=None, json=None):
        'Create Allocation. POST /api/client/servers/{server}/network/allocations'
        return self.call('create_allocation', path_params={'server': server}, params=params, json=json)

    def create_api_key(self, *, params=None, json=None):
        'Create API Key. POST /api/client/account/api-keys'
        return self.call('create_api_key', path_params={}, params=params, json=json)

    def create_custom_theme(self, *, params=None, json=None):
        'Create Custom Theme. POST /api/client/account/themes'
        return self.call('create_custom_theme', path_params={}, params=params, json=json)

    def create_database(self, *, server, params=None, json=None):
        'Create Database. POST /api/client/servers/{server}/databases'
        return self.call('create_database', path_params={'server': server}, params=params, json=json)

    def create_directory(self, *, server, params=None, json=None):
        'Create Directory. POST /api/client/servers/{server}/files/create-folder'
        return self.call('create_directory', path_params={'server': server}, params=params, json=json)

    def create_fleet(self, *, params=None, json=None):
        'Create Fleet. POST /api/client/fleets'
        return self.call('create_fleet', path_params={}, params=params, json=json)

    def create_note(self, *, server, params=None, json=None):
        'Create Note. PUT /api/client/servers/{server}/note'
        return self.call('create_note', path_params={'server': server}, params=params, json=json)

    def create_organization(self, *, params=None, json=None):
        'Create Organization. POST /api/client/organizations'
        return self.call('create_organization', path_params={}, params=params, json=json)

    def create_reverse_proxy(self, *, server, params=None, json=None):
        'Create Reverse Proxy. POST /api/client/servers/{server}/network/reverse-proxy'
        return self.call('create_reverse_proxy', path_params={'server': server}, params=params, json=json)

    def create_schedule(self, *, server, params=None, json=None):
        'Create Schedule. POST /api/client/servers/{server}/schedules'
        return self.call('create_schedule', path_params={'server': server}, params=params, json=json)

    def create_subdomain(self, *, server, params=None, json=None):
        'Create Subdomain. POST /api/client/servers/{server}/network/subdomain'
        return self.call('create_subdomain', path_params={'server': server}, params=params, json=json)

    def create_subuser(self, *, server, params=None, json=None):
        'Create Subuser. POST /api/client/servers/{server}/users'
        return self.call('create_subuser', path_params={'server': server}, params=params, json=json)

    def create_task(self, *, server, schedule, params=None, json=None):
        'Create Task. POST /api/client/servers/{server}/schedules/{schedule}/tasks'
        return self.call('create_task', path_params={'server': server, 'schedule': schedule}, params=params, json=json)

    def create_user_backup(self, *, server, params=None, json=None):
        'Create User Backup. POST /api/client/servers/{server}/userbackups'
        return self.call('create_user_backup', path_params={'server': server}, params=params, json=json)

    def decline_organization_invite(self, *, organization, params=None, json=None):
        'Decline Organization Invite. POST /api/client/organizations/{organization}/invite/decline'
        return self.call('decline_organization_invite', path_params={'organization': organization}, params=params, json=json)

    def decompress_file(self, *, server, params=None, json=None):
        'Decompress File. POST /api/client/servers/{server}/files/decompress'
        return self.call('decompress_file', path_params={'server': server}, params=params, json=json)

    def delete_all_offline_players(self, *, server, params=None, json=None):
        'Delete All Offline Players. DELETE /api/client/servers/{server}/player/all'
        return self.call('delete_all_offline_players', path_params={'server': server}, params=params, json=json)

    def delete_allocation(self, *, server, allocation, params=None, json=None):
        'Delete Allocation. DELETE /api/client/servers/{server}/network/allocations/{allocation}'
        return self.call('delete_allocation', path_params={'server': server, 'allocation': allocation}, params=params, json=json)

    def delete_api_key(self, *, identifier, params=None, json=None):
        'Delete API Key. DELETE /api/client/account/api-keys/{identifier}'
        return self.call('delete_api_key', path_params={'identifier': identifier}, params=params, json=json)

    def delete_custom_theme(self, *, theme, params=None, json=None):
        'Delete Custom Theme. DELETE /api/client/account/themes/{theme}'
        return self.call('delete_custom_theme', path_params={'theme': theme}, params=params, json=json)

    def delete_database(self, *, server, database, params=None, json=None):
        'Delete Database. DELETE /api/client/servers/{server}/databases/{database}'
        return self.call('delete_database', path_params={'server': server, 'database': database}, params=params, json=json)

    def delete_datapack(self, *, server, datapackId, params=None, json=None):
        'Delete Datapack. DELETE /api/client/servers/{server}/minecraft/datapacks/{datapackId}'
        return self.call('delete_datapack', path_params={'server': server, 'datapackId': datapackId}, params=params, json=json)

    def delete_files(self, *, server, params=None, json=None):
        'Delete Files. POST /api/client/servers/{server}/files/delete'
        return self.call('delete_files', path_params={'server': server}, params=params, json=json)

    def delete_fleet(self, *, fleet, params=None, json=None):
        'Delete Fleet. DELETE /api/client/fleets/{fleet}'
        return self.call('delete_fleet', path_params={'fleet': fleet}, params=params, json=json)

    def delete_instance(self, *, server, instance, params=None, json=None):
        'Delete Instance. DELETE /api/client/servers/{server}/instances/{instance}/remove'
        return self.call('delete_instance', path_params={'server': server, 'instance': instance}, params=params, json=json)

    def delete_note(self, *, server, noteid, params=None, json=None):
        'Delete Note. DELETE /api/client/servers/{server}/note/{noteid}'
        return self.call('delete_note', path_params={'server': server, 'noteid': noteid}, params=params, json=json)

    def delete_organization(self, *, organization, params=None, json=None):
        'Delete Organization. DELETE /api/client/organizations/{organization}'
        return self.call('delete_organization', path_params={'organization': organization}, params=params, json=json)

    def delete_player(self, *, server, player, params=None, json=None):
        'Delete Player. DELETE /api/client/servers/{server}/player/{player}'
        return self.call('delete_player', path_params={'server': server, 'player': player}, params=params, json=json)

    def delete_plugin(self, *, server, pluginId, params=None, json=None):
        'Delete Plugin. DELETE /api/client/servers/{server}/minecraft/plugins/{pluginId}'
        return self.call('delete_plugin', path_params={'server': server, 'pluginId': pluginId}, params=params, json=json)

    def delete_reverse_proxy(self, *, server, reverseProxy, params=None, json=None):
        'Delete Reverse Proxy. DELETE /api/client/servers/{server}/network/reverse-proxy/{reverseProxy}'
        return self.call('delete_reverse_proxy', path_params={'server': server, 'reverseProxy': reverseProxy}, params=params, json=json)

    def delete_schedule(self, *, server, schedule, params=None, json=None):
        'Delete Schedule. DELETE /api/client/servers/{server}/schedules/{schedule}'
        return self.call('delete_schedule', path_params={'server': server, 'schedule': schedule}, params=params, json=json)

    def delete_subdomain(self, *, server, params=None, json=None):
        'Delete Subdomain. DELETE /api/client/servers/{server}/network/subdomain'
        return self.call('delete_subdomain', path_params={'server': server}, params=params, json=json)

    def delete_subuser(self, *, server, user, params=None, json=None):
        'Delete Subuser. DELETE /api/client/servers/{server}/users/{user}'
        return self.call('delete_subuser', path_params={'server': server, 'user': user}, params=params, json=json)

    def delete_task(self, *, server, schedule, task, params=None, json=None):
        'Delete Task. DELETE /api/client/servers/{server}/schedules/{schedule}/tasks/{task}'
        return self.call('delete_task', path_params={'server': server, 'schedule': schedule, 'task': task}, params=params, json=json)

    def delete_user_backup(self, *, server, user_backup, params=None, json=None):
        'Delete User Backup. DELETE /api/client/servers/{server}/userbackups/{user_backup}/remove'
        return self.call('delete_user_backup', path_params={'server': server, 'user_backup': user_backup}, params=params, json=json)

    def disable_2fa(self, *, params=None, json=None):
        'Disable 2FA. POST /api/client/account/two-factor/disable'
        return self.call('disable_2fa', path_params={}, params=params, json=json)

    def disable_client_side_mods(self, *, server, params=None, json=None):
        'Disable Client-Side Mods. POST /api/client/servers/{server}/client-mods/disable'
        return self.call('disable_client_side_mods', path_params={'server': server}, params=params, json=json)

    def disable_the_environment_stats_add_on(self, *, server, params=None, json=None):
        'Disable the environment stats add-on. POST /api/client/servers/{server}/statsmod/game-metrics/uninstall'
        return self.call('disable_the_environment_stats_add_on', path_params={'server': server}, params=params, json=json)

    def disconnect_discord_account(self, *, params=None, json=None):
        'Disconnect Discord Account. POST /api/client/account/discord/disconnect'
        return self.call('disconnect_discord_account', path_params={}, params=params, json=json)

    def dismiss_jar_prompt(self, *, server, params=None, json=None):
        'Dismiss Jar Prompt. POST /api/client/servers/{server}/startup/dismiss-jar-prompt'
        return self.call('dismiss_jar_prompt', path_params={'server': server}, params=params, json=json)

    def dispatch_command(self, *, fleet, params=None, json=None):
        'Dispatch Command. POST /api/client/fleets/{fleet}/servers/command'
        return self.call('dispatch_command', path_params={'fleet': fleet}, params=params, json=json)

    def download_backup(self, *, server, backup_id, params=None, json=None):
        'Download Backup. POST /api/client/servers/{server}/dailybackups/{backup_id}/download'
        return self.call('download_backup', path_params={'server': server, 'backup_id': backup_id}, params=params, json=json)

    def download_file(self, *, server, params=None, json=None):
        'Download File. GET /api/client/servers/{server}/files/download'
        return self.call('download_file', path_params={'server': server}, params=params, json=json)

    def download_folder(self, *, server, params=None, json=None):
        'Download Folder. GET /api/client/servers/{server}/files/download-folder'
        return self.call('download_folder', path_params={'server': server}, params=params, json=json)

    def download_instance(self, *, server, instance, params=None, json=None):
        'Download Instance. POST /api/client/servers/{server}/instances/{instance}/download'
        return self.call('download_instance', path_params={'server': server, 'instance': instance}, params=params, json=json)

    def download_remote_file_wget(self, *, server, params=None, json=None):
        'Download Remote File (wget). POST /api/client/servers/{server}/files/wget'
        return self.call('download_remote_file_wget', path_params={'server': server}, params=params, json=json)

    def download_trash_files(self, *, server, params=None, json=None):
        'Download Trash Files. POST /api/client/servers/{server}/files/download-trash'
        return self.call('download_trash_files', path_params={'server': server}, params=params, json=json)

    def download_user_backup(self, *, server, user_backup, params=None, json=None):
        'Download User Backup. POST /api/client/servers/{server}/userbackups/{user_backup}/download'
        return self.call('download_user_backup', path_params={'server': server, 'user_backup': user_backup}, params=params, json=json)

    def enable_2fa(self, *, params=None, json=None):
        'Enable 2FA. POST /api/client/account/two-factor'
        return self.call('enable_2fa', path_params={}, params=params, json=json)

    def enable_the_environment_stats_add_on(self, *, server, params=None, json=None):
        'Enable the environment stats add-on. POST /api/client/servers/{server}/statsmod/game-metrics/install'
        return self.call('enable_the_environment_stats_add_on', path_params={'server': server}, params=params, json=json)

    def execute_schedule(self, *, server, schedule, params=None, json=None):
        'Execute Schedule. POST /api/client/servers/{server}/schedules/{schedule}/execute'
        return self.call('execute_schedule', path_params={'server': server, 'schedule': schedule}, params=params, json=json)

    def fix_region_files(self, *, server, params=None, json=None):
        'Fix Region Files. PUT /api/client/servers/{server}/files/region-fixer'
        return self.call('fix_region_files', path_params={'server': server}, params=params, json=json)

    def fleet_details(self, *, fleet, params=None, json=None):
        'Fleet Details. GET /api/client/fleets/{fleet}'
        return self.call('fleet_details', path_params={'fleet': fleet}, params=params, json=json)

    def fleet_server_install_states(self, *, fleet, params=None, json=None):
        'Fleet Server Install States. GET /api/client/fleets/{fleet}/servers/install-states'
        return self.call('fleet_server_install_states', path_params={'fleet': fleet}, params=params, json=json)

    def fleet_server_power_states(self, *, fleet, params=None, json=None):
        'Fleet Server Power States. GET /api/client/fleets/{fleet}/servers/power-states'
        return self.call('fleet_server_power_states', path_params={'fleet': fleet}, params=params, json=json)

    def fleet_telemetry(self, *, fleet, params=None, json=None):
        'Fleet Telemetry. GET /api/client/fleets/{fleet}/telemetry'
        return self.call('fleet_telemetry', path_params={'fleet': fleet}, params=params, json=json)

    def generate_support_link(self, *, server, params=None, json=None):
        'Generate Support Link. POST /api/client/servers/{server}/support/generate-link'
        return self.call('generate_support_link', path_params={'server': server}, params=params, json=json)

    def get_2fa_configuration(self, *, params=None, json=None):
        'Get 2FA Configuration. GET /api/client/account/two-factor'
        return self.call('get_2fa_configuration', path_params={}, params=params, json=json)

    def get_account_information(self, *, params=None, json=None):
        'Get Account Information. GET /api/client/account'
        return self.call('get_account_information', path_params={}, params=params, json=json)

    def get_activity_log_actors(self, *, params=None, json=None):
        'Get Activity Log Actors. GET /api/client/account/activity/actors'
        return self.call('get_activity_log_actors', path_params={}, params=params, json=json)

    def get_activity_log_event_keys(self, *, params=None, json=None):
        'Get Activity Log Event Keys. GET /api/client/account/activity/events'
        return self.call('get_activity_log_event_keys', path_params={}, params=params, json=json)

    def get_all_online_players(self, *, server, params=None, json=None):
        'Get All Online Players. GET /api/client/servers/{server}/player/online'
        return self.call('get_all_online_players', path_params={'server': server}, params=params, json=json)

    def get_connected_discord_user_data(self, *, params=None, json=None):
        'Get Connected Discord User Data. GET /api/client/account/discord/userdata'
        return self.call('get_connected_discord_user_data', path_params={}, params=params, json=json)

    def get_console_commands(self, *, server, params=None, json=None):
        'Get Console Commands. GET /api/client/servers/{server}/console/console-commands'
        return self.call('get_console_commands', path_params={'server': server}, params=params, json=json)

    def get_discord_oauth_connect_url(self, *, params=None, json=None):
        'Get Discord OAuth Connect URL. GET /api/client/account/discord/connect'
        return self.call('get_discord_oauth_connect_url', path_params={}, params=params, json=json)

    def get_feature_toggles(self, *, params=None, json=None):
        'Get Feature Toggles. GET /api/client/account/features'
        return self.call('get_feature_toggles', path_params={}, params=params, json=json)

    def get_feedback_attachment_upload_url(self, *, params=None, json=None):
        'Get Feedback Attachment Upload URL. POST /api/client/account/feedback/attachments/upload-url'
        return self.call('get_feedback_attachment_upload_url', path_params={}, params=params, json=json)

    def get_file_contents(self, *, server, params=None, json=None):
        'Get File Contents. POST /api/client/servers/{server}/files/contents'
        return self.call('get_file_contents', path_params={'server': server}, params=params, json=json)

    def get_file_information(self, *, server, params=None, json=None):
        'Get File Information. POST /api/client/servers/{server}/files/info'
        return self.call('get_file_information', path_params={'server': server}, params=params, json=json)

    def get_instance_configuration(self, *, server, params=None, json=None):
        'Get Instance Configuration. GET /api/client/servers/{server}/instances/config'
        return self.call('get_instance_configuration', path_params={'server': server}, params=params, json=json)

    def get_instance_usage(self, *, server, params=None, json=None):
        'Get Instance Usage. GET /api/client/servers/{server}/instances/usage'
        return self.call('get_instance_usage', path_params={'server': server}, params=params, json=json)

    def get_live_activity_task_logs(self, *, server, taskId, params=None, json=None):
        'Get Live Activity Task Logs. GET /api/client/servers/{server}/live-activity/{taskId}'
        return self.call('get_live_activity_task_logs', path_params={'server': server, 'taskId': taskId}, params=params, json=json)

    def get_organization_image_upload_url(self, *, params=None, json=None):
        'Get Organization Image Upload URL. POST /api/client/organizations/images/upload-url'
        return self.call('get_organization_image_upload_url', path_params={}, params=params, json=json)

    def get_schedule(self, *, server, schedule, params=None, json=None):
        'Get Schedule. GET /api/client/servers/{server}/schedules/{schedule}'
        return self.call('get_schedule', path_params={'server': server, 'schedule': schedule}, params=params, json=json)

    def get_server_activity_logs(self, *, server, params=None, json=None):
        'Get Server Activity Logs. GET /api/client/servers/{server}/activity'
        return self.call('get_server_activity_logs', path_params={'server': server}, params=params, json=json)

    def get_server_details(self, *, server, params=None, json=None):
        'Get Server Details. GET /api/client/servers/{server}'
        return self.call('get_server_details', path_params={'server': server}, params=params, json=json)

    def get_server_resources(self, *, server, params=None, json=None):
        'Get Server Resources. GET /api/client/servers/{server}/resources'
        return self.call('get_server_resources', path_params={'server': server}, params=params, json=json)

    def get_subuser(self, *, server, user, params=None, json=None):
        'Get Subuser. GET /api/client/servers/{server}/users/{user}'
        return self.call('get_subuser', path_params={'server': server, 'user': user}, params=params, json=json)

    def get_upload_url(self, *, server, params=None, json=None):
        'Get Upload URL. GET /api/client/servers/{server}/files/upload'
        return self.call('get_upload_url', path_params={'server': server}, params=params, json=json)

    def get_user_activity_logs(self, *, params=None, json=None):
        'Get User Activity Logs. GET /api/client/account/activity'
        return self.call('get_user_activity_logs', path_params={}, params=params, json=json)

    def get_user_backup_configuration(self, *, server, params=None, json=None):
        'Get User Backup Configuration. GET /api/client/servers/{server}/userbackups/config'
        return self.call('get_user_backup_configuration', path_params={'server': server}, params=params, json=json)

    def get_user_language(self, *, params=None, json=None):
        'Get User Language. GET /api/client/account/language'
        return self.call('get_user_language', path_params={}, params=params, json=json)

    def get_user_theme(self, *, params=None, json=None):
        'Get User Theme. GET /api/client/account/theme'
        return self.call('get_user_theme', path_params={}, params=params, json=json)

    def get_websocket_credentials(self, *, server, params=None, json=None):
        'Get Websocket Credentials. GET /api/client/servers/{server}/websocket'
        return self.call('get_websocket_credentials', path_params={'server': server}, params=params, json=json)

    def import_mariadb_file(self, *, server, database, params=None, json=None):
        'Import MariaDB File. POST /api/client/servers/{server}/files/mariadb-import/{database}'
        return self.call('import_mariadb_file', path_params={'server': server, 'database': database}, params=params, json=json)

    def import_mysql_file(self, *, server, database, params=None, json=None):
        'Import MySQL File. POST /api/client/servers/{server}/files/mysql-import/{database}'
        return self.call('import_mysql_file', path_params={'server': server, 'database': database}, params=params, json=json)

    def install_datapack(self, *, server, datapack, params=None, json=None):
        'Install Datapack. POST /api/client/servers/{server}/minecraft/datapacks/{datapack}/install'
        return self.call('install_datapack', path_params={'server': server, 'datapack': datapack}, params=params, json=json)

    def install_legacy_mod(self, *, server, mod, params=None, json=None):
        'Install Legacy Mod. POST /api/client/servers/{server}/mods/{mod}/install'
        return self.call('install_legacy_mod', path_params={'server': server, 'mod': mod}, params=params, json=json)

    def install_minecraft_jar(self, *, server, jar, params=None, json=None):
        'Install Minecraft JAR. POST /api/client/servers/{server}/minecraft/jars/{jar}/install'
        return self.call('install_minecraft_jar', path_params={'server': server, 'jar': jar}, params=params, json=json)

    def install_mod_version(self, *, server, params=None, json=None):
        'Install Mod Version. POST /api/client/servers/{server}/mods/version/install'
        return self.call('install_mod_version', path_params={'server': server}, params=params, json=json)

    def install_plugin(self, *, server, pluginFileId, params=None, json=None):
        'Install Plugin. POST /api/client/servers/{server}/minecraft/plugins/{pluginFileId}/install'
        return self.call('install_plugin', path_params={'server': server, 'pluginFileId': pluginFileId}, params=params, json=json)

    def install_statsmod(self, *, server, id, params=None, json=None):
        'Install StatsMod. POST /api/client/servers/{server}/statsmod/{id}/install'
        return self.call('install_statsmod', path_params={'server': server, 'id': id}, params=params, json=json)

    def install_steam_mod(self, *, server, params=None, json=None):
        'Install Steam Mod. POST /api/client/servers/{server}/steam/install'
        return self.call('install_steam_mod', path_params={'server': server}, params=params, json=json)

    def list_allocations(self, *, server, params=None, json=None):
        'List Allocations. GET /api/client/servers/{server}/network/allocations'
        return self.call('list_allocations', path_params={'server': server}, params=params, json=json)

    def list_announcements(self, *, server, params=None, json=None):
        'List Announcements. GET /api/client/servers/{server}/announcements'
        return self.call('list_announcements', path_params={'server': server}, params=params, json=json)

    def list_api_keys(self, *, params=None, json=None):
        'List API Keys. GET /api/client/account/api-keys'
        return self.call('list_api_keys', path_params={}, params=params, json=json)

    def list_available_statsmods(self, *, server, params=None, json=None):
        'List Available StatsMods. GET /api/client/servers/{server}/statsmod/list'
        return self.call('list_available_statsmods', path_params={'server': server}, params=params, json=json)

    def list_backup_contents(self, *, server, backup_id, params=None, json=None):
        'List Backup Contents. GET /api/client/servers/{server}/dailybackups/{backup_id}/list'
        return self.call('list_backup_contents', path_params={'server': server, 'backup_id': backup_id}, params=params, json=json)

    def list_bulk_subusers(self, *, params=None, json=None):
        'List Bulk Subusers. GET /api/client/bulk/subusers'
        return self.call('list_bulk_subusers', path_params={}, params=params, json=json)

    def list_client_side_mods(self, *, server, params=None, json=None):
        'List Client-Side Mods. GET /api/client/servers/{server}/client-mods'
        return self.call('list_client_side_mods', path_params={'server': server}, params=params, json=json)

    def list_custom_themes(self, *, params=None, json=None):
        'List Custom Themes. GET /api/client/account/themes'
        return self.call('list_custom_themes', path_params={}, params=params, json=json)

    def list_daily_backups(self, *, server, params=None, json=None):
        'List Daily Backups. GET /api/client/servers/{server}/dailybackups'
        return self.call('list_daily_backups', path_params={'server': server}, params=params, json=json)

    def list_databases(self, *, server, params=None, json=None):
        'List Databases. GET /api/client/servers/{server}/databases'
        return self.call('list_databases', path_params={'server': server}, params=params, json=json)

    def list_datapack_worlds(self, *, server, params=None, json=None):
        'List Datapack Worlds. GET /api/client/servers/{server}/minecraft/datapacks/worlds'
        return self.call('list_datapack_worlds', path_params={'server': server}, params=params, json=json)

    def list_datapacks(self, *, server, params=None, json=None):
        'List Datapacks. GET /api/client/servers/{server}/minecraft/datapacks'
        return self.call('list_datapacks', path_params={'server': server}, params=params, json=json)

    def list_detached_servers(self, *, fleet, params=None, json=None):
        'List Detached Servers. GET /api/client/fleets/{fleet}/variables/detached-servers'
        return self.call('list_detached_servers', path_params={'fleet': fleet}, params=params, json=json)

    def list_egg_startup_variables(self, *, egg, params=None, json=None):
        'List Egg Startup Variables. GET /api/client/fleets/eggs/{egg}/variables'
        return self.call('list_egg_startup_variables', path_params={'egg': egg}, params=params, json=json)

    def list_eligible_servers(self, *, fleet, params=None, json=None):
        'List Eligible Servers. GET /api/client/fleets/{fleet}/eligible-servers'
        return self.call('list_eligible_servers', path_params={'fleet': fleet}, params=params, json=json)

    def list_files(self, *, server, params=None, json=None):
        'List Files. GET /api/client/servers/{server}/files/list'
        return self.call('list_files', path_params={'server': server}, params=params, json=json)

    def list_fleet_eggs(self, *, params=None, json=None):
        'List Fleet Eggs. GET /api/client/fleets/eggs'
        return self.call('list_fleet_eggs', path_params={}, params=params, json=json)

    def list_fleet_servers(self, *, fleet, params=None, json=None):
        'List Fleet Servers. GET /api/client/fleets/{fleet}/servers'
        return self.call('list_fleet_servers', path_params={'fleet': fleet}, params=params, json=json)

    def list_fleet_variables(self, *, fleet, params=None, json=None):
        'List Fleet Variables. GET /api/client/fleets/{fleet}/variables'
        return self.call('list_fleet_variables', path_params={'fleet': fleet}, params=params, json=json)

    def list_fleets(self, *, params=None, json=None):
        'List Fleets. GET /api/client/fleets'
        return self.call('list_fleets', path_params={}, params=params, json=json)

    def list_import_providers(self, *, server, params=None, json=None):
        'List Import Providers. GET /api/client/servers/{server}/server-import/providers'
        return self.call('list_import_providers', path_params={'server': server}, params=params, json=json)

    def list_installed_datapacks(self, *, server, params=None, json=None):
        'List Installed Datapacks. GET /api/client/servers/{server}/minecraft/datapacks/installed'
        return self.call('list_installed_datapacks', path_params={'server': server}, params=params, json=json)

    def list_installed_plugins(self, *, server, params=None, json=None):
        'List Installed Plugins. GET /api/client/servers/{server}/minecraft/plugins/installed'
        return self.call('list_installed_plugins', path_params={'server': server}, params=params, json=json)

    def list_installed_statsmods(self, *, server, params=None, json=None):
        'List Installed StatsMods. GET /api/client/servers/{server}/statsmod'
        return self.call('list_installed_statsmods', path_params={'server': server}, params=params, json=json)

    def list_instance_files(self, *, server, instance, params=None, json=None):
        'List Instance Files. POST /api/client/servers/{server}/instances/{instance}/list'
        return self.call('list_instance_files', path_params={'server': server, 'instance': instance}, params=params, json=json)

    def list_instances(self, *, server, params=None, json=None):
        'List Instances. GET /api/client/servers/{server}/instances'
        return self.call('list_instances', path_params={'server': server}, params=params, json=json)

    def list_jars(self, *, params=None, json=None):
        'List JARs. GET /api/client/jars'
        return self.call('list_jars', path_params={}, params=params, json=json)

    def list_locations(self, *, params=None, json=None):
        'List Locations. GET /api/client/locations'
        return self.call('list_locations', path_params={}, params=params, json=json)

    def list_minecraft_modloaders(self, *, server, params=None, json=None):
        'List Minecraft Modloaders. GET /api/client/servers/{server}/minecraft/modloaders'
        return self.call('list_minecraft_modloaders', path_params={'server': server}, params=params, json=json)

    def list_mod_categories(self, *, server, params=None, json=None):
        'List Mod Categories. POST /api/client/servers/{server}/mods/category'
        return self.call('list_mod_categories', path_params={'server': server}, params=params, json=json)

    def list_mod_updates(self, *, server, params=None, json=None):
        'List Mod Updates. GET /api/client/servers/{server}/mods/version/get'
        return self.call('list_mod_updates', path_params={'server': server}, params=params, json=json)

    def list_mods(self, *, server, params=None, json=None):
        'List Mods. GET /api/client/servers/{server}/mods'
        return self.call('list_mods', path_params={'server': server}, params=params, json=json)

    def list_move_destinations(self, *, fleet, params=None, json=None):
        'List Move Destinations. GET /api/client/fleets/{fleet}/destinations'
        return self.call('list_move_destinations', path_params={'fleet': fleet}, params=params, json=json)

    def list_nests(self, *, params=None, json=None):
        'List Nests. GET /api/client/nests'
        return self.call('list_nests', path_params={}, params=params, json=json)

    def list_notes(self, *, server, params=None, json=None):
        'List Notes. GET /api/client/servers/{server}/notes'
        return self.call('list_notes', path_params={'server': server}, params=params, json=json)

    def list_notifications(self, *, params=None, json=None):
        'List Notifications. GET /api/client/notifications'
        return self.call('list_notifications', path_params={}, params=params, json=json)

    def list_organization_invites(self, *, params=None, json=None):
        'List Organization Invites. GET /api/client/organizations/invites'
        return self.call('list_organization_invites', path_params={}, params=params, json=json)

    def list_organizations(self, *, params=None, json=None):
        'List Organizations. GET /api/client/organizations'
        return self.call('list_organizations', path_params={}, params=params, json=json)

    def list_players(self, *, server, params=None, json=None):
        'List Players. GET /api/client/servers/{server}/player'
        return self.call('list_players', path_params={'server': server}, params=params, json=json)

    def list_plugin_data(self, *, server, params=None, json=None):
        'List Plugin Data. GET /api/client/servers/{server}/minecraft/wrapper'
        return self.call('list_plugin_data', path_params={'server': server}, params=params, json=json)

    def list_plugins(self, *, server, params=None, json=None):
        'List Plugins. GET /api/client/servers/{server}/minecraft/plugins'
        return self.call('list_plugins', path_params={'server': server}, params=params, json=json)

    def list_regions(self, *, params=None, json=None):
        'List Regions. GET /api/client/locations/regions'
        return self.call('list_regions', path_params={}, params=params, json=json)

    def list_reverse_proxies(self, *, server, params=None, json=None):
        'List Reverse Proxies. GET /api/client/servers/{server}/network/reverse-proxy'
        return self.call('list_reverse_proxies', path_params={'server': server}, params=params, json=json)

    def list_schedules(self, *, server, params=None, json=None):
        'List Schedules. GET /api/client/servers/{server}/schedules'
        return self.call('list_schedules', path_params={'server': server}, params=params, json=json)

    def list_server_tags(self, *, params=None, json=None):
        'List Server Tags. GET /api/client/tags'
        return self.call('list_server_tags', path_params={}, params=params, json=json)

    def list_servers(self, *, params=None, json=None):
        'List Servers. GET /api/client'
        return self.call('list_servers', path_params={}, params=params, json=json)

    def list_stats_mods(self, *, params=None, json=None):
        'List Stats Mods. GET /api/client/statsmods'
        return self.call('list_stats_mods', path_params={}, params=params, json=json)

    def list_subusers(self, *, server, params=None, json=None):
        'List Subusers. GET /api/client/servers/{server}/users'
        return self.call('list_subusers', path_params={'server': server}, params=params, json=json)

    def list_system_permissions(self, *, params=None, json=None):
        'List System Permissions. GET /api/client/permissions'
        return self.call('list_system_permissions', path_params={}, params=params, json=json)

    def list_trash_dates(self, *, server, params=None, json=None):
        'List Trash Dates. GET /api/client/servers/{server}/files/trash'
        return self.call('list_trash_dates', path_params={'server': server}, params=params, json=json)

    def list_trash_files(self, *, server, params=None, json=None):
        'List Trash Files. GET /api/client/servers/{server}/files/list-trash'
        return self.call('list_trash_files', path_params={'server': server}, params=params, json=json)

    def list_user_backup_files(self, *, server, user_backup, params=None, json=None):
        'List User Backup Files. GET /api/client/servers/{server}/userbackups/{user_backup}/list'
        return self.call('list_user_backup_files', path_params={'server': server, 'user_backup': user_backup}, params=params, json=json)

    def list_user_backups(self, *, server, params=None, json=None):
        'List User Backups. GET /api/client/servers/{server}/userbackups'
        return self.call('list_user_backups', path_params={'server': server}, params=params, json=json)

    def list_variables(self, *, server, params=None, json=None):
        'List Variables. GET /api/client/servers/{server}/startup'
        return self.call('list_variables', path_params={'server': server}, params=params, json=json)

    def lock_unlock_fleet_variable(self, *, fleet, params=None, json=None):
        'Lock/Unlock Fleet Variable. POST /api/client/fleets/{fleet}/variables/lock'
        return self.call('lock_unlock_fleet_variable', path_params={'fleet': fleet}, params=params, json=json)

    def mark_notification_as_read(self, *, notification_id, params=None, json=None):
        'Mark Notification as Read. POST /api/client/notifications/{notification_id}/mark-as-read'
        return self.call('mark_notification_as_read', path_params={'notification_id': notification_id}, params=params, json=json)

    def move_servers(self, *, fleet, params=None, json=None):
        'Move Servers. POST /api/client/fleets/{fleet}/servers/move'
        return self.call('move_servers', path_params={'fleet': fleet}, params=params, json=json)

    def organization_details(self, *, organization, params=None, json=None):
        'Organization Details. GET /api/client/organizations/{organization}'
        return self.call('organization_details', path_params={'organization': organization}, params=params, json=json)

    def pull_remote_file(self, *, server, params=None, json=None):
        'Pull Remote File. POST /api/client/servers/{server}/files/pull'
        return self.call('pull_remote_file', path_params={'server': server}, params=params, json=json)

    def query_mods(self, *, server, params=None, json=None):
        'Query Mods. POST /api/client/servers/{server}/mods/query'
        return self.call('query_mods', path_params={'server': server}, params=params, json=json)

    def recache_mod(self, *, server, mod, params=None, json=None):
        'Recache Mod. POST /api/client/servers/{server}/mods/{mod}/cache'
        return self.call('recache_mod', path_params={'server': server, 'mod': mod}, params=params, json=json)

    def reinstall_server(self, *, server, params=None, json=None):
        'Reinstall Server. POST /api/client/servers/{server}/settings/reinstall'
        return self.call('reinstall_server', path_params={'server': server}, params=params, json=json)

    def remove_organization_member(self, *, organization, params=None, json=None):
        'Remove Organization Member. POST /api/client/organizations/{organization}/members/remove'
        return self.call('remove_organization_member', path_params={'organization': organization}, params=params, json=json)

    def rename_files(self, *, server, params=None, json=None):
        'Rename Files. PUT /api/client/servers/{server}/files/rename'
        return self.call('rename_files', path_params={'server': server}, params=params, json=json)

    def rename_instance(self, *, server, instance, params=None, json=None):
        'Rename Instance. POST /api/client/servers/{server}/instances/{instance}/rename'
        return self.call('rename_instance', path_params={'server': server, 'instance': instance}, params=params, json=json)

    def rename_server(self, *, server, params=None, json=None):
        'Rename Server. POST /api/client/servers/{server}/settings/rename'
        return self.call('rename_server', path_params={'server': server}, params=params, json=json)

    def rename_user_backup(self, *, server, user_backup, params=None, json=None):
        'Rename User Backup. POST /api/client/servers/{server}/userbackups/{user_backup}/rename'
        return self.call('rename_user_backup', path_params={'server': server, 'user_backup': user_backup}, params=params, json=json)

    def resend_organization_invite(self, *, organization, params=None, json=None):
        'Resend Organization Invite. POST /api/client/organizations/{organization}/members/resend'
        return self.call('resend_organization_invite', path_params={'organization': organization}, params=params, json=json)

    def restore_backup(self, *, server, backup_id, params=None, json=None):
        'Restore Backup. POST /api/client/servers/{server}/dailybackups/{backup_id}/restore'
        return self.call('restore_backup', path_params={'server': server, 'backup_id': backup_id}, params=params, json=json)

    def restore_trash_files(self, *, server, params=None, json=None):
        'Restore Trash Files. POST /api/client/servers/{server}/files/restore-trash'
        return self.call('restore_trash_files', path_params={'server': server}, params=params, json=json)

    def restore_user_backup(self, *, server, user_backup, params=None, json=None):
        'Restore User Backup. POST /api/client/servers/{server}/userbackups/{user_backup}/restore'
        return self.call('restore_user_backup', path_params={'server': server, 'user_backup': user_backup}, params=params, json=json)

    def retry_server_install(self, *, server, params=None, json=None):
        'Retry Server Install. POST /api/client/servers/{server}/settings/retry-install'
        return self.call('retry_server_install', path_params={'server': server}, params=params, json=json)

    def rotate_password(self, *, server, database, params=None, json=None):
        'Rotate Password. POST /api/client/servers/{server}/databases/{database}/rotate-password'
        return self.call('rotate_password', path_params={'server': server, 'database': database}, params=params, json=json)

    def rsync_remote_files(self, *, server, params=None, json=None):
        'Rsync Remote Files. POST /api/client/servers/{server}/files/rsync'
        return self.call('rsync_remote_files', path_params={'server': server}, params=params, json=json)

    def search_file(self, *, server, params=None, json=None):
        'Search File. POST /api/client/servers/{server}/files/search'
        return self.call('search_file', path_params={'server': server}, params=params, json=json)

    def search_fleet_servers(self, *, params=None, json=None):
        'Search Fleet Servers. GET /api/client/fleets/servers/search'
        return self.call('search_fleet_servers', path_params={}, params=params, json=json)

    def search_minecraft_modpacks(self, *, server, params=None, json=None):
        'Search Minecraft Modpacks. GET /api/client/servers/{server}/minecraft/jars'
        return self.call('search_minecraft_modpacks', path_params={'server': server}, params=params, json=json)

    def send_command(self, *, server, params=None, json=None):
        'Send Command. POST /api/client/servers/{server}/command'
        return self.call('send_command', path_params={'server': server}, params=params, json=json)

    def send_power_command(self, *, server, params=None, json=None):
        'Send Power Command. POST /api/client/servers/{server}/power'
        return self.call('send_power_command', path_params={'server': server}, params=params, json=json)

    def set_linked_instance_name(self, *, server, params=None, json=None):
        'Set Linked Instance Name. POST /api/client/servers/{server}/settings/linked-instance-name'
        return self.call('set_linked_instance_name', path_params={'server': server}, params=params, json=json)

    def set_minecraft_jar(self, *, server, jar, params=None, json=None):
        'Set Minecraft Jar. POST /api/client/servers/{server}/minecraft/jars/{jar}/install-raw'
        return self.call('set_minecraft_jar', path_params={'server': server, 'jar': jar}, params=params, json=json)

    def start_server_import(self, *, server, params=None, json=None):
        'Start Server Import. POST /api/client/servers/{server}/server-import'
        return self.call('start_server_import', path_params={'server': server}, params=params, json=json)

    def submit_feedback(self, *, params=None, json=None):
        'Submit Feedback. POST /api/client/account/feedback'
        return self.call('submit_feedback', path_params={}, params=params, json=json)

    def swap_active_instance(self, *, server, instance, params=None, json=None):
        'Swap Active Instance. POST /api/client/servers/{server}/instances/{instance}/swap'
        return self.call('swap_active_instance', path_params={'server': server, 'instance': instance}, params=params, json=json)

    def swap_server_game(self, *, server, params=None, json=None):
        'Swap Server Game. POST /api/client/servers/{server}/settings/swap-game'
        return self.call('swap_server_game', path_params={'server': server}, params=params, json=json)

    def tail_console_log(self, *, server, params=None, json=None):
        'Tail Console Log. GET /api/client/servers/{server}/console'
        return self.call('tail_console_log', path_params={'server': server}, params=params, json=json)

    def test_import_connection(self, *, server, params=None, json=None):
        'Test Import Connection. POST /api/client/servers/{server}/server-import/test-connection'
        return self.call('test_import_connection', path_params={'server': server}, params=params, json=json)

    def toggle_fleet_variable(self, *, fleet, params=None, json=None):
        'Toggle Fleet Variable. POST /api/client/fleets/{fleet}/variables/toggle'
        return self.call('toggle_fleet_variable', path_params={'fleet': fleet}, params=params, json=json)

    def toggle_variable(self, *, server, params=None, json=None):
        'Toggle Variable. PUT /api/client/servers/{server}/startup/toggle'
        return self.call('toggle_variable', path_params={'server': server}, params=params, json=json)

    def toggle_variable_detachment(self, *, server, params=None, json=None):
        'Toggle Variable Detachment. PUT /api/client/servers/{server}/startup/detach'
        return self.call('toggle_variable_detachment', path_params={'server': server}, params=params, json=json)

    def transfer_mariadb_database(self, *, server, database, params=None, json=None):
        'Transfer MariaDB Database. POST /api/client/servers/{server}/files/mariadb-transfer/{database}'
        return self.call('transfer_mariadb_database', path_params={'server': server, 'database': database}, params=params, json=json)

    def transfer_mysql_database(self, *, server, database, params=None, json=None):
        'Transfer MySQL Database. POST /api/client/servers/{server}/files/mysql-transfer/{database}'
        return self.call('transfer_mysql_database', path_params={'server': server, 'database': database}, params=params, json=json)

    def transfer_organization_ownership(self, *, organization, params=None, json=None):
        'Transfer Organization Ownership. POST /api/client/organizations/{organization}/transfer-ownership'
        return self.call('transfer_organization_ownership', path_params={'organization': organization}, params=params, json=json)

    def unassign_servers(self, *, fleet, params=None, json=None):
        'Unassign Servers. POST /api/client/fleets/{fleet}/servers/unassign'
        return self.call('unassign_servers', path_params={'fleet': fleet}, params=params, json=json)

    def uninstall_legacy_mod(self, *, server, mod, params=None, json=None):
        'Uninstall Legacy Mod. POST /api/client/servers/{server}/mods/{mod}/uninstall'
        return self.call('uninstall_legacy_mod', path_params={'server': server, 'mod': mod}, params=params, json=json)

    def uninstall_mod_version(self, *, server, params=None, json=None):
        'Uninstall Mod Version. POST /api/client/servers/{server}/mods/version/uninstall'
        return self.call('uninstall_mod_version', path_params={'server': server}, params=params, json=json)

    def uninstall_statsmod(self, *, server, params=None, json=None):
        'Uninstall StatsMod. POST /api/client/servers/{server}/statsmod/uninstall'
        return self.call('uninstall_statsmod', path_params={'server': server}, params=params, json=json)

    def update_all_mods(self, *, server, params=None, json=None):
        'Update All Mods. POST /api/client/servers/{server}/mods/version/updateAll'
        return self.call('update_all_mods', path_params={'server': server}, params=params, json=json)

    def update_allocation(self, *, server, allocation, params=None, json=None):
        'Update Allocation. POST /api/client/servers/{server}/network/allocations/{allocation}'
        return self.call('update_allocation', path_params={'server': server, 'allocation': allocation}, params=params, json=json)

    def update_b_link_name(self, *, server, params=None, json=None):
        'Update B-Link Name. POST /api/client/servers/{server}/settings/blink/name'
        return self.call('update_b_link_name', path_params={'server': server}, params=params, json=json)

    def update_b_link_public_status(self, *, server, params=None, json=None):
        'Update B-Link Public Status. POST /api/client/servers/{server}/settings/blink/public'
        return self.call('update_b_link_public_status', path_params={'server': server}, params=params, json=json)

    def update_chat_regex(self, *, server, params=None, json=None):
        'Update Chat Regex. POST /api/client/servers/{server}/chat-regex'
        return self.call('update_chat_regex', path_params={'server': server}, params=params, json=json)

    def update_config_option(self, *, server, config_id, params=None, json=None):
        'Update Config Option. POST /api/client/servers/{server}/configs/{config_id}'
        return self.call('update_config_option', path_params={'server': server, 'config_id': config_id}, params=params, json=json)

    def update_custom_theme(self, *, theme, params=None, json=None):
        'Update Custom Theme. PATCH /api/client/account/themes/{theme}'
        return self.call('update_custom_theme', path_params={'theme': theme}, params=params, json=json)

    def update_feature_toggles(self, *, params=None, json=None):
        'Update Feature Toggles. PUT /api/client/account/features'
        return self.call('update_feature_toggles', path_params={}, params=params, json=json)

    def update_fleet(self, *, fleet, params=None, json=None):
        'Update Fleet. PATCH /api/client/fleets/{fleet}'
        return self.call('update_fleet', path_params={'fleet': fleet}, params=params, json=json)

    def update_fleet_variable(self, *, fleet, params=None, json=None):
        'Update Fleet Variable. POST /api/client/fleets/{fleet}/variables/variable'
        return self.call('update_fleet_variable', path_params={'fleet': fleet}, params=params, json=json)

    def update_note(self, *, server, noteid, params=None, json=None):
        'Update Note. POST /api/client/servers/{server}/note/{noteid}'
        return self.call('update_note', path_params={'server': server, 'noteid': noteid}, params=params, json=json)

    def update_organization(self, *, organization, params=None, json=None):
        'Update Organization. PATCH /api/client/organizations/{organization}'
        return self.call('update_organization', path_params={'organization': organization}, params=params, json=json)

    def update_organization_member_access(self, *, organization, params=None, json=None):
        'Update Organization Member Access. POST /api/client/organizations/{organization}/members/access'
        return self.call('update_organization_member_access', path_params={'organization': organization}, params=params, json=json)

    def update_schedule(self, *, server, schedule, params=None, json=None):
        'Update Schedule. POST /api/client/servers/{server}/schedules/{schedule}'
        return self.call('update_schedule', path_params={'server': server, 'schedule': schedule}, params=params, json=json)

    def update_server(self, *, server, params=None, json=None):
        'Update Server. POST /api/client/servers/{server}/settings/update'
        return self.call('update_server', path_params={'server': server}, params=params, json=json)

    def update_server_location(self, *, server, params=None, json=None):
        'Update Server Location. POST /api/client/servers/{server}/location'
        return self.call('update_server_location', path_params={'server': server}, params=params, json=json)

    def update_server_tags(self, *, server, params=None, json=None):
        'Update Server Tags. POST /api/client/servers/{server}/settings/tags'
        return self.call('update_server_tags', path_params={'server': server}, params=params, json=json)

    def update_subuser(self, *, server, user, params=None, json=None):
        'Update Subuser. POST /api/client/servers/{server}/users/{user}'
        return self.call('update_subuser', path_params={'server': server, 'user': user}, params=params, json=json)

    def update_task(self, *, server, schedule, task, params=None, json=None):
        'Update Task. POST /api/client/servers/{server}/schedules/{schedule}/tasks/{task}'
        return self.call('update_task', path_params={'server': server, 'schedule': schedule, 'task': task}, params=params, json=json)

    def update_user_backup(self, *, server, user_backup, params=None, json=None):
        'Update User Backup. POST /api/client/servers/{server}/userbackups/{user_backup}/update'
        return self.call('update_user_backup', path_params={'server': server, 'user_backup': user_backup}, params=params, json=json)

    def update_user_email(self, *, params=None, json=None):
        'Update User Email. PUT /api/client/account/email'
        return self.call('update_user_email', path_params={}, params=params, json=json)

    def update_user_language(self, *, params=None, json=None):
        'Update User Language. PUT /api/client/account/language'
        return self.call('update_user_language', path_params={}, params=params, json=json)

    def update_user_password(self, *, params=None, json=None):
        'Update User Password. PUT /api/client/account/password'
        return self.call('update_user_password', path_params={}, params=params, json=json)

    def update_user_profile(self, *, params=None, json=None):
        'Update User Profile. PUT /api/client/account/profile'
        return self.call('update_user_profile', path_params={}, params=params, json=json)

    def update_user_theme(self, *, params=None, json=None):
        'Update User Theme. PUT /api/client/account/theme'
        return self.call('update_user_theme', path_params={}, params=params, json=json)

    def update_variable(self, *, server, params=None, json=None):
        'Update Variable. PUT /api/client/servers/{server}/startup/variable'
        return self.call('update_variable', path_params={'server': server}, params=params, json=json)

    def view_config_options(self, *, server, filename, params=None, json=None):
        'View Config Options. GET /api/client/servers/{server}/configs/{filename}'
        return self.call('view_config_options', path_params={'server': server, 'filename': filename}, params=params, json=json)

    def write_file_contents(self, *, server, params=None, json=None):
        'Write File Contents. POST /api/client/servers/{server}/files/write'
        return self.call('write_file_contents', path_params={'server': server}, params=params, json=json)
