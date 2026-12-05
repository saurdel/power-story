variable "subscription_id" {
  description = "Azure subscription ID to deploy into."
  type        = string
}

variable "project" {
  description = "Short project name used in resource names (lowercase letters/digits)."
  type        = string
  default     = "powerstory"
}

variable "environment" {
  description = "Environment name: dev, test, prod, ..."
  type        = string
}

variable "location" {
  description = "Azure region for most resources."
  type        = string
  default     = "eastus"
}

variable "static_web_app_location" {
  description = "Static Web Apps only support a few regions (westus2, centralus, eastus2, westeurope, eastasia)."
  type        = string
  default     = "eastus2"
}

variable "app_service_sku" {
  description = "App Service plan SKU for the FastAPI app (B1 for dev, P0v3 or higher for prod)."
  type        = string
  default     = "B1"
}

variable "static_web_app_sku" {
  description = "Free or Standard."
  type        = string
  default     = "Free"
}

variable "python_version" {
  description = "Python version for the FastAPI app."
  type        = string
  default     = "3.12"
}

variable "cosmos_database_name" {
  type    = string
  default = "appdb"
}

variable "cosmos_containers" {
  description = "Cosmos DB containers to create."
  type = map(object({
    partition_key_path = string
  }))
  default = {
    items = { partition_key_path = "/id" }
  }
}

variable "cosmos_serverless" {
  description = "Serverless billing (pay per request). Set false to use provisioned throughput."
  type        = bool
  default     = true
}

variable "cosmos_max_throughput" {
  description = "Autoscale max RU/s per container when cosmos_serverless = false."
  type        = number
  default     = 1000
}

variable "cors_allowed_origins" {
  description = "Extra origins allowed to call the API (the Static Web App URL is added automatically)."
  type        = list(string)
  default     = ["http://localhost:3000", "http://localhost:5173"]
}

variable "tags" {
  type    = map(string)
  default = {}
}
