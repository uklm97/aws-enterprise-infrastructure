/**
 * CloudFront Function for Edge Processing
 * Handles request routing, authentication, and edge-based filtering
 */

function handler(event) {
  const request = event.request;
  const headers = request.headers;
  
  // Extract device ID from header or query parameter
  const deviceId = headers['x-device-id']?.value || 'unknown';
  
  // Add custom headers for logging
  request.headers['x-edge-processed'] = {
    value: 'true'
  };
  
  request.headers['x-device-identifier'] = {
    value: deviceId
  };
  
  request.headers['x-timestamp'] = {
    value: new Date().toISOString()
  };
  
  // Rate limiting logic
  if (!request.headers['x-rate-limit-key']) {
    request.headers['x-rate-limit-key'] = {
      value: deviceId
    };
  }
  
  // Log request for monitoring
  console.log(`Edge Function: Processing request from device: ${deviceId}`);
  
  return request;
}
