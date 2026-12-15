import { GoldinClient } from "../src/index.js";

const client = new GoldinClient({ apiKey: "test-key" });
void client.listing({"slug": "sample"});
void client.request("goldin-listing", {"slug": "sample"});
const streamResponse: Promise<Response> = client.request("goldin-listing", {"slug": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("goldin-listing", {"slug": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.listing({"slug": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("goldin-listing", {"slug": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("goldin-listing", {"slug": "sample"}, { responseType: "text" });
void rawText;


void client.auctions();
void client.request("goldin-auctions");
// @ts-expect-error The selected operation requires its documented params.
void client.listing();
