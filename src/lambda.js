const serverless = require('serverless-http');
const app = require('./app');

// AWS Lambda handler wrapping Express app ($0 Always Free tier)
module.exports.handler = serverless(app);
