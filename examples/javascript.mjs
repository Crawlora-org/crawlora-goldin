import { GoldinClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new GoldinClient({ apiKey });

  const search = await client.search({ keyword: "Jordan" });
  console.log("search", search);
  const auctions = await client.auctions({  });
  console.log("auctions", auctions);
