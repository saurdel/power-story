resource "random_string" "suffix" {
  length  = 5
  upper   = false
  special = false
}

locals {
  base_name = "${var.project}-${var.environment}"
  uniq      = "${local.base_name}-${random_string.suffix.result}"
  tags = merge(var.tags, {
    project     = var.project
    environment = var.environment
    managed_by  = "terraform"
  })
}

resource "azurerm_resource_group" "rg" {
  name     = "rg-${local.base_name}"
  location = var.location
  tags     = local.tags
}

# ---------- Monitoring ----------
resource "azurerm_log_analytics_workspace" "law" {
  name                = "log-${local.base_name}"
  location            = azurerm_resource_group.rg.location
  resource_group_name = azurerm_resource_group.rg.name
  sku                 = "PerGB2018"
  retention_in_days   = 30
  tags                = local.tags
}

resource "azurerm_application_insights" "appi" {
  name                = "appi-${local.base_name}"
  location            = azurerm_resource_group.rg.location
  resource_group_name = azurerm_resource_group.rg.name
  workspace_id        = azurerm_log_analytics_workspace.law.id
  application_type    = "web"
  tags                = local.tags
}

# ---------- Cosmos DB (NoSQL API) ----------
resource "azurerm_cosmosdb_account" "cosmos" {
  name                = "cosmos-${local.uniq}"
  location            = azurerm_resource_group.rg.location
  resource_group_name = azurerm_resource_group.rg.name
  offer_type          = "Standard"
  kind                = "GlobalDocumentDB"
  tags                = local.tags

  # Keys are disabled: the API authenticates with its managed identity (Entra ID RBAC).
  local_authentication_disabled = true

  consistency_policy {
    consistency_level = "Session"
  }

  geo_location {
    location          = azurerm_resource_group.rg.location
    failover_priority = 0
  }

  dynamic "capabilities" {
    for_each = var.cosmos_serverless ? [1] : []
    content {
      name = "EnableServerless"
    }
  }

  backup {
    type = "Continuous"
    tier = "Continuous7Days"
  }
}

resource "azurerm_cosmosdb_sql_database" "db" {
  name                = var.cosmos_database_name
  resource_group_name = azurerm_resource_group.rg.name
  account_name        = azurerm_cosmosdb_account.cosmos.name
}

resource "azurerm_cosmosdb_sql_container" "containers" {
  for_each              = var.cosmos_containers
  name                  = each.key
  resource_group_name   = azurerm_resource_group.rg.name
  account_name          = azurerm_cosmosdb_account.cosmos.name
  database_name         = azurerm_cosmosdb_sql_database.db.name
  partition_key_paths   = [each.value.partition_key_path]
  partition_key_version = 2

  dynamic "autoscale_settings" {
    for_each = var.cosmos_serverless ? [] : [1]
    content {
      max_throughput = var.cosmos_max_throughput
    }
  }
}

# ---------- API: App Service (Python / FastAPI) ----------
resource "azurerm_service_plan" "plan" {
  name                = "asp-${local.base_name}"
  location            = azurerm_resource_group.rg.location
  resource_group_name = azurerm_resource_group.rg.name
  os_type             = "Linux"
  sku_name            = var.app_service_sku
  tags                = local.tags
}

resource "azurerm_linux_web_app" "api" {
  name                = "app-${local.uniq}-api"
  location            = azurerm_resource_group.rg.location
  resource_group_name = azurerm_resource_group.rg.name
  service_plan_id     = azurerm_service_plan.plan.id
  https_only          = true
  tags                = local.tags

  identity {
    type = "SystemAssigned"
  }

  site_config {
    always_on           = var.app_service_sku != "F1" && var.app_service_sku != "D1"
    minimum_tls_version = "1.2"
    ftps_state          = "Disabled"
    health_check_path   = "/health"
    app_command_line    = "gunicorn -k uvicorn.workers.UvicornWorker -w 2 -b 0.0.0.0:8000 main:app"

    application_stack {
      python_version = var.python_version
    }

  }

  app_settings = {
    COSMOS_ENDPOINT                       = azurerm_cosmosdb_account.cosmos.endpoint
    COSMOS_DATABASE                       = azurerm_cosmosdb_sql_database.db.name
    APPLICATIONINSIGHTS_CONNECTION_STRING = azurerm_application_insights.appi.connection_string
    SCM_DO_BUILD_DURING_DEPLOYMENT        = "true"
    WEBSITE_RUN_FROM_PACKAGE              = "0"
    # CORS is handled in FastAPI (CORSMiddleware) using this list.
    CORS_ALLOWED_ORIGINS = join(",", concat(
      var.cors_allowed_origins,
      ["https://${azurerm_static_web_app.web.default_host_name}"]
    ))
  }
}

# Grant the API's managed identity data-plane access to Cosmos
# (00000000-0000-0000-0000-000000000002 = "Cosmos DB Built-in Data Contributor").
resource "azurerm_cosmosdb_sql_role_assignment" "api_data_contributor" {
  resource_group_name = azurerm_resource_group.rg.name
  account_name        = azurerm_cosmosdb_account.cosmos.name
  role_definition_id  = "${azurerm_cosmosdb_account.cosmos.id}/sqlRoleDefinitions/00000000-0000-0000-0000-000000000002"
  principal_id        = azurerm_linux_web_app.api.identity[0].principal_id
  scope               = azurerm_cosmosdb_account.cosmos.id
}

# ---------- Frontend: Static Web App (React) ----------
resource "azurerm_static_web_app" "web" {
  name                = "swa-${local.uniq}"
  location            = var.static_web_app_location
  resource_group_name = azurerm_resource_group.rg.name
  sku_tier            = var.static_web_app_sku
  sku_size            = var.static_web_app_sku
  tags                = local.tags
}
