# Display OpenAPI adaptations

Author: Sornoski. Version: 0.2.0. Contact: sornoski@gmail.com.

These transformations apply only to `load_schema(original=False)` and the local
`/openapi.json` Swagger viewer route. The bundled original provider file, the
`/upstream-openapi.json` download and `load_schema(original=True)` stay unchanged.
The original SHA-256 is `a0db4ac8df0273eb102e49d4ba6122ff923781ef74cb808ddacd6e069bfdde17`.

The display document passes `openapi_spec_validator.validate()`. No provider API
requests are sent as part of normalization or validation.

## Metadata and execution controls

- Replace the display title with the Python SDK title.
- Replace the empty provider `info.version` with `provider-snapshot`.
- Remove invalid `info.license: null` and `info.contact: []`.
- Remove the external `info.x-logo` display extension.
- Replace provider execution `servers` with an empty list; remove root/operation
  security and `components.securitySchemes` so no credential controls are exposed.
- Replace the invalid empty `components.schemas: []` with `{}`.
- Set all 241 display operation IDs to their unique, stable generated Python
  catalog names. This resolves provider duplicate operation IDs including
  `Bulk Power Action.` and connects Swagger entries to Python methods. Original
  operation descriptions, paths, methods, parameters and request/response bodies
  remain present.

## Shorthand array type repairs

The provider uses shorthand types that are invalid in OpenAPI 3.0 schemas.
Each is converted to `type: array` and `items: {type: ...}`. `int` becomes
`integer`. An already supplied `items` schema is preserved. Examples, enum values,
default values and `x-*` extension contents are not changed, interpreted or
silently validated as runtime payloads. Some provider examples remain strings
containing JSON or query strings; they are retained as provider examples rather
than inventing replacement data.

| Original JSON pointer | Original type | Display schema |
| --- | --- | --- |
| `/paths/~1api~1client/get/parameters/8/schema/type` | `int[]` | array with integer items |
| `/paths/~1api~1client/get/parameters/9/schema/type` | `int[]` | array with integer items |
| `/paths/~1api~1client/get/parameters/10/schema/type` | `int[]` | array with integer items |
| `/paths/~1api~1client/get/parameters/11/schema/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1bulk~1reinstall/post/requestBody/content/application~1json/schema/properties/servers/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1bulk~1tags/post/requestBody/content/application~1json/schema/properties/tags/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1bulk~1subusers/post/requestBody/content/application~1json/schema/properties/permissions/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1bulk~1subusers/post/requestBody/content/application~1json/schema/properties/console_commands/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1account~1feedback/post/requestBody/content/application~1json/schema/properties/attachments/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1account~1activity/get/parameters/6/schema/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1account~1activity/get/parameters/7/schema/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1account~1activity/get/parameters/8/schema/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1account~1activity/get/parameters/9/schema/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1account~1api-keys/post/requestBody/content/application~1json/schema/properties/allowed_ips/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1fleets/post/requestBody/content/application~1json/schema/properties/tags/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1fleets/post/requestBody/content/application~1json/schema/properties/variables/type` | `object[]` | array with object items |
| `/paths/~1api~1client~1fleets~1{fleet}/get/parameters/0/schema/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1fleets~1{fleet}/patch/requestBody/content/application~1json/schema/properties/tags/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1fleets~1{fleet}~1servers/get/parameters/7/schema/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1fleets~1{fleet}~1servers/get/parameters/8/schema/type` | `integer[]` | array with integer items |
| `/paths/~1api~1client~1fleets~1{fleet}~1servers/get/parameters/9/schema/type` | `integer[]` | array with integer items |
| `/paths/~1api~1client~1fleets~1{fleet}~1servers~1install-states/get/parameters/0/schema/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1fleets~1{fleet}~1servers~1power-states/get/parameters/0/schema/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1fleets~1{fleet}~1servers~1assign/post/requestBody/content/application~1json/schema/properties/server_ids/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1fleets~1{fleet}~1servers~1unassign/post/requestBody/content/application~1json/schema/properties/server_ids/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1fleets~1{fleet}~1servers~1move/post/requestBody/content/application~1json/schema/properties/server_ids/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1fleets~1{fleet}~1servers~1power/post/requestBody/content/application~1json/schema/properties/server_ids/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1fleets~1{fleet}~1servers~1command/post/requestBody/content/application~1json/schema/properties/server_ids/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1organizations~1{organization}~1members~1remove/post/requestBody/content/application~1json/schema/properties/emails/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1organizations~1{organization}~1members~1access/post/requestBody/content/application~1json/schema/properties/emails/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1servers~1{server}~1files~1download-folder/get/parameters/0/schema/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1servers~1{server}~1files~1download-trash/post/parameters/0/schema/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1servers~1{server}~1files~1restore-trash/post/parameters/0/schema/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1servers~1{server}~1files~1rename/put/requestBody/content/application~1json/schema/properties/files/type` | `object[]` | array with object items |
| `/paths/~1api~1client~1servers~1{server}~1files~1info/post/requestBody/content/application~1json/schema/properties/files/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1servers~1{server}~1files~1compress/post/requestBody/content/application~1json/schema/properties/files/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1servers~1{server}~1files~1delete/post/requestBody/content/application~1json/schema/properties/files/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1servers~1{server}~1files~1chmod/post/requestBody/content/application~1json/schema/properties/files/type` | `object[]` | array with object items |
| `/paths/~1api~1client~1servers~1{server}~1files~1size/post/requestBody/content/application~1json/schema/properties/files/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1servers~1{server}~1settings~1tags/post/requestBody/content/application~1json/schema/properties/tags/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1servers~1{server}~1users/post/requestBody/content/application~1json/schema/properties/permissions/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1servers~1{server}~1users/post/requestBody/content/application~1json/schema/properties/console_commands/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1servers~1{server}~1users~1{user}/post/requestBody/content/application~1json/schema/properties/permissions/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1servers~1{server}~1users~1{user}/post/requestBody/content/application~1json/schema/properties/console_commands/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1servers~1{server}~1dailybackups~1{backup_id}~1restore/post/requestBody/content/application~1json/schema/properties/files/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1servers~1{server}~1dailybackups~1{backup_id}~1download/post/requestBody/content/application~1json/schema/properties/files/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1servers~1{server}~1userbackups/post/requestBody/content/application~1json/schema/properties/files/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1servers~1{server}~1userbackups~1{user_backup}~1update/post/requestBody/content/application~1json/schema/properties/files/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1servers~1{server}~1userbackups~1{user_backup}~1restore/post/requestBody/content/application~1json/schema/properties/current_files/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1servers~1{server}~1userbackups~1{user_backup}~1restore/post/requestBody/content/application~1json/schema/properties/files/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1servers~1{server}~1userbackups~1{user_backup}~1download/post/requestBody/content/application~1json/schema/properties/files/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1servers~1{server}~1instances~1{instance}~1download/post/requestBody/content/application~1json/schema/properties/files/type` | `string[]` | array with string items |
| `/paths/~1api~1client~1servers~1{server}~1minecraft~1plugins/get/parameters/1/schema/type` | `int[]` | array with integer items |
