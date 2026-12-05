# Fill in storage account name printed by scripts/bootstrap-state.sh
resource_group_name  = "rg-tfstate"
storage_account_name = "REPLACE_ME"
container_name       = "tfstate"
key                  = "prod.terraform.tfstate"
