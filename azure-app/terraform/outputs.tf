output "resource_group" {
  value = azurerm_resource_group.rg.name
}

output "api_name" {
  value = azurerm_linux_web_app.api.name
}

output "api_url" {
  value = "https://${azurerm_linux_web_app.api.default_hostname}"
}

output "web_name" {
  value = azurerm_static_web_app.web.name
}

output "web_url" {
  value = "https://${azurerm_static_web_app.web.default_host_name}"
}

output "web_deployment_token" {
  description = "Use as the AZURE_STATIC_WEB_APPS_API_TOKEN secret in GitHub Actions."
  value       = azurerm_static_web_app.web.api_key
  sensitive   = true
}

output "cosmos_endpoint" {
  value = azurerm_cosmosdb_account.cosmos.endpoint
}
