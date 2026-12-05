#!/usr/bin/env bash
# One-time: create the storage account that holds Terraform remote state.
set -euo pipefail

LOCATION="${LOCATION:-eastus}"
RG="rg-tfstate"
SA="tfstate$(openssl rand -hex 4)"   # must be globally unique, lowercase, 3-24 chars

az group create -n "$RG" -l "$LOCATION" -o none
az storage account create -n "$SA" -g "$RG" -l "$LOCATION" \
  --sku Standard_LRS --min-tls-version TLS1_2 --allow-blob-public-access false -o none
az storage container create -n tfstate --account-name "$SA" --auth-mode login -o none

echo "State storage account: $SA"
echo "Put it in terraform/envs/*.backend.hcl as storage_account_name."
echo "Your user needs the 'Storage Blob Data Contributor' role on it, e.g.:"
echo "  az role assignment create --assignee \$(az ad signed-in-user show --query id -o tsv) \\"
echo "    --role 'Storage Blob Data Contributor' --scope \$(az storage account show -n $SA -g $RG --query id -o tsv)"
