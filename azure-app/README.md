# React + FastAPI + Cosmos DB on Azure

Architecture (per environment, all in one resource group `rg-<project>-<env>`):

| Piece | Azure service | Why |
|---|---|---|
| React frontend | Static Web Apps | Cheap/free, global CDN, GitHub deploy |
| FastAPI (Python) API | App Service (Linux) | Simple, supports managed identity |
| Database | Cosmos DB (NoSQL API) | Serverless in dev, autoscale in prod |
| Auth API -> DB | Managed identity + Cosmos RBAC | No keys/connection strings to leak |
| Monitoring | Log Analytics + Application Insights | Logs and traces |

---

## Part 1 - One-time setup

1. **Install tools**: [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli),
   [Terraform >= 1.6](https://developer.hashicorp.com/terraform/install), Python 3.12, Node.js 20 (for React), Git.
2. **Log in and pick the subscription**
   ```bash
   az login
   az account list -o table
   az account set --subscription "<SUBSCRIPTION_ID>"
   export TF_VAR_subscription_id=$(az account show --query id -o tsv)
   ```
3. **Register resource providers** (new subscriptions often need this, takes a few minutes)
   ```bash
   for p in Microsoft.DocumentDB Microsoft.Web Microsoft.OperationalInsights Microsoft.Insights Microsoft.Storage; do
     az provider register --namespace $p
   done
   ```
4. **Set a budget alert** (Portal -> Cost Management -> Budgets) so surprises don't happen.

## Part 2 - Understand it by building it manually once (Portal / CLI)

Do this once for `dev` to learn the pieces, then delete it and let Terraform own it.

```bash
RG=rg-manual-dev; LOC=eastus; SUF=$RANDOM
az group create -n $RG -l $LOC

# Cosmos DB (serverless, no keys)
az cosmosdb create -n cosmos-manual-$SUF -g $RG --capabilities EnableServerless \
  --disable-local-auth true --locations regionName=$LOC
az cosmosdb sql database create -a cosmos-manual-$SUF -g $RG -n appdb
az cosmosdb sql container create -a cosmos-manual-$SUF -g $RG -d appdb -n items -p /id

# API
az appservice plan create -n asp-manual -g $RG --is-linux --sku B1
az webapp create -n app-manual-$SUF -g $RG -p asp-manual --runtime "PYTHON:3.12"
az webapp identity assign -n app-manual-$SUF -g $RG

# Frontend
az staticwebapp create -n swa-manual-$SUF -g $RG -l eastus2 --sku Free

# Clean up when done
az group delete -n $RG --yes --no-wait
```

Grant the identity access to Cosmos (this is what Terraform automates):
```bash
az cosmosdb sql role assignment create -a cosmos-manual-$SUF -g $RG \
  --role-definition-id 00000000-0000-0000-0000-000000000002 \
  --principal-id $(az webapp identity show -n app-manual-$SUF -g $RG --query principalId -o tsv) \
  --scope "/"
```

## Part 3 - Terraform (repeatable environments)

Layout: `terraform/` holds one configuration; `terraform/envs/<env>.tfvars` holds per-environment
values, and `<env>.backend.hcl` points each environment at its own state file.

1. **Create remote state storage (once per subscription)**
   ```bash
   ./scripts/bootstrap-state.sh
   ```
   Copy the printed storage account name into `terraform/envs/*.backend.hcl`, and run the
   role-assignment command it prints.
2. **Create the `dev` environment**
   ```bash
   cd terraform
   terraform init -backend-config=envs/dev.backend.hcl
   terraform plan  -var-file=envs/dev.tfvars -out=dev.tfplan
   terraform apply dev.tfplan
   ```
3. **Create another environment** (e.g. `prod`) - re-init against its own state:
   ```bash
   terraform init -reconfigure -backend-config=envs/prod.backend.hcl
   terraform plan  -var-file=envs/prod.tfvars -out=prod.tfplan
   terraform apply prod.tfplan
   ```
   A new environment is just a new `envs/<name>.tfvars` + `envs/<name>.backend.hcl`
   (copy dev, change `environment` and the state `key`).
4. **Tear down**: `terraform destroy -var-file=envs/dev.tfvars`

Outputs (`terraform output`) give the API URL, web URL, and (sensitive) SWA deployment token
(`terraform output -raw web_deployment_token`).

## Part 4 - The app

- `api/` - FastAPI app (`main.py`) using the async `azure-cosmos` SDK + `DefaultAzureCredential`.
- `web/` - create the React app yourself: `npm create vite@latest web -- --template react`
  (run from `azure-app/`), then call the API via `VITE_API_URL`.

Run locally (uses your `az login` identity; grant yourself Cosmos data access first):
```bash
az cosmosdb sql role assignment create -a <cosmos-account> -g <rg> \
  --role-definition-id 00000000-0000-0000-0000-000000000002 \
  --principal-id $(az ad signed-in-user show --query id -o tsv) --scope "/"
cd api && python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt
export COSMOS_ENDPOINT=$(cd ../terraform && terraform output -raw cosmos_endpoint)
uvicorn main:app --reload --port 8080   # docs at http://localhost:8080/docs
```

## Part 5 - Deploy

**API** (manual): `cd api && zip -r ../api.zip . -x '.venv/*' '__pycache__/*' && az webapp deploy -g <rg> -n <api_name> --src-path ../api.zip --type zip`

**Frontend**: `cd web && npm run build`, then
```bash
npx @azure/static-web-apps-cli deploy ./dist --deployment-token "$(cd ../terraform && terraform output -raw web_deployment_token)"
```

**CI/CD next step**: GitHub Actions with OIDC login to Azure (`azure/login`), running
`terraform plan` on PRs and `apply` on merge, plus the two deploy steps above, using the
SWA token as a repo secret. Ask and I'll add the workflows.

## Notes / gotchas

- Cosmos free tier (1000 RU/s) can't be combined with serverless; only one free account per subscription.
- The App Service startup command (gunicorn + uvicorn worker, port 8000) is set in Terraform; App Service builds `requirements.txt` on zip deploy.
- Static Web Apps only support a handful of regions, hence the separate `static_web_app_location`.
- App Service name and Cosmos account name must be globally unique; Terraform appends a random suffix.
- Terraform state can contain secrets (the SWA token) - keep the state storage private.
- Prod should additionally get: custom domain, private endpoints, alerts, and `lifecycle { prevent_destroy = true }` on Cosmos.
