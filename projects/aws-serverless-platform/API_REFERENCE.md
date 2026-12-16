# API Reference

Complete REST API documentation for the AWS Serverless Platform.

## Base URL

```
https://{api-id}.execute-api.{region}.amazonaws.com/prod
```

## Authentication

API requests require authentication. Use API key in header:

```
X-API-Key: your-api-key
```

## Endpoints

### Orders

#### Create Order
```
POST /orders
Content-Type: application/json

{
  "user_id": "user-123",
  "items": [
    {"product_id": "prod-1", "quantity": 2, "price": 29.99}
  ],
  "total": 59.98
}

Response (200):
{
  "order_id": "order-abc123",
  "user_id": "user-123",
  "status": "processing",
  "created_at": 1672531200,
  "total": 59.98
}
```

#### Get Order
```
GET /orders/{order_id}

Response (200):
{
  "order_id": "order-abc123",
  "user_id": "user-123",
  "status": "completed",
  "items": [...],
  "total": 59.98,
  "created_at": 1672531200,
  "updated_at": 1672531500
}
```

#### List Orders
```
GET /orders?user_id=user-123&status=completed&limit=10

Response (200):
{
  "orders": [
    {
      "order_id": "order-abc123",
      "status": "completed",
      ...
    }
  ],
  "total": 1,
  "limit": 10,
  "offset": 0
}
```

#### Update Order
```
PUT /orders/{order_id}

{
  "status": "shipped",
  "tracking_id": "track-123"
}

Response (200):
{
  "order_id": "order-abc123",
  "status": "shipped",
  ...
}
```

### Users

#### Create User
```
POST /users

{
  "user_id": "user-123",
  "email": "user@example.com",
  "name": "John Doe",
  "created_at": 1672531200
}

Response (201):
{
  "user_id": "user-123",
  "email": "user@example.com",
  "name": "John Doe",
  "created_at": 1672531200,
  "status": "active"
}
```

#### Get User
```
GET /users/{user_id}

Response (200):
{
  "user_id": "user-123",
  "email": "user@example.com",
  "name": "John Doe",
  "created_at": 1672531200,
  "status": "active"
}
```

### Health Check

#### Get System Status
```
GET /health

Response (200):
{
  "status": "healthy",
  "timestamp": 1672531200,
  "version": "1.0.0",
  "services": {
    "lambda": "ok",
    "dynamodb": "ok",
    "sqs": "ok",
    "sns": "ok"
  }
}
```

## HTTP Status Codes

| Code | Meaning | Example |
|------|---------|---------|
| 200 | OK | Successful GET/POST/PUT request |
| 201 | Created | Resource created successfully |
| 400 | Bad Request | Invalid parameters |
| 401 | Unauthorized | Missing/invalid API key |
| 403 | Forbidden | Access denied |
| 404 | Not Found | Resource doesn't exist |
| 429 | Too Many Requests | Rate limit exceeded |
| 500 | Server Error | Internal server error |
| 503 | Unavailable | Service temporarily unavailable |

## Error Responses

```
{
  "error": "InvalidOrderError",
  "message": "Order total must be positive",
  "timestamp": 1672531200,
  "request_id": "req-123",
  "details": {
    "field": "total",
    "value": -10.00
  }
}
```

## Rate Limiting

- **Default Limit**: 1,000 requests per second
- **Burst Limit**: 2,000 requests per second
- **Headers**:
  - `X-RateLimit-Limit`: 1000
  - `X-RateLimit-Remaining`: 999
  - `X-RateLimit-Reset`: 1672531260

## Pagination

List endpoints support pagination:

```
GET /orders?limit=10&offset=0

{
  "data": [...],
  "total": 100,
  "limit": 10,
  "offset": 0,
  "has_more": true
}
```

## Filtering & Sorting

Filter parameters:
```
GET /orders?user_id=user-123&status=completed&sort=-created_at
```

## Request Examples

### cURL

```bash
# Create order
curl -X POST \
  https://api-id.execute-api.us-east-1.amazonaws.com/prod/orders \
  -H "X-API-Key: your-key" \
  -H "Content-Type: application/json" \
  -d '{"user_id": "user-123", "total": 99.99}'

# Get order
curl -X GET \
  https://api-id.execute-api.us-east-1.amazonaws.com/prod/orders/order-123 \
  -H "X-API-Key: your-key"
```

### Python

```python
import requests

headers = {"X-API-Key": "your-key"}

# Create order
response = requests.post(
    "https://api-id.execute-api.us-east-1.amazonaws.com/prod/orders",
    headers=headers,
    json={"user_id": "user-123", "total": 99.99}
)
order = response.json()

# Get order
response = requests.get(
    f"https://api-id.execute-api.us-east-1.amazonaws.com/prod/orders/{order['order_id']}",
    headers=headers
)
```

### JavaScript

```javascript
const headers = { "X-API-Key": "your-key" };

// Create order
const response = await fetch(
  'https://api-id.execute-api.us-east-1.amazonaws.com/prod/orders',
  {
    method: 'POST',
    headers: headers,
    body: JSON.stringify({
      user_id: 'user-123',
      total: 99.99
    })
  }
);
const order = await response.json();
```

## Webhooks (Coming Soon)

Webhook support for real-time event notifications will be available in v1.1.

---

**See Also**: [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)
