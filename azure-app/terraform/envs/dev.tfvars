# subscription_id is passed via: export TF_VAR_subscription_id=<id>
environment        = "dev"
location           = "eastus"
app_service_sku    = "B1"
static_web_app_sku = "Free"
cosmos_serverless  = true
