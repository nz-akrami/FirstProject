# Security Request Flow

```text
Client
  |
  v
Authentication
  |
  v
Identify user role
  |
  v
Check endpoint permission
  |
  +---- Not allowed ----> 401 / 403 response
  |
  v
Validate request data
  |
  v
Perform requested action
  |
  v
Return response
```

- `401 Unauthorized`: the request has no valid authenticated identity.
- `403 Forbidden`: the user is identified but does not have permission.
