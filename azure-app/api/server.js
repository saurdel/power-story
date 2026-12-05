const express = require("express");
const cors = require("cors");
const { CosmosClient } = require("@azure/cosmos");
const { DefaultAzureCredential } = require("@azure/identity");
const crypto = require("crypto");

// Locally: `az login` is used. In Azure: the App Service managed identity.
const client = new CosmosClient({
  endpoint: process.env.COSMOS_ENDPOINT,
  aadCredentials: new DefaultAzureCredential(),
});
const items = client.database(process.env.COSMOS_DATABASE || "appdb").container("items");

const app = express();
app.use(cors());
app.use(express.json());

app.get("/health", (_req, res) => res.json({ status: "ok" }));

app.get("/api/items", async (_req, res) => {
  const { resources } = await items.items.query("SELECT * FROM c").fetchAll();
  res.json(resources);
});

app.post("/api/items", async (req, res) => {
  const { resource } = await items.items.create({ id: crypto.randomUUID(), ...req.body });
  res.status(201).json(resource);
});

const port = process.env.PORT || 8080;
app.listen(port, () => console.log(`API listening on ${port}`));
