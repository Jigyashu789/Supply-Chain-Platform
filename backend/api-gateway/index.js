const express = require('express');
const { createProxyMiddleware } = require('http-proxy-middleware');
const cors = require('cors');
require('dotenv').config();

const app = express();
const PORT = process.env.PORT || 3000;

app.use(cors());

// Health Check
app.get('/health', (req, res) => {
    res.json({ status: 'healthy', service: 'api-gateway' });
});

// Service Routes Configuration
const services = {
    auth: process.env.AUTH_SERVICE_URL || 'http://auth-service:3001',
    digitalTwin: process.env.DIGITAL_TWIN_SERVICE_URL || 'http://digital-twin-service:3002',
    optimization: process.env.OPTIMIZATION_SERVICE_URL || 'http://optimization-service:3003',
    collaboration: process.env.COLLABORATION_SERVICE_URL || 'http://collaboration-service:3004',
};

// Proxy Rules
app.use('/api/auth', createProxyMiddleware({
    target: services.auth,
    changeOrigin: true,
    pathRewrite: {
        '^/api/auth': '/auth', // remove /api/auth prefix when forwarding
    },
}));

// The backing services expose their routes at the root (e.g. /simulate),
// so the /api/<service> prefix must be stripped before forwarding.
app.use('/api/digital-twin', createProxyMiddleware({
    target: services.digitalTwin,
    changeOrigin: true,
    pathRewrite: { '^/api/digital-twin': '' },
}));

app.use('/api/optimization', createProxyMiddleware({
    target: services.optimization,
    changeOrigin: true,
    pathRewrite: { '^/api/optimization': '' },
}));

app.use('/api/collaboration', createProxyMiddleware({
    target: services.collaboration,
    changeOrigin: true,
    pathRewrite: { '^/api/collaboration': '' },
}));

app.listen(PORT, () => {
    console.log(`API Gateway running on port ${PORT}`);
});
